# Data dictionary — `data/orders_raw.csv`
 
Defect counts come from `outputs/part_a_results.txt` (counted after dropping duplicates, before any replacement), except the duplicate count, which is taken on the raw file.
 
| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Order number | Positive integer; should be unique | Order Platform Engineering | Planted defect: 60 exact duplicate rows (`duplicate_rows` = 60), so the same order_id appears twice; removed by keeping the first copy (9060 → 9000 rows). |
| orders_raw | store_id | Dark store that served the order | Integer 1–12 | Dark-Store Operations | Each cluster has only two stores, so a problem at one store can look like a cluster-wide pattern. |
| orders_raw | cluster | Dark-store cluster | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | Dark-Store Operations | Planted defect: 17 distinct spellings before cleaning (`distinct_cluster_spellings_before` = 17), e.g. case, "Andheri W", "Kormangala", a trailing space; mapped to 6 (`distinct_cluster_after` = 6). |
| orders_raw | city | City of the store | Mumbai or Bengaluru | Regional Operations | A city-wide average mixes good and bad clusters, so it can hide where the promise breaks (the director's current view). |
| orders_raw | category | Product category of the order | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care, Household | Category Management | Planted defect: 10 distinct spellings before cleaning (`distinct_category_spellings_before` = 10), e.g. lower case and "and" for "&"; mapped to 5 (`distinct_category_after` = 5). |
| orders_raw | order_ts | Order timestamp | Text, YYYY-MM-DD HH:MM:SS, 5 Oct – 1 Nov 2026 | Order Platform Engineering | Stored as text with no time zone, and it marks when the order was placed, not when it was picked or dispatched; only four weeks are covered. |
| orders_raw | items | Number of items in the order | Integer ≥ 1 | Category Management | A count, not size or weight, so one bulky item and one small item look the same to the model. |
| orders_raw | distance_km | Store-to-customer distance | km, valid range 0–10 | Last-Mile Logistics | Planted defect: 42 values above 10 km (`impossible_distance` = 42), a wrong unit typed; replaced with the valid median 1.8000 km (`median_valid_distance`). |
| orders_raw | riders_per_open_order | Riders online per open order when placed | Ratio, > 0 | Rider Fleet Planning | A snapshot that follows demand rather than a lever set in advance, and it moves almost in step with the evening peak (`corr_riders_evening_peak` = -0.9607 in `outputs/part_c_results.txt`). |
| orders_raw | delivery_min | Minutes from order to delivery | Whole minutes, valid range 0–90; on time when ≤ 10 | Last-Mile Logistics | Planted defects: 266 blanks (`blank_delivery_min` = 266), dropped; 23 values above 90 min (`impossible_delivery` = 23), an extra zero typed, replaced with the valid median 9.0000 min (`median_valid_delivery`). |
 
