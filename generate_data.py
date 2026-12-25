import csv
import os
import random
from datetime import datetime, timedelta

rng = random.Random(4040)
os.makedirs("data", exist_ok=True)

STORES = [  # store_id, cluster, city
    (1, "Andheri", "Mumbai"), (2, "Andheri", "Mumbai"), (3, "Powai", "Mumbai"), (4, "Powai", "Mumbai"),
    (5, "Thane", "Mumbai"), (6, "Thane", "Mumbai"),
    (7, "Koramangala", "Bengaluru"), (8, "Koramangala", "Bengaluru"), (9, "Whitefield", "Bengaluru"),
    (10, "Whitefield", "Bengaluru"), (11, "HSR Layout", "Bengaluru"), (12, "HSR Layout", "Bengaluru"),
]
CATEGORIES = ["Dairy & Bread", "Fruits & Vegetables", "Snacks & Beverages", "Personal Care", "Household"]
CAT_W = [0.30, 0.22, 0.24, 0.12, 0.12]
HOURS = list(range(6, 23))
HOUR_W = [0.04, 0.05, 0.05, 0.04, 0.04, 0.07, 0.07, 0.06, 0.06, 0.05, 0.05, 0.05, 0.05, 0.08, 0.09, 0.09, 0.06]
START = datetime(2026, 10, 5)

rows = []
for oid in range(1, 9001):
    sid, cluster, city = rng.choice(STORES)
    day = rng.randint(0, 27)
    hour = rng.choices(HOURS, weights=HOUR_W, k=1)[0]
    ts = START + timedelta(days=day, hours=hour, minutes=rng.randint(0, 59), seconds=rng.randint(0, 59))
    category = rng.choices(CATEGORIES, weights=CAT_W, k=1)[0]
    items = max(1, int(round(rng.gauss(4.0, 2.0))))
    distance = round(min(6.0, max(0.3, rng.gauss(1.8, 0.8))), 1)
    peak = 1 if 19 <= hour <= 22 else 0
    riders = round(max(0.2, 1.4 - 0.9 * peak + rng.gauss(0, 0.12)), 2)   # riders online per open order
    ramp = day / 27.0
    pick = 1.2 + 0.35 * items + (1.6 if category == "Fruits & Vegetables" else 0.0)
    ride = 1.0 + 2.1 * distance
    queue = 0.0
    if peak:
        queue += 1.5
        if cluster == "Andheri":
            queue += 3.0 + 3.0 * ramp
        if cluster == "Koramangala":
            queue += 1.5 + 2.0 * ramp
    if cluster == "Whitefield" and 11 <= hour <= 14:
        queue += 2.0 + 1.5 * ramp
    minutes = pick + ride + queue + rng.gauss(0, 0.9)
    rows.append([oid, sid, cluster, city, category, ts.strftime("%Y-%m-%d %H:%M:%S"), items, distance,
                 riders, int(round(max(3, minutes)))])

cluster_variants = {"Andheri": ["andheri", "Andheri W"], "Powai": ["powai ", "POWAI"], "Thane": ["thane"],
                    "Koramangala": ["koramangala", "Kormangala"], "Whitefield": ["whitefield", "White Field"],
                    "HSR Layout": ["HSR", "hsr layout"]}
cat_variants = {"Fruits & Vegetables": ["fruits & vegetables", "Fruits and Vegetables"],
                "Dairy & Bread": ["dairy & bread", "Dairy and Bread"], "Snacks & Beverages": ["snacks & beverages"]}
for r in rows:
    if rng.random() < 0.08:
        r[2] = rng.choice(cluster_variants[r[2]])
    if r[4] in cat_variants and rng.random() < 0.06:
        r[4] = rng.choice(cat_variants[r[4]])
    if rng.random() < 0.03:
        r[9] = ""                        # delivery time not recorded
    if r[9] != "" and r[9] >= 10 and rng.random() < 0.006:
        r[9] = r[9] * 10                 # extra zero typed
    if r[7] >= 1.2 and rng.random() < 0.006:
        r[7] = round(r[7] * 10, 1)       # distance typed in the wrong unit
dups = rng.sample(range(len(rows)), 60)
for i in dups:
    rows.append(list(rows[i]))
rng.shuffle(rows)

with open("data/orders_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "store_id", "cluster", "city", "category", "order_ts", "items", "distance_km",
                "riders_per_open_order", "delivery_min"])
    w.writerows(rows)
print("data/orders_raw.csv written:", len(rows), "rows")
