# Part C findings — recommendation for the regional operations director
 
Numbers come from `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, `outputs/part_c_residual_by_cluster.csv`, and the Part A and Part B results files.
 
## (a) The three fixes, in recommended priority
 
Minutes saved are estimates over the four weeks, from the final model's coefficients.
 
| Model rank | Fix | Estimated minutes saved | Per affected order |
|---|---|---|---|
| 1 | `shorter_radius_0_5km` | 9028.5037 | 9028.5037 / 8734 = 1.0337 min, spread over every order |
| 2 | `evening_peak_capacity` | 7017.7456 | 7017.7456 / 2757 = 2.5454 min per evening order |
| 3 | `fruits_veg_picking` | 2960.5123 | 2960.5123 / 1891 = 1.5656 min per fruit and vegetable order |
 
**Recommended priority:**
 
1. **Evening-peak rider capacity, in Andheri and Koramangala first.** This is the fix that targets the breakage Part B found. Two of the three bottleneck cells are evening cells (Andheri | Evening at 8.2627%, Koramangala | Evening at 30.5785%), and Evening is the lowest band (54.2256%). It saves 2.5454 minutes on each evening order, and many of those orders sit just above the 10-minute line.
2. **Shorter delivery radius (0.5 km).** It has the largest total, but the saving is thin: about one minute per order, spread mostly over orders that are already on time (the Morning and Afternoon bands are above 91%). It also shrinks the area each store serves, which cuts reach. So it ranks second here despite topping the minutes-saved ranking.
3. **Fruit and vegetable picking.** Fruits & Vegetables is the lowest category (62.8239%), and the fix saves 1.5656 minutes per such order. It is a smaller, contained process change inside the stores.
 
**This differs from the pure ranking.** The model puts the shorter radius first on total minutes. I put evening capacity first because it is aimed at the cells where the promise actually breaks. None of the three fixes is aimed at Whitefield | Lunch (51.4986%), so that cell needs its own investigation.
 
## (b) Reading the full model versus the final model
 
- In the **full model**, the coefficient on riders per open order is **+0.2662**. Taken literally, more riders per order would make deliveries *slower*, which makes no business sense.
- The reason is overlap: riders per open order and evening peak move almost in lockstep (`corr_riders_evening_peak` = −0.9607, well past the 0.70 warning line). The model cannot separate the two, so it splits their shared effect in a misleading way.
- Dropping riders is reasonable for two reasons:
  - It follows demand rather than being a lever operations set in advance.
  - It adds almost nothing: R² is 0.6792 for the full model and 0.6790 for the final one.
- The evening-peak coefficient moves from 2.7852 (full) to 2.5454 (final), once it no longer shares credit with riders.
- In the final model every predictor has p = 0.0000 as printed (items 0.3472, distance_km 2.0674, evening_peak 2.5454 and fruits_veg 1.5656 minutes). It explains about 68% of the variation in delivery time (R² = 0.6790, n = 8734).
 
## (c) What the model misses
 
**Andheri** is the only cluster flagged (`clusters_flagged_residual_gt_0_5` = Andheri). Its orders take on average **0.9345 minutes longer** than the model predicts. Koramangala is next at 0.3145, below the +0.5 flag.
 
So something specific to Andheri slows its orders beyond items, distance, evening peak and produce. It could be local traffic, store layout or rider shortages on particular days. The model does not include it, and the cause is unknown. The model's minutes-saved estimates are therefore likely to *understate* Andheri's problem.
 
## (d) Testing the first fix as an A/B experiment
 
- **What is randomised:** evening store-days in Andheri and Koramangala. For each of the four stores, each evening (19:00–22:59) over four weeks is randomly assigned to test or control.
- **Control group:** evenings run with the current rider roster.
- **Test group:** evenings with added rider capacity.
- **Metric:** mean `delivery_min` of evening orders. Secondary metrics are evening on-time rate and the strict on-time rate as a guardrail.
- **H0:** mean evening delivery time in the test group ≥ in the control group.
- **H1:** the test group is faster on average.
- **Test and alpha:** one-tailed Welch test at alpha = 0.05.
 
**Caveat:** the regression shows that evening orders are slower, not that rider shortage is the cause. If the real driver is evening traffic, more riders may save far fewer minutes than the 2.5454 the model suggests. That is exactly why the fix should be tested before it is rolled out across every cluster.
 
