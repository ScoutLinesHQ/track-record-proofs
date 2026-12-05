#!/usr/bin/env python3
"""Check this repository yourself. Python 3.9+ standard library only; no login.

    python3 verify.py                 # offline checks of every file in this clone
    python3 verify.py --receipts      # also fetch GitHub's public push times and check the ordering claims

Offline checks:
  * protocol/TIE.json names the sha256 of protocol/H-EDGE-1.public.md, and the lines it lists as changed are
    exactly the lines that carry the redaction marker;
  * every exclusion listed in <season>/exclusions.log has the listed sha256;
  * every commitment: each revealed field's leaf recomputes and is in the leaf list, the root recomputes from the
    leaf list, and each revealed pick_id recomputes from the revealed fields;
  * every named price commitment (*.commitments.json: record, field and leaf only) is in its leaf list, is not an
    opened leaf, and no price field it names was opened anywhere else; every record has exactly one commitment for
    each of its price fields (PRICE_FIELDS), and none for anything else;
  * every price reveal under reveals/ (once published): each value and salt recompute to exactly the named
    commitment for that record and field;
  * heads.log lines are well formed.

With --receipts (needs network and a git clone): each pick root was pushed before its game's kickoff (games.json),
before its reveal, and after the protocol was published; each price reveal was pushed after its commitments.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone

MARK = "⟦redacted⟧"
# every record carries exactly one fingerprint per price field (a field the record lacks is committed as absent)
PRICE_FIELDS = {
    "picks": ("book", "american", "decimal", "ev", "p_fair", "fair_books", "point"),
    "closes": ("cons.p", "cons.close_point", "fill.decimal", "fill.american_k75", "fill.source", "fill.reason"),
    "settlements": ("units",),
}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def cj(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def leaf_of(k, i, field, value, salt):
    return sha(("leaf|%s|%d|%s|%s|%s" % (k, i, field, cj(value), salt)).encode())


def root_of(k, osalt, leaves):
    return sha(("root|%s|%s|%s" % (k, osalt, "".join(leaves))).encode())


def read(path):
    with open(path, "rb") as f:
        return f.read()


def check_protocol(root, probs):
    pub = os.path.join(root, "protocol", "H-EDGE-1.public.md")
    tie_p = os.path.join(root, "protocol", "TIE.json")
    if not os.path.exists(pub) or not os.path.exists(tie_p):
        probs.append("protocol files missing")
        return 0
    data = read(pub)
    tie = json.loads(read(tie_p))
    if tie.get("public_sha256") != sha(data):
        probs.append("protocol: public_sha256 does not match H-EDGE-1.public.md")
    lines = data.decode("utf-8").split("\n")
    if tie.get("n_lines") != len(lines):
        probs.append("protocol: line count differs from TIE.json")
    marked = {n for n, ln in enumerate(lines, 1) if ln == MARK or ln.endswith(" " + MARK)}
    listed = {c["line"] for c in tie.get("changed", [])}
    if marked != listed:
        probs.append("protocol: marked lines differ from the lines TIE.json lists")
    return len(listed)


def seasons(root):
    return sorted(d for d in os.listdir(root) if re.match(r"^\d{4}$", d) and os.path.isdir(os.path.join(root, d)))


def check_exclusions(root, probs):
    n = 0
    for s in seasons(root):
        log = os.path.join(root, s, "exclusions.log")
        if not os.path.exists(log):
            continue
        for line in read(log).decode().splitlines():
            if not line.strip():
                continue
            k, want = line.split()
            p = os.path.join(root, s, "objects", k)
            if not os.path.exists(p) or sha(read(p)) != want:
                probs.append("exclusion sha mismatch: " + k)
            n += 1
    return n


def check_heads(root, probs):
    n = 0
    for s in seasons(root):
        p = os.path.join(root, s, "heads.log")
        if not os.path.exists(p):
            continue
        seen = set()
        for line in read(p).decode().splitlines():
            parts = line.split()
            if (len(parts) != 2 or not re.match(r"^[0-9a-f]{40}$", parts[0]) or not HEX64.match(parts[1])
                    or parts[0] in seen):
                probs.append("heads.log: malformed or repeated line")
            seen.add(parts[0] if parts else "")
            n += 1
    return n


def commitments(root):
    out = {}
    for s in seasons(root):
        base = os.path.join(root, s, "commit")
        for dirpath, _, files in os.walk(base):
            for f in files:
                m = re.match(r"^(.*)\.(root|reveal-[\w-]+|commitments)\.json$", f)
                if m:
                    stem = os.path.join(dirpath, m.group(1))
                    out.setdefault(stem, {})[m.group(2)] = os.path.join(dirpath, f)
    return out


def stem_of(root, k):
    """The commit/ stem of an object key: <season>/commit/<key without .jsonl.gz>."""
    return os.path.join(root, k.split("/")[1], "commit", k[: -len(".jsonl.gz")])


def check_commitments(root, probs):
    n_roots = n_open = n_ids = n_named = 0
    for stem, files in sorted(commitments(root).items()):
        if "root" not in files:
            probs.append("reveal without a root: " + stem)
            continue
        rdoc = json.loads(read(files["root"]))
        k, r = rdoc["key"], rdoc["root"]
        n_roots += 1
        if "reveal-now" not in files:
            if "commitments" in files:
                probs.append("commitments without the first reveal: " + k)
            continue
        first = json.loads(read(files["reveal-now"]))
        leaves = first["leaves"]
        if root_of(k, first["osalt"], leaves) != r:
            probs.append("root does not recompute: " + k)
        opened = {}
        opened_leaves = set()
        for name in sorted(files):
            if not name.startswith("reveal-"):
                continue
            doc = json.loads(read(files[name]))
            if doc.get("key") != k or doc.get("root") != r:
                probs.append("reveal names another key or root: " + k)
            for o in doc.get("fields", []):
                lf = leaf_of(k, o["i"], o["field"], o["value"], o["salt"])
                if lf != o["leaf"] or lf not in leaves:
                    probs.append("leaf does not recompute: %s %d %s" % (k, o["i"], o["field"]))
                opened.setdefault(o["i"], {})[o["field"]] = o["value"]
                opened_leaves.add(o["leaf"])
                n_open += 1
        if "commitments" in files:
            cdoc = json.loads(read(files["commitments"]))
            if cdoc.get("key") != k or cdoc.get("root") != r:
                probs.append("commitments name another key or root: " + k)
            seen = set()
            for c in cdoc.get("fields", []):
                ok = (sorted(c) == ["field", "i", "leaf"] and isinstance(c["leaf"], str) and HEX64.match(c["leaf"])
                      and c["leaf"] in leaves and c["leaf"] not in opened_leaves and (c["i"], c["field"]) not in seen)
                if not ok:
                    probs.append("named commitment is not a hidden leaf of this root: %s %s %s"
                                 % (k, c.get("i"), c.get("field")))
                elif c["field"] in opened.get(c["i"], {}):
                    probs.append("a committed price field was opened outside reveals/: %s %d %s" % (k, c["i"], c["field"]))
                seen.add((c.get("i"), c.get("field")))
                n_named += 1
            want = {(i, f) for i in range(int(first.get("n_records", 0)))
                    for f in PRICE_FIELDS.get(k.split("/")[0], ())}
            for i, f in sorted(want - seen):
                probs.append("price field without a commitment: %s %d %s" % (k, i, f))
            for extra in sorted(str(x) for x in seen - want):
                probs.append("commitment for a field that is not a price field: %s %s" % (k, extra))
        elif k.split("/")[0] in PRICE_FIELDS and int(first.get("n_records", 0)) > 0:
            probs.append("records without price commitments: " + k)
        if k.startswith("picks/"):
            for i, f in opened.items():
                need = ("rule_version", "family", "event", "player", "market", "offset", "pick_id")
                if all(x in f for x in need):
                    pid = sha("|".join(str(f[x]) for x in need[:6]).encode())
                    if pid != f["pick_id"]:
                        probs.append("pick_id does not recompute: %s %d" % (k, i))
                    n_ids += 1
    return n_roots, n_open, n_ids, n_named


def reveal_files(root):
    base = os.path.join(root, "reveals")
    out = []
    for dirpath, _, files in os.walk(base):
        for f in files:
            if f.endswith(".json"):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


def check_reveals(root, probs):
    """Price reveals: each value + salt recomputes to the named commitment for that record and field."""
    n = 0
    for p in reveal_files(root):
        doc = json.loads(read(p))
        k = doc.get("key", "")
        if not k.endswith(".jsonl.gz") or len(k.split("/")) != 5:
            probs.append("reveal with a bad key: " + os.path.relpath(p, root))
            continue
        want = os.path.join(root, "reveals", k[: -len(".jsonl.gz")] + ".json")
        if os.path.abspath(p) != os.path.abspath(want):
            probs.append("reveal at the wrong path: " + k)
        stem = stem_of(root, k)
        need = [stem + x for x in (".root.json", ".reveal-now.json", ".commitments.json")]
        if not all(os.path.exists(x) for x in need):
            probs.append("reveal before its root, first reveal or commitments: " + k)
            continue
        r = json.loads(read(need[0]))["root"]
        leaves = set(json.loads(read(need[1]))["leaves"])
        named = {}
        for c in json.loads(read(need[2])).get("fields", []):
            named[(c["i"], c["field"])] = c["leaf"]
        if doc.get("root") != r:
            probs.append("reveal names another root: " + k)
        for o in doc.get("fields", []):
            lf = leaf_of(k, o["i"], o["field"], o["value"], o["salt"])
            if lf != o["leaf"] or named.get((o["i"], o["field"])) != lf or lf not in leaves:
                probs.append("price reveal does not match its commitment: %s %d %s" % (k, o["i"], o["field"]))
            n += 1
    return n


def git(*a):
    return subprocess.run(["git"] + list(a), capture_output=True, text=True).stdout.strip()


def parse_t(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def activity(slug, branch):
    out, page = [], 1
    while True:
        url = "https://api.github.com/repos/%s/activity?ref=refs/heads/%s&per_page=100&page=%d" % (slug, branch, page)
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                   "User-Agent": "proof-mirror-verify"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.loads(resp.read())
        out += [(e["after"], e["timestamp"]) for e in batch if e.get("after")]
        if len(batch) < 100:
            return out
        page += 1


def receipt(commit, entries):
    ts = [parse_t(t) for after, t in entries if after == commit or subprocess.run(
        ["git", "merge-base", "--is-ancestor", commit, after], capture_output=True).returncode == 0]
    return min(ts) if ts else None


def first_commit(path):
    out = git("log", "--reverse", "--diff-filter=A", "--format=%H", "--", path).split()
    return out[0] if out else None


def check_receipts(root, probs, slug, branch):
    entries = activity(slug, branch)
    m0 = first_commit("protocol/TIE.json")
    t_m0 = receipt(m0, entries) if m0 else None
    if t_m0 is None:
        probs.append("receipts: no public receipt for the protocol")
    games = {}
    for s in seasons(root):
        p = os.path.join(root, s, "games.json")
        if os.path.exists(p):
            games.update(json.loads(read(p)))
    checked = 0
    for stem, files in sorted(commitments(root).items()):
        k = json.loads(read(files["root"]))["key"]
        if not k.startswith("picks/"):
            continue
        rel = os.path.relpath(files["root"], root)
        t_root = receipt(first_commit(rel), entries)
        if t_root is None:
            continue
        ev = k.split("/")[3]
        if ev in games and t_root >= parse_t(games[ev]):
            probs.append("receipts: root pushed at or after kickoff: " + k)
        if t_m0 is not None and t_root < t_m0:
            probs.append("receipts: root pushed before the protocol: " + k)
        if "reveal-now" in files:
            t_rev = receipt(first_commit(os.path.relpath(files["reveal-now"], root)), entries)
            if t_rev is not None and t_rev < t_root:
                probs.append("receipts: reveal pushed before its root: " + k)
        checked += 1
    for p in reveal_files(root):
        k = json.loads(read(p)).get("key", "")
        t_rev = receipt(first_commit(os.path.relpath(p, root)), entries)
        com = stem_of(root, k) + ".commitments.json"
        t_com = receipt(first_commit(os.path.relpath(com, root)), entries) if os.path.exists(com) else None
        if t_rev is not None and (t_com is None or t_rev < t_com):
            probs.append("receipts: price reveal pushed before its commitments: " + k)
    return checked


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root)
    probs = []
    n_lines = check_protocol(root, probs)
    n_ex = check_exclusions(root, probs)
    n_heads = check_heads(root, probs)
    n_roots, n_open, n_ids, n_named = check_commitments(root, probs)
    n_rev = check_reveals(root, probs)
    print("protocol: %d changed lines tied; exclusions: %d; heads: %d; roots: %d; opened fields: %d; pick ids: %d; "
          "named price commitments: %d; price reveals: %d"
          % (n_lines, n_ex, n_heads, n_roots, n_open, n_ids, n_named, n_rev))
    if "--receipts" in argv:
        url = git("remote", "get-url", "origin")
        m = re.search(r"github\.com[:/]([^/]+/[^/.]+)", url)
        if not m:
            probs.append("receipts: origin is not a GitHub URL")
        else:
            print("pick roots checked against receipts: %d" % check_receipts(root, probs, m.group(1), "main"))
    for p in probs:
        print("PROBLEM:", p)
    print("OK" if not probs else "FAILED (%d)" % len(probs))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
