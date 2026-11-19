# Contributing to OLRS

The numbered rules are in `RULES.md`. How to audit a row and how versions work are in `AUDIT.md`.

Feedback goes in **GitHub issues**. Pick a template:
- **Score correction**: one lock, one input, a new value, and a source.
- **Formula proposal**: a change to the rules, with its effect on the reference checks.
- **New source**: a document, patent or teardown that could fill or change inputs.

## Rules for a score correction
1. Name the LPU id (from `data/olrs_scores*.csv` or the lpubelts.com URL), the input (n, rows, shape, mastered, blocker, positions) and the value.
2. **Cite a source.** It can be a manufacturer document, a patent number, or a teardown URL with a timestamp or page number. LPU page text counts for what it states.
3. A count that is a range, or a guess, does not change a score. The lock stays UNSCORED with the range noted.
4. If the change contradicts a reference check, say so. Sourced inputs win, and the check is re-based.

## Rules for a formula proposal
1. State the rule exactly: what changes and when it applies.
2. Show the effect on **all 8 reference checks** (`python3 src/olrs.py --check`) and on at least the locks it targets.
3. Say which inputs it needs and whether they can be sourced for many locks. A rule nobody can source turns locks UNSCORED.
4. Proposals are recorded in `OPEN_QUESTIONS.md` until decided. Accepted changes get a `CHANGELOG.md` entry with every score that moved.

## Pull requests
Welcome, but please open an issue first. A PR that changes scores must:
- change `src/olrs.py`, not edit CSVs by hand
- regenerate `data/olrs_scores*.csv` with `python3 src/olrs.py`
- keep the reference checks passing, or explain the re-base
- add a CHANGELOG entry
