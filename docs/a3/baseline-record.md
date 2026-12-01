# A3 Baseline Record

## Baseline
- Repository: https://github.com/HB-get/BCDE321
- Frozen A2 version: branch `test`, commit `b6bad3a` (21 Aug 2026)
- A3 tag: `a3-baseline` (points to `b6bad3a`)
- A3 work branch: `a3/kenji`

## Matches A2 submission
- The code at `b6bad3a` is the same as our team's A2 submission ZIP.
  A file-by-file comparison (done with AI assistance, see AI log) found the
  only difference is Windows (CRLF) line endings.

## Environment
- Python 3.14
- Baseline test run: 418 passed (docs/a3/evidence/baseline-tests.txt)

## Ownership
- My A2 commits: `5614171`, `0a6b87c` (branch `user/kenji`). These were
  superseded during team integration and are not in `b6bad3a`.
- `src/zimp/integration/game_controller.py` at baseline: inherited team code
  (authored by Mooksie, last rewritten in `c151ac6`).
- The per-action method structure in `GameController` originates from my A2
  commit `0a6b87c` (5 methods) and was extended to ~30 methods in `c151ac6`.
- Using the inherited `GameController` as my A3 target was discussed with the
  course tutor.

## A3 work
- All commits after the `a3-baseline` tag on branch `a3/kenji` are my
  individual work for Assessment 3. Where AI tools assisted, this is recorded
  in the AI engineering decision log; I have reviewed, tested, and take
  responsibility for all submitted code and evidence.