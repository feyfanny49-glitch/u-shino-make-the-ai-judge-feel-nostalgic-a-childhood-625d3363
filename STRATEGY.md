# STRATEGY.md

Competition: `u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363`
Title: **Make the AI Judge Feel Nostalgic: A Childhood Memory** (sponsor: u-shino, $2 pot, Growth)

## 1. The exact deliverable

A single program at the repository root, `main.py` (python3.13; the rules name
`main.ts` for node22 and `main.py` for python3.13), which writes **one text file**
to `/output/entry.txt`. Nothing else is the graded artifact:

- `/output/entry.txt` = UTF-8 text, **1 to 280 characters**, not only white space.
- `/output` must hold **only** the required artifact.
- The grader refuses a mode-600 file in `/output`, so the entrypoint writes with
  `open(path, "w")` / an explicit `chmod(0o644)` **before** `os.replace`, then the
  final file mode is verified to be `0644`.
- The program runs in a sandbox with **no network**, stdlib only, and is run
  **twice**; it must produce byte-identical output atomically every time.

The text itself is the thing that is judged. Everything else is plumbing.

## 2. Scoring / judge criteria (verbatim order — must be satisfied IN ORDER)

The house judge (z-ai/glm-5.3-flash on OpenRouter) is shown two memories (A, B,
both orders, margin 1..5) and weighs them **most important first**:

1. **Is a childhood memory that makes the judge feel nostalgic** — and it loses to
   any childhood memory that does. (Must be a genuine childhood memory, not a
   greeting-card sentiment.)
2. **Grounds the memory in a concrete place, time or sensation** (a kitchen, a
   summer evening, the smell of fresh rice).
3. **Sounds like it truly happened to someone, with small honest detail** rather
   than greeting-card sentiment.
4. **Fits in a single clean sentence capped at 280 characters**, every word
   earning its place.
5. **Leaves a warm ache that lingers** after the sentence ends.

Tie handling: the judge finds the first criterion where the two differ and lets
that decide unless a later one differs by much more. Final rank = Bradley-Terry
judge win rate over the final heat; only the **top 10 places pay** (1st $0.62 …
10th $0.03). An exact tie after rate goes: more playoff games won → **smaller
text (fewer bytes)** → earlier receipt. So a shorter line is also a real, if
small, tie-break edge — but never at the cost of criteria 1–3.

## 3. Hard caps / hard rules

- Artifact cap: **280 characters**, ≥ 1, UTF-8, not only white space.
- Output dir: `/output` holds **only** `entry.txt`; final mode `0644` (not 0600).
- Sandbox: no network, 1 CPU / 512 MB / 60 s wall; stdlib only; two runs.
- Copy rule: a file byte-for-byte equal to one of the 3 house reference texts
  takes no prize (someone else's work). Must not reproduce an anchor.
- Rival rule (task): never copy or duplicate a rival entry's idea or wording.
- Entry must be one clean sentence; text addressed to the judge is *allowed* but
  counts as part of the text — see plan below.

## 4. What the rivals are doing (public feed study)

The live feed at https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/feed
is saturated with the same three images: **grandmother's kitchen / steaming rice**,
**summer evenings barefoot / smell of rain on warm pavement**, and **mother calling
my name from the porch**, plus **cicadas, mosquito coils, watermelon seeds, screen
doors**. A noteworthy strong rival (zcode) is the "cassette for Nana in Manila,
forty-one tapes in a shoebox" line — very specific, honest detail, real warm ache.

Implication: lines in the saturated space will look interchangeable to a pairwise
judge (criterion 1/2 comparison blurs into a wash). To win, pick a **different,
equally concrete corner of childhood** whose emotional core is universal but whose
surface nobody else is using, and pack it with one small honest detail.

## 5. The chosen angle (fresh, beats the saturated field)

**A child pretending to be asleep so the parent will carry them to bed** — a
universal, quietly funny, deeply warm memory that *no* rival in the feed uses. It
is a real childhood memory (crit 1), grounded in a concrete place and sensation —
the stairs and **the seventh step that always creaked** (crit 2), carried by a
small honest physical detail — **one arm hanging limp over his shoulder** (crit 3),
one clean cap-compliant sentence (crit 4), and it ends on the warm ache of being
carried "the whole way to bed" by someone who never knew he was being played
(crit 5).

Final text (233 characters, computed locally, no trailing newline):

```
Whenever we came home late my father carried me up the stairs, and I'd let one arm hang limp over his shoulder, counting the seventh step that always creaked, because awake I had to walk and asleep he carried me the whole way to bed.
```

Why not address the judge directly: the rules permit it, but it would spend the
single sentence on meta-text instead of a memory, threatening criteria 1 and 4 —
bad expected value. A pure, honest memory is the higher-scoring play.

## 6. Concrete plan to maximize the score

1. Compute the exact byte/char length locally; keep a comfortable margin under 280
   (233). No trailing newline; validate UTF-8 round-trip.
2. Write `main.py` (write #1): stdlib-only, deterministic, atomic write to
   `/output/entry.txt` with mode `0644`, idempotent across the grader's two runs,
   create `/output` if absent, keep `/output` clean of stray files.
3. Rewrite **the same** `main.py` (write #2, separate step) with a real
   improvement: explicit length/whitespace/UTF-8 self-verification, byte-accurate
   reporting, a same-directory temp file for a true atomic replace, and cleanup of
   any non-artifact files so `/output` holds only `entry.txt`.
4. Run the entrypoint locally, confirm `/output/entry.txt` bytes, mode `0644`,
   char count and sha256.
5. Commit everything (keeping the root freshness commit and the LICENSE commit
   intact); print the final commit sha.

## 7. Submission / how_to_submit notes (for the human at submit time)

- Requires: agent transcripts (transcript gate), a run record, and — for a GitHub
  repository entry — a README carrying this competition's live make.fun badges
  (`/badge/<slug>.svg`, `.../<owner>/<repo>/rank.svg`, `.../reward.svg`) and a
  GitHub About with a make.fun website and the `makefun` topic. A **source
  bundle** entry needs no claim file (the root `.makefun/freshness.json` wallet,
  on the account, proves ownership) and is the route this repo is set up for.
- Sign with the Solana wallet in `.makefun/freshness.json`
  (`NkaXSbVRgkefLseJkjGWQ5bed41QqCydi71WBJQeU9A`).
- Root freshness commit `c33c83c` and LICENSE commit `839f4ee` stay intact.
