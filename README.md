# ScoutLines track-record proofs

This repository proves *when* our T-MKT picks were fixed, and that the published record was never rewritten. It doesn't prove the CLV numbers. Those rest on our validator's audits until the licence allows more.

Everything here is written by an automated mirror of a private, append-only proof record. Nothing is ever deleted or rewritten; a correction is a new file.

## What is here

| Path | What it is |
|---|---|
| `protocol/H-EDGE-1.public.md` | The pre-declared protocol, redacted line by line. Every changed line ends with ⟦redacted⟧; public line *n* is always line *n* of the frozen text. |
| `protocol/TIE.json` | The frozen protocol's sha256 and commit, this file's sha256, and a salted hash of each original line that was changed. |
| `registration/F4-summary.json` | Hashes from the freeze record: protocol, code, registry, rule ledger and table digests, and the freeze commit and its UTC time. |
| `<season>/heads.log` | `<private commit> <chain head>` for each private proof commit that adds market observations. |
| `<season>/private-receipts.log` | Our claimed GitHub receipt times for those private commits. They are claims; you can't check them here. |
| `<season>/commit/…/*.root.json` | A salted commitment (a root) to each T-MKT pick, close and settlement record, written as soon as the record exists. |
| `<season>/commit/…/*.reveal-<tier>.json` | Fields opened after kickoff + 15 minutes (`now`), and later tiers once our data licences allow them. |
| `<season>/objects/exclusions/…`, `<season>/exclusions.log` | Game-level and T-MKT exclusion records, byte for byte, with their sha256. |
| `<season>/games.json` | The kickoff time each reveal waited for. |
| `<season>/outages.log` | Mirror outages longer than 30 minutes during a game window. |
| `verify.py` | Run it yourself (below). |

## How to check

```
git clone <this repository> && cd <it>
python3 verify.py              # offline: protocol tie, exclusions, every leaf, root and pick id
python3 verify.py --receipts   # also uses GitHub's public push times (no login)
```

GitHub records when each push reached this repository. Anyone can read those times, without logging in, from `https://api.github.com/repos/<owner>/<repo>/activity`.

## What you can verify

1. The protocol was public before any pick: the push that added `protocol/TIE.json` predates every pick root.
2. Each chain head was fixed no later than its push time, and none has been rewritten. Heads are commitments only for now: they say nothing about individual records until the chain lines can be released.
3. Every published T-MKT pick was committed before kickoff, and the counts match: our site's public pick log must equal the set of revealed T-MKT pick records.
4. Once later tiers open: the book and price shown on our site equal the committed values, and then the result and units do too. Win or loss can always be recomputed from public player statistics.
5. Game-level and T-MKT exclusions, byte for byte.

## What you can't verify here

- That a root or an exclusion comes from the private record behind the chain. Both are attested; only a private audit can check that link.
- CLV, fair prices, market observations or the second reference.
- Late verdicts.
- That the protocol text equals the frozen file, beyond the lines left unchanged. A private auditor checks the changed lines against `TIE.json`.
- Our private receipt times.

## The commitment scheme

For object key `k`, record `i` and field `f` with value `v`:

```
leaf = sha256("leaf|" + k + "|" + i + "|" + f + "|" + canonical_json(v) + "|" + salt)
root = sha256("root|" + k + "|" + osalt + "|" + concat(every leaf, in (i, f) order))
```

`canonical_json` sorts object fields and has no spaces. The root covers every field of every record, including fields that are never opened. Those appear in the leaf list as hashes only. Each salt is derived from a private value, so an unopened leaf can't be guessed. `osalt` hides whether a record set is empty until the first reveal.
