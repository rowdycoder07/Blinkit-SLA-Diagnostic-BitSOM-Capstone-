# Part B findings — where the promise breaks, and is it real?
 
Numbers come from `outputs/part_b_results.txt`, the four `outputs/part_b_*_table.csv` files and `outputs/part_a_results.txt`.
 
## (a) The three bottleneck patterns
 
A cell is one cluster in one time band. All 24 cells have at least 150 orders (`cells_with_150_or_more` = 24). The three worst are:
 
1. **Andheri | Evening**: 8.2627% on time
2. **Koramangala | Evening**: 30.5785% on time
3. **Whitefield | Lunch**: 51.4986% on time
 
Together they hold 1323 orders (`bottleneck_orders`). The fourth-lowest cell, **Powai | Evening**, is at 70.1717%. That is 70.1717 − 51.4986 = 18.6731 percentage points above the third bottleneck, so the three stand clearly apart from the rest.
 
## (b) Lowest band, category and cluster
 
- **Lowest band:** Evening, 54.2256% on time
- **Lowest category:** Fruits & Vegetables, 62.8239%
- **Lowest cluster:** Andheri, 64.9351%
 
A cluster average on its own would have hidden the pattern. Andheri's 64.9351% looks mediocre rather than broken. Yet its daytime cells are all above 91% (for example Andheri | Lunch at 92.0424%), while Andheri | Evening is at 8.2627%. Whitefield is the clearest case. Its cluster rate of 76.5722% is close to the city-wide 77.9025%, but Whitefield | Lunch is at 51.4986%. Only slicing by place and time together shows this.
 
## (c) The boundary note
 
The on-time rate is 77.9025% when "within 10 minutes" means `<= 10` (`on_time_pct`). It is 65.0905% when it means `< 10` (`on_time_pct_strict`). The gap is 77.9025 − 65.0905 = 12.8120 percentage points, because many orders take exactly 10 minutes. The rule has to be written down as `<= 10` or `< 10`, or two teams could report the "same" KPI about 13 points apart.
 
## (d) Test 1: bottleneck cells versus the rest
 
- **H0:** mean delivery time of orders outside the three bottleneck cells ≥ mean delivery time of orders inside them.
- **H1:** orders outside the bottleneck cells are faster on average (mean_a < mean_b).
- **Alpha:** 0.05, one-tailed Welch test.
- **Result:** mean_a = 8.1374 min (the rest), mean_b = 12.0907 min (bottlenecks), t = −52.8482, df = 1676.2445, p_one_tail = 0.0000 as printed to four decimals.
- **Decision:** p < 0.05, so we reject H0 (`test1_reject_h0` = yes).
- **A Type I error here** would mean concluding the bottleneck cells really are slower when they are not. Operations would then spend rider and store budget fixing a problem that does not exist.
- **Why the p-value overstates the evidence:** the three cells were chosen *because* they looked worst. Testing them against the rest afterwards is not a fair, pre-planned comparison, so the real strength of evidence is lower than the p-value suggests.
 
## (e) Test 2: Thane versus Powai (control)
 
- **H0:** mean delivery time in Thane ≥ mean delivery time in Powai.
- **H1:** Thane orders are faster on average.
- **Alpha:** 0.05, one-tailed Welch test.
- **Result:** mean_a = 8.2602 min (Thane), mean_b = 8.3104 min (Powai), t = −0.6139, df = 2882.7790, p_one_tail = 0.2697.
- **Decision:** p ≥ 0.05, so we do not reject H0 (`test2_reject_h0` = no).
 
Failing to reject H0 is not proof that Thane and Powai are equal. It only means this four-week sample does not show a difference large enough to be sure of. A small real difference could still exist. **A Type II error here** would mean missing a real speed gap between the two clusters, and so overlooking a Powai problem (or a Thane practice worth copying).
 
## (f) Correlation, not causation
 
The cell table shows *where* the promise breaks, not *why*. Evening orders in Andheri are slow, but the data does not say what makes them slow. One possible lurking variable is evening road traffic around the Andheri stores, which could slow riders regardless of how many riders are on shift.
 
