# src/olrs.py

This one file holds the whole scorer. It needs Python 3.8+ and the standard library only.

```
python3 src/olrs.py --check                  # 8 reference checks (+ the 2 superseded v1 checks); exit code 0 = all OK
python3 src/olrs.py --verify                 # rebuild LDS/bits/status/blocker from data/inputs.csv and diff; does not rewrite the CSVs
python3 src/olrs.py                          # rescore -> data/olrs_scores.csv, data/olrs_scores_other_belts.csv, print summary
python3 src/olrs.py --data X.json --out DIR  # other LPU snapshot / output folder
```

Run against `data/lpu_snapshot.json`, it reproduces both v3 CSVs byte for byte.

Where to change things:
- `POS` and `F`: the position and shape tables
- `shape_rank` / `UNRANKED`: the LPU tag reader
- `OV` plus the v2/v3 blocks: per-lock sourced overrides, each with its citation
