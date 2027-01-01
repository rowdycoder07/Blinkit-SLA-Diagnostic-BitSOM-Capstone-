# Memo: Where the 10-minute promise breaks, and what to fix first
 
**To:** Regional Operations Director, Blinkit
**Re:** Four-week delivery SLA diagnostic (5 October – 1 November 2026)
 
**Problem.** The weekly city-wide average says the 10-minute promise is slipping but not where. Over four weeks, 77.9025% of orders arrived within 10 minutes. You can fund three fixes, so the question is which three come first.
 
**Challenge.** Two things make the answer hard.
- *The raw extract could not be trusted as delivered.* It had duplicate rows, 266 blank delivery times, impossible values, and cluster names spelled 17 ways. It needed a fixed clean-up before any number meant anything.
- *Averages hide the problem.* Andheri looks mediocre at 64.9351% on time, but its daytime is fine. Its evening is at 8.2627%. The worst cells were picked because they looked worst, so the test result (p = 0.0000 as printed) overstates the evidence. The model also shows where orders are slow, not why.
 
**Resolution.** The promise breaks in three places: Andheri evenings (8.2627%), Koramangala evenings (30.5785%) and Whitefield lunches (51.4986%).
 
I recommend this order:
1. **Add evening rider capacity in Andheri and Koramangala**, estimated at 7017.7456 minutes saved.
2. **Cut the delivery radius by 0.5 km**, estimated at 9028.5037 minutes. It saves the most in total, but mostly on orders that are already on time.
3. **Speed up fruit and vegetable picking**, estimated at 2960.5123 minutes.
 
**Caveat:** Andheri is still 0.9345 minutes slower than the model explains, cause unknown. If that cause is traffic rather than riders, fix 1 will save less than estimated.
 
**Next step:** a four-week randomised trial of added evening riders in Andheri and Koramangala. Owner: City Operations heads, Mumbai and Bengaluru. Start by 1 February 2027. Whitefield lunch needs a separate investigation.
 
