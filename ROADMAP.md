# Roadmap

OLRS is in development and not sponsored. This is the plan, not a promise, and it has no dates. Scores can change as testing comes in.

## Now: a web page to look up locks and find your level

**Status:** built, in `index.html`. Where it will be hosted is not decided yet. Until then, you can run it on your own computer.

Two views in one page:

1. **What's my level?** Search for each lock you've picked. The page adds up your best 15, shows your title, how far you are from the next one, and what's missing.
2. **Look up a lock.** Its points, what was scored, and the sources. A lock without points says "Not scored yet" and why. It never shows as zero.

The level is an estimate. It goes by what people enter, and nobody has checked the opens.

### Run it locally

You need Git and Python 3. Nothing else to install.

```
git clone https://github.com/connor-sec/Objective-Locksport-Rating-System
cd Objective-Locksport-Rating-System
python3 -m http.server
```

Then open <http://localhost:8000>. On Windows, use `python` if `python3` is not found. Opening `index.html` by double-clicking does not work, because the browser blocks the page from reading the score files.

### Why a web page and not a Google Sheet

| | Web page | Google Sheet |
|---|---|---|
| Staying current | Reads the score files directly | Has to import them |
| Trying your own locks | Open the link and type | Everyone needs their own copy, or they overwrite each other |
| On a phone | Built for it | Clumsy |

To sort or filter the data in a spreadsheet, download `data/olrs_scores.csv` and `data/olrs_scores_other_belts.csv`.

## Next: score more locks

84 of 876 locks have points. For 442 of the rest, the only thing on record as missing is a published part count. A manufacturer document, a patent, or a teardown that states it is enough to help.

- Add part counts, starting with the locks people pick most.
- Replace details that come only from Lock Pickers United with independent sources ([#7](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues/7), [#4](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues/4)).

## Next: test the scores against real picking

This matters most. The scores have not been shown to match real picking difficulty.

- **Bench study** ([#5](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues/5)): 15 to 20 pickers, 10 locks, timed attempts, with failures recorded. The plan is `research/empirical/data_collection_design.md`.
- **BT-3:** when a lock has two rows, does one stay set while you pick the other? The answer decides whether rows are multiplied.
- **Sprung sliders and traps** ([#3](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues/3)): do they take away feedback, or only change it?

Needed: locks to borrow, and pickers at every skill level.

## Later: decisions that wait for data

- **Title levels.** The point levels are provisional. Grandmaster is 760 and International Master is 720, which is a small gap. Refit them once more locks are scored and the bench study is in.
- **Lever ties** ([#2](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues/2)): many 5-lever locks score exactly 26. Decide whether to add another sourced input.
- **Checked opens.** The page takes people at their word. A real title would need someone to verify the opens.

## How to help

[Open an issue](https://github.com/connor-sec/Objective-Locksport-Rating-System/issues) with a source, a correction, or an offer to test. `CONTRIBUTING.md` explains how.
