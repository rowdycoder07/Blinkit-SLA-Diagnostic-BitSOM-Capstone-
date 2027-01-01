# Chart specification
 
Three charts that carry the decision. They are specified, not drawn. Every value is copied from `outputs/`.
 
## Chart 1 — Where the promise breaks: on-time rate by cell
 
- **Question:** which cluster-and-time-band cells miss the 10-minute promise most?
- **Type and rule:** horizontal bar chart. The rule is **comparison** of one measure across many categories. Horizontal bars leave room for long labels like "Koramangala | Evening".
- **Axes:**
  - y: cell (cluster | band), sorted worst first
  - x: on-time rate in percent (0–100)
- **Baseline:** zero. Bar length must be in proportion to the rate. A cut axis, say from 50%, would make Andheri | Evening look many times worse than it is (a lie factor above 1).
- **Colour:**
  - The three bottleneck cells are in one strong hue (orange) and all other cells in neutral grey. Hue marks the category "bottleneck or not".
  - A dashed reference line sits at the city-wide 77.9025% (`on_time_pct`).
  - Orange against grey stays readable for colour-blind readers. No rainbow.
- **Table of values** (`outputs/part_b_cell_table.csv`):
 
| cell | orders | on_time_pct |
|---|---|---|
| Andheri \| Evening | 472 | 8.2627 |
| Koramangala \| Evening | 484 | 30.5785 |
| Whitefield \| Lunch | 367 | 51.4986 |
| Powai \| Evening | 466 | 70.1717 |
| HSR Layout \| Evening | 458 | 72.0524 |
| Thane \| Evening | 452 | 73.0088 |
| Whitefield \| Evening | 425 | 75.5294 |
| HSR Layout \| Morning | 306 | 89.5425 |
| Thane \| Morning | 338 | 89.9408 |
| Thane \| Lunch | 379 | 90.2375 |
| Powai \| Afternoon | 278 | 90.2878 |
| Powai \| Lunch | 378 | 90.4762 |
| Koramangala \| Lunch | 397 | 90.9320 |
| Whitefield \| Afternoon | 314 | 91.0828 |
| HSR Layout \| Lunch | 374 | 91.4439 |
| Whitefield \| Morning | 341 | 91.4956 |
| Thane \| Afternoon | 280 | 91.7857 |
| Andheri \| Afternoon | 317 | 91.7981 |
| HSR Layout \| Afternoon | 318 | 91.8239 |
| Andheri \| Morning | 297 | 91.9192 |
| Andheri \| Lunch | 377 | 92.0424 |
| Powai \| Morning | 315 | 92.0635 |
| Koramangala \| Morning | 317 | 92.4290 |
| Koramangala \| Afternoon | 284 | 92.6056 |
 
## Chart 2 — Which fix saves the most: minutes saved by fix
 
- **Question:** how many delivery minutes would each candidate fix save over four weeks?
- **Type and rule:** vertical bar chart with three bars. The rule is **comparison** of one quantity across a few categories.
- **Axes:**
  - x: fix
  - y: estimated minutes saved over four weeks (minutes)
- **Baseline:** zero. Minutes saved is a total, so bar height must be in proportion to it. A cut axis would exaggerate the gap between the radius fix and the capacity fix.
- **Colour:** one neutral hue for all three bars, plus a text label with each value. The fixes are categories with no order of importance to encode, so no extra colour is needed. Colour-blind safe.
- **Table of values** (`outputs/part_c_results.txt`):
 
| fix | minutes_saved |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |
 
## Chart 3 — What the model misses: mean residual by cluster
 
- **Question:** in which cluster are orders slower than the model explains?
- **Type and rule:** diverging horizontal bar chart around zero. The rule is **comparison** of a signed value across categories.
- **Axes:**
  - y: cluster, sorted by residual, largest first
  - x: mean residual in minutes (actual minus predicted)
- **Baseline:** zero, which is the meaningful middle (the model is exactly right). Bars to the right are slower than predicted, bars to the left faster. A dashed line at +0.5 minutes marks the flag threshold.
- **Colour:**
  - A diverging colour-blind-friendly pair: orange for positive residuals, blue for negative.
  - Saturation rises with size, so Andheri (the one cluster over +0.5) is the most saturated orange.
- **Table of values** (`outputs/part_c_residual_by_cluster.csv`):
 
| cluster | residual |
|---|---|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |
 
## Dashboard
 
The three charts sit in a **tiled** layout on one screen:
- **Chart 1** (the cell chart) fills the left half as the main view.
- **Charts 2 and 3** are stacked on the right.
 
Chart 3 acts as a **filter for Chart 1**. Clicking a cluster, for example Andheri, narrows the cell chart to that cluster's four time bands, so the reader sees that its slowness is concentrated in the evening. The reader also gets one **time-band filter** (Morning, Lunch, Afternoon, Evening) that applies to Chart 1. Chart 2 stays fixed as the decision summary.
 
