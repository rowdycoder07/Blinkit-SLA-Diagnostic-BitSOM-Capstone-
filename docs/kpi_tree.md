# KPI tree — on-time delivery rate
 
All values come from `outputs/part_a_results.txt`. Ratios show their arithmetic.
 
## North Star
 
- **On-time delivery rate** (`on_time_pct`: share of clean orders with `delivery_min <= 10`, × 100) = **77.9025%**
  - Owner: Regional Operations Director
 
## Influencing metrics (what operations can move)
 
| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak share | `evening_peak_orders / rows_clean` = 2757 / 8734 | 31.57% | Evening orders wait longer for a rider, so a larger evening share pulls the on-time rate down unless evening capacity grows with it. | Rider Fleet Planning lead |
| Fruits & vegetables share | `fruits_veg_orders / rows_clean` = 1891 / 8734 | 21.65% | Fresh produce takes longer to pick and check, so a larger share of these orders lowers the on-time rate unless picking gets faster. | Dark-Store Operations manager |
| Mean delivery time | `mean_delivery_min` | 8.7362 min | The closer the average sits to the 10-minute line, the more orders tip over it; every minute cut moves orders back under the line. | City Operations head |
| Daily order volume | `rows_clean / distinct_order_dates` = 8734 / 28 | 311.93 orders per day | More orders per day put more load on the same stores and riders, which slows deliveries if capacity does not keep pace. | Demand Planning lead |
 
## Guardrails (must not be harmed while the North Star is pushed)
 
| Guardrail | Formula / column | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Strict on-time rate | `on_time_pct_strict` (`delivery_min < 10`) | 65.0905% | Teams could aim riders at exactly 10 minutes, raising the `<= 10` rate while the stricter reading stalls or falls. | Regional Operations Director |
| Median delivery time | `median_delivery_min` | 9.0000 min | Rushing a few late orders under the line could slow the typical order, so the median must not creep up. | City Operations head |
| Blank share | `blank_delivery_min / rows_after_dedupe` = 266 / 9000 | 2.96% | Slow orders left unrecorded would vanish from the rate and flatter it, so a rising blank share is a warning sign. | Data Engineering lead |
 
## What kind of tree this is
 
This tree is **descriptive**: it reports what happened over the four weeks. Part C adds a predictive layer (a regression that estimates how many minutes each driver adds), and that is what lets the fix ranking become prescriptive.
 
