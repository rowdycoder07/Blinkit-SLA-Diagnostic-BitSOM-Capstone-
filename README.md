# Blinkit-SLA-Diagnostic-BitSOM-Capstone-Project

Where the 10-minute promise breaks, why, and the three fixes to make first.
All data is synthetic, produced by `generate_data.py` AND no real Blinkit data is used.
 
## Run order
 
Run every script from the repository root (not from inside `code/`):
 
```
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```
 
`generate_data.py` writes `data/orders_raw.csv` (the `data/` folder is not committed).
Each script regenerates its files in `outputs/`. Parts B and C import the cleaning
function `build_clean_table()` from `code/part_a.py`, so they always start from the same clean table.
 
Requirements: Python 3.9+, pandas, numpy, scipy (see `requirements.txt`).
 
## Fingerprint
 
```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```
 
These lines are also written by `code/part_a.py` to `outputs/fingerprint.txt`.
 
## Why each pinned cleaning rule is reasonable
 
1. **Duplicates are dropped (keeping the first)** because an exact copy of a row is the same order recorded twice, and counting it twice would overweight it in every rate and mean.
2. **Defects are counted after de-duplication and before any change** so each count describes the real data problem once, not a problem inflated by copies or hidden by later fixes.
3. **Cluster and category text is standardised** because "andheri", "Andheri W" and "Andheri" are the same place, and leaving them apart would split one cluster's orders across several groups.
4. **Impossible values are replaced with the median of the valid values** because a delivery over 90 minutes or a distance over 10 km is a typing error (an extra zero or a wrong unit), the rest of the order is still usable, and the median is not pulled by the errors themselves.
5. **Blank delivery times are dropped rather than filled** because delivery time is the outcome we are measuring, and any filled value would invent whether that order was on time.
6. **Derived columns (date, hour, band, on-time flags) follow fixed definitions** so that "on time" (`delivery_min <= 10`) and each time band mean exactly the same thing in every Part.
 
**Computed before use:** the two replacement medians (`median_valid_delivery` = 9.0000 and
`median_valid_distance` = 1.8000 in `outputs/part_a_results.txt`) were computed on the
de-duplicated table from valid values only, before any impossible value was replaced.
 
## Repository layout
 
- `code/` — `part_a.py`, `part_b.py`, `part_c.py`
- `outputs/` — fingerprint, results files and CSV tables produced by the code
- `docs/` — KPI tree, data dictionary, Part B and C findings, chart spec, executive memo
- `agent/` — agent spec, grounding pack, baseline run, guided run, verification log
 
## AI-help note
 
An AI assistant (Claude) helped draft and check the code in `code/part_a.py`, `code/part_b.py` and
`code/part_c.py` from the pinned rules in the brief. All scripts were ran by myself, fingerprint and outputs 
were checked. `generate_data.py` and `helpers.py` are the provided files, committed unchanged.
 
