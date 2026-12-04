# Sprint 4 E1: forward edge-tracker pre-declaration (H-EDGE: families T-MKT and T-REF2), NFL player props ⟦redacted⟧

- **By:** `ml-research-lead`, 2026-12-03; **revision R1** the same day, after the F1 text audit [internal] (PASS with changes); **revision R2** after DI's M8 ruling (YES with conditions, `registry.py` @ `5e6486ed`); **revision R3** on 2026-12-04, applying the text fixes of [internal] §2 item 3 after the owner's "Start Dec 17 with the budget change = yes" (R2 sha256 `fa22265b…`). ⟦redacted⟧
- **Status: FROZEN at F2 (2026-12-04, redone).** The R6 text (sha256 `8bf153c32fcea800bb1ee21713f41c1764afd8f9743a6b7ab9228f3a52a3941a`, validator APPROVE) is frozen. Code: product branch [internal] @ `6954c8637a808857be98b913ef8497e3de497dec` (clean; F1 APPROVE by both reviewers). R7 table: `k90-v2.json`, sha256 `927c829c21568d6d8109fa005ff645dcd37f369ecc55176da3aa15298d4aa5fd`. Any later change is an amendment declared before it takes effect. Earlier status, kept: DRAFT R6, READY TO FREEZE. The 'FROZEN at F2' mark of 2026-12-04 (tools `main` @ `98462ee`, file sha256 `e604f222…`) is **void**: it preceded R7 and R8, which FREEZE-CHECKLIST lists as F2 blockers. F2 is redone on R6's sha256. The R5 sha `900cdf12…` is never cited as the frozen protocol. Earlier status, kept (void): "FROZEN at F2 (2026-12-04). The text as of R5 (sha256 `900cdf12b7d90ddf7aa62345b19b393a83ab2d51464f858467efb763e4af8d71`) is frozen. The code is frozen at product branch [internal] @ `6954c8637a808857be98b913ef8497e3de497dec` (clean tree; F1 approved by `ml-validation-engineer` and the data-integrity reviewer, `F1-VALIDATION.md` §11–13). From here on, any change is an amendment declared before it takes effect, never an edit." Earlier still: DRAFT R5, READY TO FREEZE (text). R3 was extended the same day (R3 part 2, below) with `ml-research-lead`'s rulings on the nine open protocol questions the E1 build raised ([internal] §"Open protocol questions", branch [internal] @ `4c7ce8b2`), before F2 (R3 part 1 sha256 `eaa9de28…`). **R4** (same day, before F2) applies the validator's CHANGES NEEDED on those rulings ([internal]; R3 part 2 sha256 `aa2f0c57…`). No further text revision is planned. What remains are the F-steps in [internal]: the F1 code audit and DI review, F2 (protocol sha256 + clean code sha), F3 (registry: one season-free predeclaration plus all 32 `forward_eval` records; four rule-ledger lines) and F4 (the `edge-proofs` GitHub receipt), all **before the first covered W15 snapshot** (§3.1). The checklist also lists what blocks F2: R1–R8 and AM1-A8 declared (the AUTHORIZATION entry exists, `ee19f8c15e66`). A text change found necessary by F1 becomes R5, not a silent edit. Nothing in this document is appended to the registry or the rule ledger. ⟦redacted⟧
- **Naming:** in this file, **A1–A8** are the authorizations of §7.2 (A8 = the registry route). **AM1-A8** is clause A8 of forward-v1 Amendment 1 (budget behaviour); its December remedy is [internal]. ⟦redacted⟧
- **Authority:** The owner's "approve all" on [internal], relayed by the coordinator as given on 2026-12-04. Recorded in [internal], entry "the owner, 2026-12-04: edge program approvals" (tools commit `ee19f8c15e663afdbb20c58ce9994098abb833e9`, branch [internal]), with "confirm all" covering A5–A8 of §7.2 (R3). Sprint rules: [internal], which inherits [internal] and [internal]. ⟦redacted⟧
- **Inputs:**
  - EDGE-PROGRAM §1, §3 and §5;
  - ADR 0008 §3 (product branch [internal] @ `8fea08f8`) and its code [internal]; ⟦redacted⟧
  - [internal] §D10.5, and [internal] (VD) §D; ⟦redacted⟧
  - [internal] (OC) and its results; ⟦redacted⟧
  - [internal] for the style, the clustering and the freeze steps; ⟦redacted⟧
  - DI rules C12 and C13;
  - the registry guard [internal] @ `5e6486ed`. ⟦redacted⟧
- **What I read:** documents; the Go fair-price code; the constants of the capture scripts; crontab schedules, with the env lines filtered out; the registry guard code. **I opened no 2026 price, injury content, outcome or manifest body.**
- **Build spec:** [internal]. ⟦redacted⟧
- **Label for anything run under this protocol:** "prospective forward tracking, price-only primary; not a profit claim".

## Changelog R1 (audit item → fix)

| Item | Fix (where) |
|---|---|
| **M1** proof deadline | A pick's proof must land before the **earlier of the next capture file's `fetched_at` (K−75m for the K−135m decision) and actual kickoff**. A later receipt makes the pick late, excluded and counted (§3.4, §5.5). The build targets a receipt by about K−80m (spec §3, §7) |
| **M2** unproven denominator | Every observation object, every pick object (**including empty ones**, one per family per game) and every game-level exclusion is hashed into the `edge-proofs` chain by the same deadline. Each look reconciles proven flags with proven picks (§3.4, §5.5; spec §5) |
| **M3** CLV-unavailable | (i) a mechanical **same-point close coverage floor of 85%**; (ii) a class `market_pulled`: void, excluded from CLV, counted; (iii) a pre-declared **bounding check** that the pass must survive (lower bound for favourable moves; a pessimistic dev-frozen slope for adverse moves; fallback = the 10th percentile) (§3.4, §5.1, §5.6) |
| **M4** demotion | Demotion happens only when an **upper** bound is < 0: on the rolling 8 qualifying weeks, or on the cumulative record since the flip. The false-demotion rate is stated (§5.6) |
| **M5** terminal states | An outcome → `stage` → text table. "Tracking" ends at L2 at the latest. Reopening needs a new pre-declaration (§5.7) |
| **M6** Edge scope | `stage = edge` covers only flags that meet every §3.2 condition, from a snapshot in the [K−150m, K−120m] window. All other "+EV" highlighting stays off. **A T-REF2 pass is a research finding only**, not displayable until API-7 and counsel allow a flag derived from the reference sharp book (§5.6) | ⟦redacted⟧
| **M7** power | The MDE table now covers τ_w ∈ {0.25, 0.5, 1.0} with Holm and the reference-book co-primary. Realistic MDEs: **≈ 1.5–1.6 pts at L1** and **≈ 0.45–0.5 pts at L2** (τ_w 0.5). L1 pick counts are corrected to 420–690. An L1 reference-book floor of 300 is added. **An L1 efficacy pass is implausible.** τ_w is estimated from the OC dev rows before F2 (R8) (§5.4) | ⟦redacted⟧
| **M8** registry refusal | Escalated (§7.3). A record naming 2026 under `predeclaration` is refused at `registry.py:1152–1153`, correctly. The proposed remedy needs **no `registry.py` change**: write the 2026/2027 records under the existing `forward_eval` kind, which the guard permits and which the spec reserves for forward-phase records. That needs a DI ruling and the owner's OK (A8). The alternatives are listed | ⟦redacted⟧
| **M9** CLV-primary | The validator's ruling is recorded, with its conditions (a)–(d): the price-claim wording only; the consensus and reference-book references; ROI and its CI always beside CLV; CLV **decomposed into margin + drift**, with the unchanged-close share. The reference-book co-primary stays binding (§5.8). The owner still rules (A7) | ⟦redacted⟧
| Should-changes | All applied except where noted: (1) the (season, week) key; (2) the restricted wild bootstrap spec; (3) a qualifying week needs ≥ 20 picks; (4) a non-inferiority per-market rule; (5) the matched contrast replaces the random-side control; (6) the control uses both sides; (7) CLV by close book count, plus a ≥ 3-books sensitivity; (8) kickoff defined, postponed games void; (9) the α rules for L2; (10) a label on the public CIs; (11) EV at the close; (12) the track-record link beside every "Above fair"; (13) H0 in §1; (14) the authorization notes; (15) the R2 scope and a Shin sensitivity for pass TDs; (16) the dev figure labelled indicative. **\|U\| goes from 25 to 32** (§5.2) |

## Changelog R2 (DI ruling on M8, 2026-12-03)

| Condition | Fix (where) |
|---|---|
| 1. Append before the first snapshot | All 32 records are appended and the F4 receipt is obtained **before the first covered decision snapshot**. The registry doesn't enforce that cutoff; the `edge-proofs` deadline (M1/M2) does (§7.3) |
| 2. Look results counted | L1/L2 results are **counted `forward_eval` records**, not amendments ("clv" isn't a metric stem, so the figure check would skip an amendment). Counter 427 → 459 at start, plus the look records (§5.2, §7.3) |
| 3. Fit period | `periods.fit = [2023, 2024]`, because k₉₀,m (R7) and τ_w (R8) use dev prices (§7.3) |
| 4. Binding rules | The reference-book co-primary and the margin + drift split are binding; DI's view supports M9 on that basis (§5.8) | ⟦redacted⟧

## Changelog R3 (ODDS-ARCHITECTURE §2 item 3, 2026-12-04; before F2, so a revision, not a deviation)

| Fix | Change (where) |
|---|---|
| 1. `capture_level` | Every observation records the forward guard's degradation level (0–4) of the file it came from, and the reference-book file's guard state; reported by level (§3.1, §5.1 (u)) | ⟦redacted⟧
| 2. Pass attempts at level ≥ 1 | `player_pass_attempts` is a forward secondary market: at level ≥ 1 its us2 books aren't fetched, so its fair price comes from the us books in the file. **The ≥ 4-books rule is unchanged**, so there are fewer flags, not weaker ones (§3.2 item 2) |
| 3. `market_not_captured` | New exclusion and close class: a market that wasn't requested in a file (for example pass attempts at level 4, or a reference sharp book call the budget refused). Excluded and counted; never `market_pulled`, never a zero-book observation; outside the (cov) denominator, inside completeness (§3.1, §3.4, §5.1) | ⟦redacted⟧
| 4. Completeness over files due | Capture completeness = files present ÷ files due, per (season, week), with "due" defined (§5.5) |
| 5. Mode switch | Our odds feed plan, the `ACTIVE_PROFILE` switch and any display stream never change the tracker's inputs, rules or constants (§2) | ⟦redacted⟧
| 6. Amendment 1 A8 | R4 (capture continuity) now names the current 20K plan with AM1-A8's December re-budget; the 5M-plan re-key is later and doesn't change inputs (§7.1). The A1–A8 vs AM1-A8 naming is fixed (header) |
| 7. S3 coverage (lead's addition, not in the architecture doc) | A game enters S3a/b only if its K−24h file is also after F4, so no decision file used by any configuration predates the freeze (§3.1) |
| 8. Counter | "Selected from N" at start is 461, not 459: R7 and R8 are counted dev records appended before the 32 (§5.2, §7.3). Accounting only; |U| is still 32 |
| 9. Authority | The AUTHORIZATION entry now exists (`ee19f8c`, "confirm all" covers A5–A8); header and F2 updated |
| 10. Status | "Ready to freeze"; F2's preconditions point to FREEZE-CHECKLIST (header, §7.1) |

No rule, threshold, estimand, α, floor or |U| changed. Nothing had been run, scored or appended.

## Changelog R3, part 2 (E1 open protocol questions Q1–Q9, `ml-research-lead`, 2026-12-04; before F2)

Each ruling is the most conservative rule consistent with the declared design: CLV against the no-vig consensus close is primary and the reference-book close is co-primary; missing data is never zero; no void can depend on information that arrives after the decision in a way that could favour results. Written from the protocol, the build code and its tests only; **no price, stat, snap or outcome file was opened**. ⟦redacted⟧

| Q | Ruling | Where |
|---|---|---|
| Q1 | A prop still posted at the close with no computable reference at L (fewer than 2 books at L, or the reference sharp book stale or one-sided) and no modal L′ ≠ L is class **`unresolved`**: not void, excluded from that reference's CLV, **inside** its (cov) denominator, and in the bounded analysis (b) at the pessimistic value (the 10th percentile of that family's evaluable CLV_ref at the look). ROI settles | §3.4, §5.1 | ⟦redacted⟧
| Q2 | `market_pulled` **never voids a pick**, for either reference. It excludes the pick from that reference's CLV only, stays inside (cov), enters (b) at the pessimistic value, and the bet settles by the stat rules (a scratched player is void there because he took no snap). This replaces R1's "void, excluded from CLV and ROI": a pull is often late news against the pick, so voiding it could hide losses | §3.4, §5.1 |
| Q3 | A receipt at or after the deadline is late. Comparison is at whole seconds with the deadline **floored** to the second, so a receipt in the same second as the deadline is late | §3.4 |
| Q4 | Margin and drift are measured from the family's own decision probability (p_fair,dec for T-MKT, p_ref2,dec for T-REF2), for **both** references, so CLV_ref = margin + drift_ref holds for every family and reference; the unchanged-close share is reported per reference | §1, §5.1 | ⟦redacted⟧
| Q5 | "Final" is never read from a result column. A pick settles only when (i) now ≥ K_settle + 42 h, with K_settle the later of the decision `commence_time` and the latest schedule kickoff; (ii) both stat files have `fetched_at` ≥ K_settle + 42 h; (iii) both files contain rows for the game's `game_id` (id columns only) | §3.4 |
| Q6 | R2 specified in full (settlement source, player mapping resolved and proven at the close, any-snap participation rule, the correction window, `unsettled` after 14 days, ROI with unsettled picks counted as losses). Build route and fallback: FREEZE-CHECKLIST §5 | §2, §3.4, §5.1, §5.6, §7.1 |
| Q7 | The references are independent. A missing or unusable forward close file makes the **consensus** reference `market_not_captured` while the reference-book reference is still evaluated from its own file, and the reverse. No missing file is ever `market_pulled` or a void. A missing snap or stat row keeps the pick `pending`; missing is never zero | §3.4 | ⟦redacted⟧
| Q8 | A book posting several points in one main market contributes one two-sided pair: the pair closest to even (smallest \|p_over − p_under\| of raw implied probabilities), ties to the lower overround, then the lower point (`odds_hist.main_line`, the rule R7 and the OC dev rows used). The same rule applies at decision, fill and close. Its other points are never used, not even as the flagged price. Counts reported in (u) | §3.1 |
| Q9 | R3 is frozen in full by this text: `capture_level` and its reporting, the pass-attempts rule, `market_not_captured`, completeness over files due with the two-week stop, and the S3 K−24h coverage rule are all implemented before F1. The `ACTIVE_PROFILE` selector is recorded in the heartbeat only and never gates any stage | §2, §3.1, §5.5 |

What changed in substance: `market_pulled` no longer voids (stricter); `unresolved` and `market_pulled` picks now enter (cov) and (b) (stricter); ROI counts `unsettled` picks as losses (stricter). No threshold, α, floor, τ, estimand definition, configuration or |U| changed. Nothing had been run, scored or appended.

## Changelog R4 (validator audit of R3 part 2, `VALIDATION-R3-RULINGS.md`, 2026-12-04; before F2)

| Item | Fix (where) |
|---|---|
| **M1** The reference sharp book "not offered" ≠ "pulled" | For T-MKT, the reference-book reference is defined at the **decision** stage. A pick is **Reference-book-eligible** only if the decision eu file has a fresh two-sided reference-book quote at exactly L for (player, market). Otherwise its reference-book class is `ref2_not_at_L_at_decision` (sub-reason `not_offered`, `other_point`, `stale` or `one_sided`): outside CLV_ref2, cov_ref2 and (b)_ref2, counted in (u). A missing decision eu file, or a market it didn't request, is `market_not_captured` for the reference sharp book. `market_pulled` for the reference sharp book now means "at L at decision, absent at close" only. T-REF2 picks are reference-book-eligible by construction (§3.3) (§3.4, §5.1) | ⟦redacted⟧
| **M2** R2 fallback clock | Fallback settle commit target ≤ 2026-12-28 (TNF K_settle + 11 d). In the fallback only, the 14-day `unsettled` clock starts at the **later** of K_settle + 42 h and the settle commit's `edge-proofs` receipt, so a late build never turns picks into losses. If no settle commit exists by a look, ROI is "not available", the ROI guard fails and no family can flip; CLV is unaffected. Settlement constants and the alias table are frozen at the F1 sha; a later settle commit may not change them (DI checks the diff); aliases are never added for a game whose stats file is already in the store; the settle commit is tested on synthetic and 2024 data only, with a written attestation that no 2026 stat or snap file was opened (§3.4; FREEZE-CHECKLIST §5) |
| MDE of the full pass rule | §5.4 states that the pass rule, including (b), needs about **0.45 + q·2.4 pts** at L2 (q = share of picks imputed at the 10th percentile). Cap: if q > 5% for either reference at a look, the look report prints the effective MDE beside the result and the validator writes a power note; the rule doesn't change. q is reported from L0 on (§5.4, §5.1 (u)) |
| S1 | T-MKT × the reference sharp book: CLV_ref2 = margin + **basis** (p_ref2,dec − p_fair,dec) + the reference sharp book's own drift (π_ref2,close − p_ref2,dec), on reference-book-eligible picks; the cross-source unchanged-close share is "n/a (different sources)" (§1, §5.1) | ⟦redacted⟧
| S2 | `unmapped_player` follows pending → `unsettled` → −1 in (r), counted in (u) (§3.4) |
| S3 | Completeness and the `market_not_captured` share are reported per file type and per reference; a validator feasibility note if one reference's close is missing for > 10% of a week's games (§5.5) |
| S4 | Pessimistic fill when the same book has no main pair at L at K−75m: the worst price for the pick's side among the fresh licensed books at L in the K−75m file; if none, the decision price. Count reported (§3.4) |

Substance: M1 narrows the T-MKT the reference sharp book population using decision-time information only (no survivorship); M2 and the q rule are stricter or disclosure-only. No threshold, α, floor, τ, configuration or |U| changed. Nothing run, scored or appended; no price, stat, snap or outcome file opened. ⟦redacted⟧

## Changelog R5 (F1 validation, `F1-VALIDATION.md` §9 item 2, 2026-12-04; before F2)

| Item | Fix (where) |
|---|---|
| **M4** clock base | The `unsettled` clock runs 14 days from **K_settle + 42 h**, the first moment settlement may happen, as the code does (`settle.py`); in the fallback, from the later of that and the settle receipt. One clock base in both paths. The validator ruled the code is the intended rule; nothing had been settled on 2026 data (§3.4) |
| **S2** look code | The look code is committed, validator-audited and its sha written to `edge-proofs` before any L1 quantity is computed; it reuses `summary.cr2_mean_ci` and `summary.webb_p` with the frozen constants (§5.3) |
| DI game status (code sha `8e187385`) | Leaving the schedule no longer voids. A void needs positive evidence: rescheduled (> 24 h or a later week), relocated, or `not_played` (no row for the game in either stat file while the same week's other games have rows, at the end of the clock). A missing schedule row stays pending (`schedule_row_missing`), and only a week-wide data gap becomes `unsettled` (§3.4) |

No threshold, α, floor, τ, configuration or |U| changed. Nothing run, scored or appended; no outcome file opened.

## Changelog R6 (R7 and R8 in; the premature F2 mark voided, 2026-12-04; before the new F2)

| Item | Change (where) |
|---|---|
| Void F2 mark | The "FROZEN at F2" status committed at tools `98462ee` (file sha256 `e604f222…`) was premature: R7 and R8 did not exist. It is void. Nothing was appended to the registry or ledger, nothing was pushed to `edge-proofs`, no CLV or ROI value was computed, and no decision was taken on it. History is not rewritten; F2 is redone on the R6 sha (header, §9; ruling in [internal]) | ⟦redacted⟧
| R8 | τ̂_w = **0.19 pts** (DerSimonian–Laird on the OC dev per-pick rows, game-clustered within week), one-sided 95% upper bound **0.27**, ANOVA cross-check **0.08**. §5.4 reprinted exactly as in `R8-TAU-W.md`; floors unchanged; 0.5 stays the planning value (§5.4) |
| R7 | k₉₀,m is the p90 of the **alt-point** slopes only (one book's prices at several points at one time); null if n_alt < 100; line-move slopes are reported, not used. Table [internal], sha256 `927c829c21568d6d8109fa005ff645dcd37f369ecc55176da3aa15298d4aa5fd`. The source was narrowed after the v1 values were seen (validator ruling, `R8-TAU-W.md`); the change is one-signed (alt-only raises every k₉₀, so CLV_pess only gets more pessimistic) and disclosed here (§3.4, §7.1) | ⟦redacted⟧
| Counter | R7 (`S4-EDGE-R7-K90-001`) and R8 (`S4-EDGE-R8-TAUW-001`) are counted dev descriptive records appended **before** the 32: N 427 → 429 → 461 (§5.2, §7.3) |

No floor, α, threshold, τ, configuration or |U| changed. No outcome, stat, snap, 2025 or 2026 file was opened.

## 0. Plain-language summary, and why to expect it to fail

**What we test.** ADR 0008 lets the app show market facts:
- the best price across licensed books;
- the no-vig "fair" odds;
- how far a price sits above fair.

The question is whether a price we flag as above fair is really a good bet, or only noise in the books' averages.

The test is the **closing line**. Take the prices we flag about two hours before kickoff. If they are, on average, better than the market's fair price just before kickoff, the flag carries information. That is closing-line value (CLV). We also record each bet's result for a realised return. A return needs far more bets to mean anything (§5.4), so it is a guard, not the test.

**Two families of flags:**
- **T-MKT:** a licensed book's best price is at least 2% above the market's fair price, using ADR 0008's method `no_vig_mean_at_line_v1`. If it passes, this is the only flag the app may highlight as an edge, and only in the tested form (§5.6).
- **T-REF2:** a licensed ("soft") book's price is at least 2% above the reference sharp book's no-vig price at the same line. **This is research only.** Reference-book prices aren't licensed for display, so even a pass would not appear in the app until the licence and counsel allow it. ⟦redacted⟧

**Why I expect a null or a negative.** On dev 2023–24, a related strategy had CLV of **about −1.3 pts** over 1,800 bets. It bet same-line discrepancies against an all-opinion median close, so the figure is indicative only, not like-for-like. Books that look generous against an average are often the ones about to move away from us. T-REF2 has a better prior, but B3 found that most hour-scale lead–lag is the books' own. ⟦redacted⟧

**One built-in caution (M9).** A flagged price starts at least ≈ 1 pt above fair by construction. If nothing moved before kickoff, the consensus CLV would just repeat that margin. So we report the margin and the drift separately, and the reference-book reference must pass as well. ⟦redacted⟧

**A negative is a useful outcome.** The app then says "Closed: flagged prices did not beat the closing price", with the record linked.

**When we'll know.** An early verdict in mid-February 2027 is implausible. It would need an effect of ≈ 1.5 pts or more. The full verdict needs ≥ 1,800 picks and ≥ 20 qualifying weeks, which is **about December 2027**. That date is also the latest possible: "Tracking" ends there whatever the result.

## 1. Hypotheses

| Id | H0 → H1 (one-sided) | Primary estimand | Role |
|---|---|---|---|
| **H-TMKT1** | H0: E[CLV_cons] ≤ 0 **or** E[CLV_ref2] ≤ 0. H1: both > 0 | T-MKT picks at the K−2h decision snapshot | Primary, family T-MKT | ⟦redacted⟧
| **H-REF2** | The same H0 and H1 | T-REF2 picks at the same snapshot | Primary, family T-REF2 (research finding only, §5.6) | ⟦redacted⟧
| H-ROI | — | Realised flat-stake return per decided pick, per family | Guard only (§5.6); never the test |
| H-DESC | — | Rates, coverage, line moves, margin and drift, per market and per book | Descriptive |

The test within a family is intersection–union (both references must pass). Holm runs across the two families at each look, with m = 2.

**Definitions** (EDGE-PROGRAM §1). A pick is on side s at point L, at decimal price d.
- **CLV_ref** = `π_ref,close(s | L) − 1/d`, in percentage points ("pts").
- **π_cons,close** = `no_vig_mean_at_line_v1` at the close snapshot, taken over the fresh licensed books posting **exactly L**, with at least 2 books.
- **π_ref2,close** = the reference sharp book's proportional no-vig at the close, at exactly L. ⟦redacted⟧
- **p_dec(s)** is the family's own decision probability: `p_fair,dec(s)` for T-MKT, `p_ref2,dec(s)` for T-REF2 (R3 Q4). ⟦redacted⟧
- **Margin** = `p_dec(s) − 1/d`. It is ≥ τ/d by construction.
- **Drift_ref** = `π_ref,close(s | L) − p_dec(s)`, for ref ∈ {cons, ref2}. ⟦redacted⟧
- **CLV_ref = margin + drift_ref**, for both families and both references.
- **T-MKT × the reference sharp book (R4 S1):** on reference-book-eligible picks (§3.4), drift_ref2 splits further into **basis** = `p_ref2,dec(s) − p_fair,dec(s)` (consensus vs the reference sharp book at the decision) and the reference sharp book's own drift `π_ref2,close(s | L) − p_ref2,dec(s)`. ⟦redacted⟧

## 2. Data and capture timing

| Source | What | knownAt | Notes |
|---|---|---|---|
| Forward capture (`odds-live-capture.py`, frozen forward-v1; host per Amendment 1) | us + us2, the 7 markets of §3.1, at K−24h, K−135m (the K−2h file), K−75m and K−10m | C3: max(snapshot `timestamp`, book `last_update`) | Read as **files only**, never imported or run from `runtime/` |
| Reference-book side capture | eu, `bookmakers=the reference sharp book`, the same 7 markets and offsets | Same | `research_only: true, us_licensed: false`; never displayed | ⟦redacted⟧
| Public player stats 2026 player stats and snap counts (named columns only, A3) | The stat value and played status per picked player: `stats_player_week_2026.csv` (release `stats_player`) and `snap_counts_2026.csv` (release `snap_counts`), fetched daily by a settlement fetcher into [internal] with a manifest (R2, §3.4) | File fetch time | Read only by the job, after final + 36 h (§3.4 Q5 rule) | ⟦redacted⟧
| Public player stats 2026 weekly rosters (identity columns only: `season`, `week`, `team`, `full_name`, `first_name`, `last_name`, `football_name`, `gsis_id`, `alt_id`) | Player mapping (R2); pre-game identity data, not outcome data | File fetch time; only a snapshot fetched **before kickoff** is used | Existing twice-daily snapshot; never the `status` columns | ⟦redacted⟧
| Public player stats 2026 schedule (column-restricted; no score or result columns) | Season, week, game type, scheduled kickoff | — | §3.5 | ⟦redacted⟧

The tracker spends **no extra odds-feed credits** in v1. ⟦redacted⟧

**Inputs don't depend on the plan (R3).** The only price inputs are the frozen forward-v1 us + us2 files and the reference-book eu files above. Our odds feed plan (20K now, 5M later), the `ACTIVE_PROFILE` selector (A or B) and any display stream never add, remove or replace an input, and never change a rule or constant of §3–§5. The display stream is never an input. A change to the forward capture's own settings follows forward-v1 Amendment 1 (AM1-A8) and shows up here only through `capture_level` and `market_not_captured`. **`ACTIVE_PROFILE` (R3 Q9):** the tracker records the selector and its sha in its heartbeat only; a missing or invalid selector raises an alert and never gates observe, prove, close, settle or summarise. ⟦redacted⟧

## 3. Eligibility and the flag rules (frozen at F2)

### 3.1 Universe
- **Games:** NFL REG and POST games whose decision file has a `fetched_at` after the F4 GitHub receipt. Postponed or relocated games are void and counted. **For S3a/b** (which also uses K−24h and K−75m), a game enters only if its K−24h file is after F4 as well (R3).
- **Kickoff:**
  - for all timing rules except lateness, kickoff is the decision file's `commence_time`;
  - for the late rule (§3.4), kickoff is the earlier of the actual kickoff (when the schedule or the capture records it) and `commence_time`.
- **Markets (7):** `player_pass_yds`, `player_pass_tds`, `player_rush_yds`, `player_rush_attempts`, `player_reception_yds`, `player_receptions`, `player_pass_attempts`.
- **Books:** `books_v1`, Licensed class only, one feed per operator. Offshore, DFS and Other books are counted, never used. A book outside `books_v1` is excluded and counted. A new BookSet version starts a new family version (§9).
- **Fresh:** the book's `last_update` is within 30 min (`odds.StaleAfter`) of the snapshot's `fetched_at`.
- **One pair per book (R3 Q8):** a book posting several points for one (player, market) in a main-market response contributes one two-sided pair, the one closest to even (smallest |p_over − p_under| of raw implied probabilities; ties to the lower overround, then the lower point). This is `odds_hist.main_line`, the rule used by R7 and the OC dev rows. It applies to the decision, fill and close files alike. The book's other points are never used, not even as the flagged price. A book with several points and no two-sided pair contributes nothing. Counts per book go to (u).
- **Observation:** one per (game, player, market, offset). **Every** observation is recorded and proven (§3.4, M2).
  - **`capture_level` (R3):** each observation carries the forward guard's degradation level (0–4) recorded for the file it came from, and, for the reference sharp book, whether that file exists or the guard refused it. The level is read from the capture manifest's metadata, never inferred from prices. ⟦redacted⟧
- **`market_not_captured` (R3):** if a market wasn't requested in a file, (game, market, offset) gets a counted exclusion with this reason, proven like an observation. It is never recorded as an observation with zero books and never as `market_pulled`.

### 3.2 T-MKT flag (decision file: the K−135m snapshot, `fetched_at` in [K−150m, K−120m])
1. Line and fair price as Go: `modal_two_sided_v1`, then `no_vig_mean_at_line_v1` at that line (`compare.FairAt`).
2. **The fair price comes from ≥ 4 books at the line.** This is set a priori: with 2–3 books, the flagged book is a third or more of its own benchmark.
   - **Pass attempts at `capture_level` ≥ 1 (R3):** the forward capture doesn't fetch us2 books for this secondary market, so the fair price uses the us books present in the file. The ≥ 4 rule is unchanged; an observation with fewer than 4 books is excluded as `fewer_than_4_books`, as for any market.
3. The best price per side is chosen as in `compare.BestPrice`, and its EV is `ev = p_fair·(d − 1) − (1 − p_fair)` (`compare.EV`).
4. **Flag if ev ≥ τ = 0.02.** This round number is set a priori and is not tuned on any data.
5. One pick per (game, player, market). If both sides qualify, take the higher ev; a tie goes to the over.

The fair price includes the flagged book itself, which makes the rule conservative. A leave-one-out version is S4.

### 3.3 T-REF2 flag (the same decision window) ⟦redacted⟧
1. Take the reference sharp book's two-sided quote at point L_ref2 in the decision eu file, fresh by the same 30-min rule. Compute its proportional no-vig p_ref2. ⟦redacted⟧
2. For every fresh licensed book posting a side at exactly L_ref2: `ev_ref2 = p_ref2·(d − 1) − (1 − p_ref2)`. ⟦redacted⟧
3. **Flag if the best ev_ref2 ≥ 0.02.** One pick per (game, player, market). A tie goes to the lower book id. ⟦redacted⟧

### 3.4 Proof, close, fill and settlement
- **Proof deadline (M1).** The deadline is set per game and decision offset o. It is the earlier of (a) the `fetched_at` of that game's **next later capture file** after o (for o = K−135m, that is the K−75m file) and (b) kickoff (§3.1). Inactives are posted at about K−90m and the close file lands after K−10m, so no pick can be proven after later information exists.
  - **What must be proven by the deadline (M2):**
    - every observation object for (game, o);
    - one pick object per family, **even when empty**;
    - any game-level exclusion record.
  - A pick object whose GitHub receipt lands **at or after** the deadline is **late**: excluded and counted, per week. Receipts have whole-second resolution, so the comparison floors the deadline to the second: a receipt in the same second as the deadline is late (R3 Q3).
  - If the observations for (game, o) are late, every pick of that game at o is excluded.
- **Close snapshot:** the forward capture's K−10m file, and the reference sharp book's K−10m file. These are targets only, never inputs. A close file is usable only if its manifest status is `ok` and its `fetched_at` is before kickoff (the late-rule kickoff, §3.1); otherwise it counts as missing. ⟦redacted⟧
- **The reference sharp book eligibility, set at the decision (R4 M1).** For each T-MKT pick, the observation records from the decision eu file whether the reference sharp book had a fresh two-sided quote at exactly L for (player, market). Only such picks are **Reference-book-eligible**; the others get the reference-book class `ref2_not_at_L_at_decision` (sub-reason `not_offered`, `other_point`, `stale`, `one_sided`): excluded from CLV_ref2, outside cov_ref2 and (b)_ref2, counted in (u), and never reclassified at the close. A missing decision eu file, or one that didn't request the market, gives the reference-book class `market_not_captured`. T-REF2 picks are eligible by construction (§3.3). This is proven with the observation, before any later information exists. For T-MKT, (c-ref2), cov_ref2 and the reference-book floor therefore cover reference-book-eligible picks only; the look report states their share. ⟦redacted⟧
- **The two references are independent (R3 Q7).** Each is classified from its own close file. A missing or unusable forward close file never removes the reference-book reference, and the reverse. ⟦redacted⟧
- **Close classes (M3), per pick and per reference.** Five classes; no class voids a pick:
  - `same`: a close exists at exactly L, so CLV is evaluable;
  - `moved_favour` and `moved_against`: there is no close at L, but a close modal point L′ ≠ L exists. A move is in the pick's favour when the pick is an over and L′ > L, or an under and L′ < L;
  - `unresolved` (R3 Q1): the prop is still posted in that reference's close file, but there is no computable reference at L (fewer than 2 fresh licensed books two-sided at L; or, for the reference sharp book, a stale or one-sided quote at L) and no modal L′ ≠ L. Excluded from that reference's CLV, counted, **inside** its (cov) denominator, and in (b) at the pessimistic value below; ⟦redacted⟧
  - `market_pulled`: no licensed book (or, for the reference-book reference and a reference-book-eligible pick, no reference-book quote) posts the (player, market) at any point in a usable close file that requested the market. **R3 Q2: not a void.** Excluded from that reference's CLV, counted, **inside** its (cov) denominator, and in (b) at the pessimistic value below. The bet settles by the stat rules: a scratched player is void at settlement because he took no snap, while a player who played after a pull settles as a win, loss or push. (R1 voided the pick; a pull is often late news against it, so that void could hide losses.) ⟦redacted⟧
  - `market_not_captured` (R3): the market wasn't requested in that reference's close file, or that reference's close file is missing or unusable (for example a budget refusal). The pick is excluded from that reference's CLV, counted, and left out of that reference's (cov) denominator and of (b); the missing file counts against completeness (§5.5). Its ROI still settles. This is a capture failure, never evidence about the market, and never `market_pulled`.
- **Bounding imputation (M3), for picks with no same-point close:**
  - `moved_favour`: CLV_lb = `π(s | L′) − 1/d`. This is a valid lower bound, because π(over | L) ≥ π(over | L′) when L′ > L, and symmetrically for unders.
  - `moved_against`: CLV_pess = `π(s | L′) − k₉₀,m · |L − L′|/0.5 − 1/d`. Here k₉₀,m is the **90th percentile per-half-point probability slope** for market m. It is the p90 of the **alt-point** slopes (one book's prices at several points at one time; line moves are not used) on dev 2023–24 prices only (R7, R6), null if n_alt < 100, read from [internal] (sha256 `927c829c21568d6d8109fa005ff645dcd37f369ecc55176da3aa15298d4aa5fd`) and frozen at F2. If R7 yields no slope for a market, or no reference exists at L′, CLV_pess is the 10th percentile of that family's evaluable CLV_ref at the look. ⟦redacted⟧
  - `unresolved` and `market_pulled` (R3 Q1, Q2): CLV_pess = the 10th percentile of that family's evaluable (`same`) CLV_ref at the look, per reference.
- **Pessimistic fill (secondary):** the worse, for us, of the decision price and the same book's price at the same point in the K−75m file. If that book has no main pair at L at K−75m (R4 S4), the worse of the decision price and the worst price for the pick's side among the fresh licensed books at L in the K−75m file; if none is at L, the decision price. The count is reported.
- **Settlement (R2, specified in R3 Q5–Q7).** The stat after final + 36 h decides the bet:
  - over wins if the stat > L; under wins if the stat < L;
  - push if the stat = L (on whole-number lines);
  - **void** only if the player took **no snap at all** (below) or the game was postponed or relocated. A void is refunded, never a loss. No close class voids a bet (Q2).
  - **Source.** Public player stats `stats_player_week_2026.csv` (the market's stat column, keyed by `player_id` + `game_id`) and `snap_counts_2026.csv` (`offense_snaps`, `st_snaps`, keyed by `alt_player_id` + `game_id`), fetched daily into the data store with a manifest (file sha256, `fetched_at`). These are a **proxy** for the official stat the books settle on; the public label says "settled on public player stats". The count of picks whose stat is within 1 unit of L is reported in (u). ⟦redacted⟧
  - **When (Q5).** No score or result column is ever read to learn "final". A pick settles only when all three hold: (i) now ≥ K_settle + 42 h (final ≤ kickoff + 6 h, + 36 h), where K_settle is the later of the decision file's `commence_time` and the latest schedule kickoff; (ii) both the stats and the snaps file used have `fetched_at` ≥ K_settle + 42 h; (iii) both files contain at least one row for the game's `game_id` (checked on id columns only). The **first** such pair of files settles the pick; its shas go into the settlement record.
  - **Game status (R5; positive evidence only).** A data gap never voids, and a game that was not played never becomes a loss. In order:
    1. **Postponed (void):** a schedule snapshot lists the `game_id` with a kickoff more than 24 h after the decision `commence_time`, or under a later week. **Relocated (void):** the schedule's `home_team`/`away_team` change (venue isn't read). Shorter delays move K_settle and nothing else.
    2. **Played:** the stats or the snaps file contains at least one row for the `game_id` (id columns only). The picks settle at pick level, and pick-level gaps follow the 14-day `unsettled` rule.
    3. **Not played (void, `not_played`, with a DI alert):** by the end of the `unsettled` clock, neither file, fetched at or after that time, has any row for the `game_id`, while both have rows for other games of the same season and week. This covers a cancelled game whether or not its schedule row remains.
    4. **Otherwise pending.** A missing schedule row is `schedule_row_missing`: it is never a void by itself, counts toward completeness, and uses the decision `commence_time` as K_settle. If at the end of the clock the files lack the whole week (a data gap), the picks become `unsettled` (−1 in (r)) as for any gap.
  - **Player mapping (Q6).** Resolved at the **close stage** (kickoff + 15 min) and written into the close record, so it is proven before any stat file exists. Input: our odds feed `description` and the game's two teams; the latest weekly-roster snapshot fetched **before kickoff**, identity columns only (§2). Rule: normalise names (case, punctuation, the suffixes Jr/Sr/II/III/IV removed); match on `full_name`, then `football_name` + `last_name`, within the two teams' rows for that season and week. **Exactly one** match gives (`gsis_id` → `player_id`, `alt_id` → `alt_player_id`); zero or several gives `unmapped_player`. An alias table may add entries only from roster or players-file identity data, is versioned and sha-pinned in the frozen code **at the F1 sha** (empty is acceptable), and no alias is ever added for a game whose stats or snaps file is already in the store (R4 M2). The mapping version and the roster file sha go into the close record. ⟦redacted⟧
  - **Participation (Q6, the special-teams rule).** played = `offense_snaps` > 0 **or** `st_snaps` > 0 (US books' house rules void a player prop only when the player doesn't take part; any snap counts, so this rule makes the fewest voids). Also played: no snap row, but a stat row exists for the player and game (a recorded stat implies participation). Void only when the snap row shows **explicit** 0 offensive and 0 special-teams snaps and no stat row exists. A snap row with 0/0 but a stat row present is a conflict: `pending` with an alert.
  - **Missing is never zero (Q7).** No snap row and no stat row, or played but no stat row, keeps the pick `pending` (a player with snaps and no row in the stats file is not assumed to have 0). Each daily settle retries with the newest files.
  - **Unsettled.** A pick still `pending` 14 days after K_settle + 42 h (the first moment settlement may happen; R5) becomes `unsettled`: an exclusion, counted per reason. This includes `unmapped_player` (R4 S2). **In the R2 fallback only** (FREEZE-CHECKLIST §5), the 14 days run from the later of K_settle + 42 h and the `edge-proofs` receipt of the settle commit; until that commit exists no pick becomes `unsettled`, ROI is "not available" and the §5.6 ROI guard fails. ROI counts it as a **loss** (−1 unit), with the ROI that excludes it printed beside (§5.1 (r)). That is a bound, not an assumed stat.
  - **Frozen settlement constants (R4 M2).** The stat and snap columns, `played_rule` (`any_snap_v1`), the 42 h, 24 h and 14-day constants and the alias table are frozen in the code at the F1 sha. A later settle commit (fallback) may not change any of them; DI checks its diff.
  - **Corrections.** After the settling files, the job re-reads the newest files daily for 14 days. A changed stat or played flag is logged as an appended `stat_correction` record; it never changes the settled result.
- **Decided pick:** a win or a loss. ROI per decided pick at flat 1 unit is `d − 1` for a win and −1 for a loss.

### 3.5 Week key and clusters
- **The cluster key is (season, week)** from the schedule: 2026 REG weeks 14–18; POST rounds 19–22. In each season, the Conference round and the Super Bowl form one cluster.
- **A qualifying week** has ≥ 4 eligible games and ≥ 20 CLV-evaluable picks in the family. Non-qualifying weeks stay in every estimate, but they don't count toward the week floors.

## 4. Baselines and controls
- **The null:** CLV ≤ 0. No model is involved.
- **The unflagged universe (descriptive):** the mean CLV_cons of the best price on **both sides** of every K−135m observation.
- **The matched contrast (C1, replaces the random-side control):** flagged picks minus matched unflagged best prices. They are matched on market, the fair book count (4, 5, 6, ≥ 7) and the ev decile below τ, as in OC. It answers whether the flag beats simply taking the best price.

## 5. Evaluation rules

### 5.1 Estimands

| Id | Definition | Role |
|---|---|---|
| **(c-cons)** | Mean CLV_cons over `same`-class picks | **Primary**, with (c-ref2) | ⟦redacted⟧
| **(c-ref2)** | Mean CLV_ref2 over `same`-class picks for the reference-book reference | **Co-primary**, binding (M9) | ⟦redacted⟧
| (c-dec) | (c-cons) and (c-ref2) each split into mean margin + mean drift_ref (§1; p_dec is the family's own decision probability, R3 Q4); per reference, the share of picks whose close equals p_dec to 1e-9 | Mandatory beside (c-cons) and (c-ref2) (M9 d) | ⟦redacted⟧
| (b) | (c-cons) and (c-ref2) recomputed over `same` + `moved_*` + `unresolved` + `market_pulled` picks with the M3 bounding values (R3 Q1, Q2) | Guard (§5.6), at the look's α | ⟦redacted⟧
| (m) | Among moved picks, the share that moved in the pick's favour | Descriptive |
| (cov) | Per reference: `same` picks ÷ all picks except those of postponed or relocated games and that reference's `market_not_captured` picks (the settlement's no-snap voids are not removed, so no outcome file enters (cov)) (so `unresolved` and `market_pulled` count against it, R3); the count per class | Guard (§5.6) |
| (r) | Realised ROI per decided pick, with `unsettled` picks counted as losses (R3 Q6); the ROI that excludes them is printed beside it | Guard; always shown with its CI (M9 c) |
| (e-close) | Mean `d·π_cons,close − 1`, and the ratio of mean close EV to mean decision EV | Descriptive (how much of "above fair by x%" survives) |
| (h) | Hit rate on decided picks against the mean break-even | Descriptive; no hit-rate claim before about 1,400 decided per market (C13) |
| (u) | Picks per week; the flag share of the universe; exclusions by reason (including `market_not_captured`, `unmapped_player`, `unsettled`); late proofs per week; CLV by close book count; picks and CLV by `capture_level`; books posting several points (Q8); picks settled within 1 unit of L; per reference q, the share of picks imputed at the 10th percentile in (b); for T-MKT, the reference-book-eligible share and the `ref2_not_at_L_at_decision` sub-reasons (R4) | Descriptive, public | ⟦redacted⟧

### 5.2 Pre-declared configurations (|U| = 32, counted at start; see §7.3 for how)

| Id | Configuration | Count |
|---|---|---|
| **P-MKT, P-REF2** | §3.2 and §3.3 as written; (c-cons) and (c-ref2) | 2 | ⟦redacted⟧
| S1a/b | τ = 0 | 2 |
| S2a/b | τ = 0.04 | 2 |
| S3a/b | The first flag across decision offsets {K−24h, K−135m, K−75m}, each with its own §3.4 deadline | 2 |
| S4 | T-MKT with a leave-one-out fair price (≥ 3 books remaining) | 1 |
| S5a/b | Pessimistic fill | 2 |
| S6a/b | The consensus close restricted to ≥ 3 books at L | 2 |
| S7a/b | (b), the bounded analysis (also a guard) | 2 |
| S8 | T-REF2 with a Shin no-vig for the reference sharp book (relevant to the pass-TD lines away from 0.5) | 1 | ⟦redacted⟧
| C1a/b | The matched contrast (§4) | 2 |
| M-x | P on each market alone (per family × 7 markets) | 14 |

Only P-MKT and P-REF2 are tested. S7 is a pass condition (§5.6), never a rescue. Everything else is reported with its CI, labelled secondary. **"Selected from N"** = N_program at the look, read from `counts()`, never from this text: 427 at the time of writing; +2 when the R7 and R8 dev records are appended before F3 (429); **+32 at F3 (expected 461)**; then **+1 per look-result record** (§7.3). Any unrelated record appended in between adds to it (R3). ⟦redacted⟧

### 5.3 Clustering and the CI method
- **The primary cluster is (season, week).** A family passes a look only if **both** of these reject at the look's α:
  - (i) CR2 cluster-robust t with G − 1 df;
  - (ii) a **restricted (null-imposed) wild cluster bootstrap** by week with Webb six-point weights, one-sided percentile-t. It uses full enumeration when G ≤ 6, and 99,999 draws otherwise, with fixed seed 20261203.
- **Game-clustered CR2** is reported beside these. A disagreement in sign is printed in the look report and blocks a flip until the validator's written note (a recorded disagreement, not a new test).
- The family p-value is the largest of the four (two references × two methods). Holm runs across the two families.
- **Look code (R5).** The look code is committed, validator-audited and its sha written to `edge-proofs` before any L1 quantity is computed (≈ 2027-02-16); it reuses `summary.cr2_mean_ci` and `summary.webb_p` with the frozen constants.

### 5.4 Minimum n, power and timeline (M7)

**Floors (unchanged by R8):**

| Look | Consensus `same` picks | The reference sharp book `same` picks | Qualifying weeks | ⟦redacted⟧
|---|---|---|---|
| L1 | ≥ 600 | ≥ 300 | ≥ 6 |
| L2 | ≥ 1,800 | ≥ 600 | ≥ 20 |

**MDE (pts; 80% power; σ 1.9 pts per pick, deff 1.5; MDE ≈ (t_α,G−1 + t_0.2,G−1) × SE, SE = √(σ²·deff/n + τ_w²/G)).** Recomputed by the validator (R8 reproduces every cell of the R5 table with this formula). R8 columns: τ̂_w = 0.19 (DL on the OC dev rows) and its one-sided 95% upper bound 0.27 ([internal]). ⟦redacted⟧

| Look | τ̂_w = 0.19 (R8) | τ_w = 0.25 | τ_w = 0.27 (R8 upper 95%) | **τ_w = 0.5 (planning)** | τ_w = 1.0 |
|---|---|---|---|---|---|
| L1, Holm first test (α 0.00125), consensus n 600 | 0.80 | 0.91 | 0.95 | **1.47** | 2.73 |
| L1, Holm, reference-book n 300 (binding) | 1.01 | 1.10 | 1.13 | **1.59** | 2.80 | ⟦redacted⟧
| L2, Holm first test (α 0.01125), consensus n 1,800 | 0.23 | 0.26 | 0.27 | **0.42** | 0.77 |
| L2, Holm, reference-book n 600 (binding) | 0.35 | 0.37 | 0.38 | **0.49** | 0.81 | ⟦redacted⟧

The intersection–union requirement lowers power a little further.

**Reading the table:**
- The effect of interest is the **drift**: the part of CLV beyond the built-in margin of about 1 pt (§5.8). A plausible drift for a price-only flag is a few tenths of a point at most.
- **An L1 efficacy pass is implausible.** L1 is mainly a futility look.
- **L2 can detect ≈ 0.45–0.5 pts** at the planning value τ_w = 0.5, and ≈ 0.23–0.38 pts across the R8 estimate and its upper bound, for the (c-cons) and (c-ref2) tests. ⟦redacted⟧
- **The full pass rule needs more (R4).** The bounded analysis (b) is a pass condition at the same α, and each `unresolved` or `market_pulled` pick enters it at the 10th percentile, about μ − 1.28σ. So the pass rule needs about **0.45 + q·2.4 pts** at L2, with q the share of such picks (0.52 at q = 3%, 0.57 at 5%, 0.69 at 10%), plus the `moved_against` slope penalty. q is reported from L0 on. **Cap q = 5% per reference:** above it, the look report prints the effective MDE beside the result and the validator writes a power note. The rule doesn't change.
- **Coverage delays the floors.** At 90 picks a week and 85% coverage, 1,800 consensus `same` picks take about 24 qualifying weeks (≈ 2027 W17), inside the L2 deadline. After R4 M1, the 600 reference-book floor is the likeliest to bind. ⟦redacted⟧
- **τ_w (R8).** Estimated from the OC dev P|E1 per-pick rows (prices and closes only; 1,746 picks, 43 weeks): **0.19 pts** (DerSimonian–Laird, game-clustered within week), one-sided 95% upper bound **0.27**, ANOVA sensitivity 0.08; by season 0.25 / 0.11. The planning column stays at 0.5 because the OC rows are one market with a different flag, snapshot and close reference; the estimate informs the table and changes no floor, α or rule. The same rows give a per-pick SD of 1.82 pts and a week deff of 1.20, so σ 1.9 with deff 1.5 plus τ_w is conservative. R8 is a counted dev descriptive record (`S4-EDGE-R8-TAUW-001`).

**Why these floors:**
- Weeks bind, not n: the pick-level MDE at 1,800 picks is 0.154 pts.
- 20 weeks is the program's `claim_ok` floor. It **tightens** EP §3's approved "≥ 8 weeks", because an "Edge" label is a public claim. The AUTHORIZATION entry records this tightening (§7.2).
- ROI can't be tested in any feasible window. The ROI MDE is ≈ 8 pts at 1,800 picks, and +2% needs ≈ 17,700–35,400 picks (VD §D.5).

**Timeline (go-live W15, TNF 2026-12-17).** The picks rate is unmeasured: 90–150 a regular week here, 150–300 in EP §3.

| Point | Qualifying weeks | Picks per family | What can happen |
|---|---|---|---|
| L0, after 3 covered weeks (≈ 2027-01-05) | 3 | 270–450 | Feasibility counts only |
| **L1**, 2026 season end + 36 h (≈ 2027-02-16) | 6 (W15–W18, WC, DIV) | **≈ 420–690** (WC has 6 games, DIV 4) | Probably not computed at the low end; futility possible; efficacy implausible |
| **L2**, the first Tuesday with all floors met | 20 (≈ 2027 W14) | ≥ 1,800 | The full verdict, **≈ mid-December 2027**; at the latest, 2027 season end + 36 h |

### 5.5 Looks, α, stopping and decision rules

- **No scoring before freeze.** Nothing is computed on 2026 prices before F4. Picks are never back-filled.
- **The public running numbers are descriptive.** Every public CI carries the text "descriptive, not the test; verdict at L2 (by <date>)". A change to §1–§5 after the first covered decision snapshot is a §9 deviation that **starts a new family version** (counted).
- **α:** one-sided 0.025 per family, split by Bonferroni into **L1 0.0025** and **L2 0.0225**.
  - Holm at each look always uses **m = 2**, even if a family closed at L1.
  - An uncomputed L1 does **not** carry its 0.0025 to L2.
- **L0 (counts and capture health only):** if a family averages fewer than 40 picks a week, or completeness falls below 90%, the validator writes a feasibility note. The rules don't change.
- **L1, per family:** computed only if the L1 floors are met.
  - **Efficacy:** the §5.3 test at 0.0025, plus every §5.6 guard → eligible for "Edge".
  - **Futility:** the CLV_cons 95% CI upper bound < 0 under both week methods → `closed` (§5.7).
  - Otherwise, continue.
- **L2:** the §5.3 test at 0.0225 if the floors are met, otherwise "inconclusive".
  - Pass plus the §5.6 guards → eligible for "Edge".
  - Anything else → `closed` (§5.7), reported three-way.
- **Reconciliation at every look (M2):** the flags recomputed from the proven observations must equal the proven picks. Any mismatch → the look is void and the family is halted until DI explains it.
- **Operational stops** (the gap is permanent):
  - a pick-id collision with different content;
  - late proofs above 5% of a week's picks;
  - two consecutive weeks below 90% capture completeness (defined below);
  - a reconciliation mismatch;
  - any read outside §2.
- **Capture completeness (R3)** = files present ÷ files due, per (season, week).
  - **Due:** for each covered game (§3.1) that isn't postponed or relocated, five files: forward K−135m, K−75m and K−10m, and reference-book K−135m and K−10m. ⟦redacted⟧
  - **Present:** the file exists with a manifest status `ok` and a `fetched_at` inside its offset window. A file present at a degraded `capture_level` counts as present; markets it didn't request are counted as `market_not_captured`, not as missing files.
  - Not due: K−24h files (S3 only) and openers. Their absence is reported, never counted here.
  - **Per file type (R4 S3):** completeness and the `market_not_captured` share are also reported per file type and per reference. If one reference's close file is missing for > 10% of a week's covered games, the validator writes a feasibility note; the rules don't change.

### 5.6 What flips a market from "Tracking" to "Edge" in the UI

Every condition below must hold. The job sets `stage` only from a validator-signed look; the Go API never derives it.

1. **The family passes** at L1 or L2 (§5.5).
2. **Guards on the same picks, at the look's α:**
   - **coverage (cov) ≥ 85%** for both references, which is mechanical. The OC dev run had 3.6% without a close;
   - **the bounded analysis (b) also passes** the §5.3 test for both references;
   - **ROI:** the week-clustered 95% CI upper bound is ≥ 0, with `unsettled` picks counted as losses (§5.1 (r)).
3. **Only T-MKT is displayable (M6).** A T-REF2 pass is recorded as a research finding. It stays off the UI until API-7 and counsel confirm that a flag derived from the reference sharp book may be shown. ⟦redacted⟧
4. **Scope of the label (M6).** `stage = edge` highlighting applies **only** to prices that meet every §3.2 condition:
   - a licensed book in `books_v1`;
   - ≥ 4 fresh books at the modal line;
   - ev ≥ 0.02;
   - one of the 7 markets;
   - from a snapshot whose `fetched_at` is in **[K−150m, K−120m]**, shown with that snapshot's time.

   **Every other "+EV" or "above fair" rendering stays unhighlighted:** live prices at other times, 2–3-book fair prices, τ < 0.02 and other markets. It shows only as the ADR 0008 fact, with the track-record link beside it. E7 encodes the same scope.
5. **Per market (display rule):** the market's M-x row needs ≥ 300 `same` picks, a CLV_cons point estimate > 0 **and** a 95% lower bound > −0.5 pts (non-inferiority). The family's number is shown beside it. Otherwise the market stays at the family's stage without the "Edge" label.
6. **Sign-offs:** the validator's audit of the look report; DI PASS at the frozen sha; the owner's approval of the wording; the counsel check. ⟦redacted⟧
7. **Wording (M9 a, c):** "Flagged prices beat the closing price · CLV +x pts [lo, hi] · ROI y% [lo, hi] · n picks since <date> · not a profit claim", with the track-record link.

**Demotion (M4).** Automatic and logged, checked every Tuesday after a flip:
- on the last 8 qualifying weeks, if the CLV_cons 95% CI **upper** bound is < 0 → back to "Tracking", with `stage_reason: demoted`;
- every quarter, the same test on the **cumulative record since the flip**.

*False demotion*, if the true CLV equals the L2 MDE (0.45 pts), with 90 picks a week:
- per check: ≈ 1e-5 (τ_w 0.5), ≈ 7e-4 (τ_w 1.0);
- per season of about 22 checks (union bound): **≤ 0.03% (τ_w 0.5), ≤ 1.5% (τ_w 1.0)**.

If the true CLV is 0, each check demotes with probability 2.5%. A demotion is final for that family version. A new pre-declaration is needed to try again.

### 5.7 Terminal states (M5)

| Outcome | `stage` | Public text (pattern) |
|---|---|---|
| Before L1, or between L1 and L2 | `tracking` | "Tracking since <date> · n picks · CLV x [lo, hi] · descriptive, verdict by <L2 date>" |
| Operational halt | `tracking` + `trackingPaused: true` | "Tracking paused since <date>: <reason>" |
| L1 futility | `closed` | "Closed <date>: flagged prices did not beat the closing price · CLV x [lo, hi] · n" |
| L1 or L2 pass + guards (T-MKT) | `edge` (scoped, §5.6) | §5.6 item 7 |
| L1 or L2 pass + guards (T-REF2) | `closed` for display; research finding | "Research only; not shown" (internal) | ⟦redacted⟧
| L2 fail (null or negative) | `closed` | "Closed <date>: no evidence flagged prices beat the close · CLV x [lo, hi] · n" |
| L2 inconclusive (floors unmet, or CI spans 0 and MDE > the effect of interest) | `closed` | "Closed <date>: inconclusive at n picks, G weeks" |
| Demoted after `edge` | `tracking`, then `closed` at the next scheduled look | "Demoted <date> · CLV x [lo, hi]" |

**"Tracking" ends at L2 at the latest** (2027 season end + 36 h). Reopening a closed family needs a new pre-declaration, which is counted. In every state, the ADR 0008 "Above fair" fact keeps the track-record link beside it, so arithmetic is never read as value.

### 5.8 The CLV-primary ruling (M9; validator, 2026-12-03)

VD §D.4 makes CLV a supporting diagnostic only. For these **price-only** families the validator rules a scoped amendment **acceptable** under four conditions, all binding here:
- **(a)** the public claim is limited to §5.6 item 7 ("flagged prices beat the closing price");
- **(b)** the references are the no-vig consensus close and the reference-book close, not "the same book's close"; ⟦redacted⟧
- **(c)** ROI with its CI always appears beside CLV, together with "not a profit claim";
- **(d)** CLV is reported as **margin + drift**, together with the unchanged-close share.

**Why (d), and why the reference sharp book binds.** In a static market, CLV_cons equals the margin, which is ≥ τ/d ≈ 1.05 pts by construction. A consensus-only pass would then restate the flag. The reference-book co-primary is the non-tautological check, and it is never dropped. ⟦redacted⟧

**Binding (DI, R2):** the reference-book co-primary and the margin + drift split can't be dropped, relaxed or made secondary by any deviation within this family version. DI's M8 ruling supports CLV as the primary measure on that condition. ⟦redacted⟧

The owner rules on the amendment as A7. Until he does, nothing in this protocol may flip a stage. ⟦redacted⟧

## 6. Relation to other work
- **H-OC (ABANDON, dev):** T-MKT is close to a forward reopening of it. It needs the owner's ruling (A6). ⟦redacted⟧
- **H-LN1:** reads the same price files for a different, frozen hypothesis. Its look report adds one disclosure line about this tracker.
- **forward-v1, V1 family P, F = 8:** untouched.
- **2027 pooled-4 PRE (E5):** per-market ROI and hit rates are withheld from the public and the model lane until that PRE is frozen. Pooled family ROI is public with its CI. Per-market CLV is public.
- **Model edges (c):** out of scope here; EDGE-PROGRAM §3 governs them.

## 7. Prerequisites, freeze steps and authorizations

### 7.1 Prerequisites (R) and freeze (F)

| # | Item | Owner |
|---|---|---|
| R1 | Python port of the Go line, fair, best-price and EV functions and `books_v1`, with **parity** against the Go golden fixtures and a 2024 dev replay (difference counts only) | `ml-systems-engineer`; DI |
| R2 | Settlement, **specified in §3.4 (R3 Q5–Q7)**: source files and fetcher, the Q5 timing rule, player mapping at the close, the any-snap participation rule, missing never zero, `unsettled` after 14 days, corrections logged. `sports-quant-analyst` confirms in writing, before F1, that no `books_v1` book voids a player prop for a player who took only special-teams snaps; if one does, the rule stays any-snap (fewer voids) and the difference is a reported count, not a rule change. Build route and fallback: FREEZE-CHECKLIST §5 | `ml-systems-engineer` (build); `sports-quant-analyst` (book rules); DI |
| R3 | (season, week) key from the schedule, column-restricted | the data-integrity reviewer | ⟦redacted⟧
| R4 | Capture continuity (R3). **Now:** the current 20K plan (Mode A, 0 tracker credits) with AM1-A8's December re-budget declared before Week 14 (forward cap 3,300; side-job reserve 3,300; `stop_used` 17,500; revert 2027-01-01) and health alerts. **Later:** at the 5M upgrade, the guards re-keyed the same day; inputs unchanged (§2) | `ml-systems-engineer` |
| R5 | Proof path: orphan `edge-proofs`; GitHub receipts; no Actions triggers | `ml-systems-engineer` |
| R6 | The job (build spec), with synthetic and 2024-replay tests. Any replay that shows CLV or ROI values runs only after F2 | `ml-systems-engineer` |
| **R7** | Per-market half-point slope distribution (k₉₀,m) from dev 2023–24 prices only, **alt points only** (R6: p90 of the alt slopes; null if n_alt < 100; line-move slopes reported, not used); table [internal], sha256 `927c829c21568d6d8109fa005ff645dcd37f369ecc55176da3aa15298d4aa5fd`; frozen at F2; a counted dev descriptive record (`S4-EDGE-R7-K90-001`), appended before the 32 | `ml-feature-engineer` → validator | ⟦redacted⟧
| **R8** | τ_w estimate from the reported OC dev per-pick rows (prices and closes only): **done (R6)**, τ̂_w 0.19, upper 95% 0.27, ANOVA 0.08 ([internal]); a counted dev descriptive record (`S4-EDGE-R8-TAUW-001`), appended before the 32; §5.4 reprinted (the floors don't change) | `ml-validation-engineer` | ⟦redacted⟧
| F1 | Validator audit: text done (PASS with changes; R1 applies them); code still to come. DI review of the code | validator, DI |
| F2 | Protocol sha256 (this file, after F1) + clean code sha, **after** the AUTHORIZATION entry naming A1–A8 (done: `ee19f8c`) and AM1-A8's GitHub receipt. Steps, owners and the deadline: [internal] | main session | ⟦redacted⟧
| F3 | Registry records and rule-ledger entries (§7.3) | main session |
| F4 | GitHub proof on `edge-proofs` before the first covered decision file | main session / job |

### 7.2 What the AUTHORIZATION entry must name (with its true date)
- **A1:** freeze and run the tracker with its cron.
- **A2:** the job reads 2026 live prices (us, us2, eu) for covered games from F4 on; no agent reads them by hand.
- **A3:** the job reads named 2026 public player stats columns after final + 36 h, for settlement only. Player stats: player id, game id, the 7 stat columns. Snap counts: player, game, offensive and special-teams snaps. ⟦redacted⟧
- **A4:** public display of the summary and the pick log. Book names and prices depend on API-7. Reference-book prices are never shown. ⟦redacted⟧
- **A5:** the host and its recurring cost.
- **A6:** the H-OC reopening.
- **A7:** the scoped VD §D.4 amendment, with conditions (a)–(d).
- **A8:** the registry route (§7.3).
- The entry also records that the 20-week floor tightens EP §3's "≥ 8 weeks".

### 7.3 Registry (M8, escalated) and drafts for the main session (not appended)

[Summary replacing §7.3, which holds internal registry mechanics and record drafts.] Before the first covered decision snapshot, each of the 32 configurations of §5.2 was registered as a counted forward-evaluation record, and the four look rules (L1 and L2 for each family, with the α of §5.5) were recorded in an internal rule ledger. A result computed at a look is written as a new counted record, never as an edit. The program counter was 461 at start. The F4 commit fingerprints the registry after these records were added. ⟦redacted⟧

⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧

⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧

⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧
⟦redacted⟧

⟦redacted⟧

## 8. Risks
- **Tautological CLV:** a static market reproduces the margin. Mitigated by (c-dec), the binding reference-book co-primary and the drift reading. ⟦redacted⟧
- **Non-random missing closes:** mitigated by the 85% floor, the bounded analysis and `market_pulled`.
- **The reference-book reference can be sparse.** If the reference sharp book posts fewer props, the 600-pick L2 reference-book floor may bind last. ⟦redacted⟧
- **Self-inclusion and Kambi-shared feeds** affect the fair price. Self-inclusion is handled by S4. Feed sharing is reported, not corrected.
- **A single capture host and the cutover:** outages remove games permanently.
- **December credits (R3):** the 20K plan holds only with AM1-A8's re-budget. If that line misses Week 14, or credits run short anyway, reference-book files go missing, CLV_ref2 coverage falls and the completeness stop can halt the family in W15–W16. Pass attempts lose their us2 books in December, so that market yields fewer picks. ⟦redacted⟧
- **The settlement proxy:** Public player stats can differ slightly from the official stats books settle on, and a player with snaps but no stat row stays pending, then counts as a loss in ROI (§3.4). Both are reported counts; ROI is a guard, never the test. ⟦redacted⟧
- **Public display pressure:** handled by §5.5's family-restart rule and the labels on the public CIs.
- **A negative is the likeliest outcome.** The product handles it through §5.7.

## 9. Deviation log
Any change to §1–§7 goes here, dated, with its reason, **before** the analysis it affects. After the first covered decision snapshot, a change starts a new family version.

- 2026-12-03, R1: F1 text audit items M1–M9 and should-changes 1–16 applied (changelog above). Nothing had been run or scored. |U| changed from 25 to 32 before any record was appended.
- 2026-12-03, R2: DI's M8 conditions 1–4 applied (changelog R2). Nothing run, scored or appended.
- 2026-12-04, R3: ODDS-ARCHITECTURE §2 item 3 fixes plus the S3 coverage clarification applied (changelog R3), after the owner's "Start Dec 17 with the budget change = yes". Before F2, so a revision, not a deviation. No rule, threshold, α, floor or |U| changed. Nothing run, scored or appended. Status: ready to freeze. ⟦redacted⟧
- 2026-12-04, R3 part 2: `ml-research-lead`'s rulings on the E1 build's open protocol questions Q1–Q9 (changelog R3 part 2), before F2, so a revision, not a deviation. Substantive changes, all stricter: `market_pulled` no longer voids; `unresolved` and `market_pulled` enter (cov) and (b); ROI counts `unsettled` picks as losses. R2 settlement specified. No threshold, α, floor, τ, configuration or |U| changed. No price, stat, snap or outcome file was opened; nothing run, scored or appended.
- 2026-12-04, R4: the validator's CHANGES NEEDED on R3 part 2 (M1, M2, the pass-rule MDE, S1–S4; changelog R4), before F2, so a revision, not a deviation. No threshold, α, floor, τ, configuration or |U| changed. Nothing run, scored or appended.
- 2026-12-04, R5: F1 validation §9 item 2 (M4 clock base aligned with the code; S2 look-code line; DI's game-status ruling at code `8e187385`; changelog R5), before F2, so a revision, not a deviation. No threshold, α, floor, τ, configuration or |U| changed. Nothing run, scored or appended.
- 2026-12-04, R6: the F2 mark committed at `98462ee` was premature (R7 and R8 not yet produced) and is void. Nothing was appended to the registry or ledger, nothing was pushed to `edge-proofs`, no CLV/ROI value was computed, and no decision was taken on it. R6 adds R7 (k₉₀,m, alt-only, per the validator ruling in `R8-TAU-W.md`; table `k90-v2.json` sha256 `927c829c21568d6d8109fa005ff645dcd37f369ecc55176da3aa15298d4aa5fd`) and R8 (τ̂_w 0.19, upper 95% 0.27, ANOVA 0.08), and reprints §5.4. No floor, α, threshold, configuration or |U| changed. The k₉₀ source was narrowed to alt points after the values were seen. That choice is one-signed (more pessimistic) and disclosed. Recorded limitation (R7 alt-point source): one book supplies 99.9% of the `player_pass_attempts` alt slopes (n_alt 1,402) and 99.8% of the `player_rush_attempts` alt slopes (n_alt 1,770), so k₉₀ for those two markets is in effect one operator's pricing curve. The values are kept; no floor or fallback changes. n_alt for the other markets: pass yds 12,227, pass TDs 7,404, rush yds 26,690, rec yds 57,559, receptions 36,280. F2 is redone on the R6 text sha and the unchanged code sha. ⟦redacted⟧
