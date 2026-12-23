"""Creators Hub quantitative model. All inputs live in A (assumptions) with a source tag."""
import json, math
import numpy as np
from scipy_free import norm_sf, norm_ppf

rng = np.random.default_rng(42)
N = 200_000

# ---------------------------------------------------------------- assumptions
A = {
 # market
 "dtu_students": (12247, "NIRF 2025 data submission, DTU (UG 10,431 + PG 507 + PhD 1,309)"),
 "du_ug_admits": (72230, "Careers360, Nov 2025: DU UG admissions 2025-26 across 69 colleges"),
 "du_pg_admits": (10457, "Careers360, Nov 2025: DU PG admissions 2025-26"),
 # pricing (INR)
 "nano_rate_low": (500, "Dazzlerr 2026 rate card: nano (1K-10K) reel Rs 500-5,000"),
 "nano_rate_high": (5000, "Dazzlerr 2026"),
 "local_campaign_price": (1500, "ASSUMPTION: campus nano reel priced at low end of nano band"),
 "brand_campaign_price": (10000, "ASSUMPTION: 5-creator multi-campus package for a student-focused brand"),
 "take_rate": (0.20, "Benchmark: agencies 15-25%, self-serve platforms 8-15% (upGrowth 2026)"),
 "payment_fee": (0.02, "ASSUMPTION: typical Indian payment-gateway fee ~2% of GMV"),
 # reach
 "avg_views_1_5k": (580, "Socialinsider 2025: avg reel views, accounts with 1-5K followers"),
 "avg_views_5_10k": (1000, "Socialinsider 2025: avg reel views, accounts with 5-10K followers"),
 "meta_cpm_usd": (1.35, "Superads: median Meta CPM India, Jul 2025-Jul 2026 (monthly range $0.36-$5.02)"),
 "usd_inr": (85, "ASSUMPTION: Rs 85 per USD"),
}
V = {k: v[0] for k, v in A.items()}

# ---------------------------------------------------------------- 1. virality
# Platform-wide short-video tail (Quso, 32,229 TikTok posts): P(>1k)=1/6, P(>10k)=1/35, P(>100k)=1/358
thr = np.array([1e3, 1e4, 1e5]); tail = np.array([1/6, 1/35, 1/358])
z = np.array(norm_ppf(1 - tail))
# fit ln(views) = mu + sigma*z  (least squares)
sig_pf, mu_pf = np.polyfit(z, np.log(thr), 1)
platform_fit = {"sigma": sig_pf, "median": math.exp(mu_pf)}

def p_exceed(mean_views, sigma, threshold):
    median = mean_views / math.exp(sigma**2 / 2)
    return norm_sf((math.log(threshold) - math.log(median)) / sigma)

viral_table = []
for label, mean in [("1-5K followers", V["avg_views_1_5k"]), ("5-10K followers", V["avg_views_5_10k"])]:
    for s in (0.8, 1.2, 1.6):
        viral_table.append([label, s, *(p_exceed(mean, s, t) for t in (5e3, 1e4, 1e5))])
viral_table.append(["Platform-wide (all accounts)", round(sig_pf, 2),
                    norm_sf((math.log(5e3) - mu_pf) / sig_pf), 1/35, 1/358])

# P(at least one reel > 10k in n campaign reels), creator mean 800 views, sigma 1.2
p1 = p_exceed(800, 1.2, 1e4)
at_least_one = {n: 1 - (1 - p1)**n for n in (10, 50, 100, 300)}

# ---------------------------------------------------------------- 2. per-view cost vs Meta ads
meta_cpm_inr = V["meta_cpm_usd"] * V["usd_inr"]
creator_cpm = V["local_campaign_price"] / 800 * 1000
cpm_ratio = creator_cpm / meta_cpm_inr

# ---------------------------------------------------------------- 3. Monte Carlo: one local-cafe campaign
def lognorm_from_mean(mean, sigma, n):
    return rng.lognormal(np.log(mean) - sigma**2 / 2, sigma, n)

def tri(lo, mode, hi, n): return rng.triangular(lo, mode, hi, n)

views = lognorm_from_mean(tri(500, 800, 1500, N), 1.2, N)
local_share = tri(0.2, 0.4, 0.6, N)          # ASSUMPTION; verify via Instagram insights "top cities"
visit_rate = tri(0.005, 0.015, 0.04, N)      # anchored on F&B conversion 1-3% (Umbrex)
aov = tri(120, 180, 300, N)                  # ASSUMPTION: campus cafe ticket
margin = tri(0.40, 0.50, 0.60, N)            # ASSUMPTION: contribution margin after food cost
repeat = tri(0.0, 1.0, 3.0, N)               # ASSUMPTION: extra visits per new customer in a semester
cost = V["local_campaign_price"]
new_cust = views * local_share * visit_rate
gp_first = new_cust * aov * margin
gp_total = new_cust * aov * margin * (1 + repeat)
roi_first = gp_first / cost
roi_total = gp_total / cost

mc = {
 "views_median": float(np.median(views)), "views_p90": float(np.percentile(views, 90)),
 "new_cust_median": float(np.median(new_cust)), "new_cust_p10": float(np.percentile(new_cust, 10)),
 "new_cust_p90": float(np.percentile(new_cust, 90)),
 "roi_first_median": float(np.median(roi_first)), "roi_total_median": float(np.median(roi_total)),
 "p_roi_first_ge1": float((roi_first >= 1).mean()), "p_roi_total_ge1": float((roi_total >= 1).mean()),
 "breakeven_cust_first": cost / (180 * 0.5),
 "breakeven_cust_total": cost / (180 * 0.5 * 2),
}

# same campaign, 3 creators for Rs 4,000 (audiences overlap 30%)
v3 = sum(lognorm_from_mean(tri(500, 800, 1500, N), 1.2, N) for _ in range(3)) * 0.7
roi3 = v3 * local_share * visit_rate * aov * margin * (1 + repeat) / 4000
mc["p_roi_total_ge1_bundle3"] = float((roi3 >= 1).mean())

# tornado on median total ROI: swing each input lo/hi holding others at mode
base = dict(views=800, local=0.4, visit=0.015, aov=180, margin=0.5, repeat=1.0, price=1500)
rng_inputs = {"Visit rate of local viewers (0.5%-4%)": ("visit", 0.005, 0.04),
              "Repeat visits per new customer (0-3)": ("repeat", 0, 3),
              "Avg views per reel (500-1,500)": ("views", 500, 1500),
              "Local share of viewers (20%-60%)": ("local", 0.2, 0.6),
              "Price per reel (Rs 3,000-Rs 800)": ("price", 3000, 800),
              "Order value (Rs 120-300)": ("aov", 120, 300),
              "Margin (40%-60%)": ("margin", 0.4, 0.6)}
def roi_point(p): return p["views"]*p["local"]*p["visit"]*p["aov"]*p["margin"]*(1+p["repeat"])/p["price"]
roi_base = roi_point(base)
tornado = []
for name, (k, lo, hi) in rng_inputs.items():
    a = roi_point({**base, k: lo}); b = roi_point({**base, k: hi})
    tornado.append((name, a, b))
tornado.sort(key=lambda t: abs(t[2] - t[1]))

# ---------------------------------------------------------------- 4. money split per Rs 1,500 campaign
price = V["local_campaign_price"]
split = {"Creator": price * (1 - V["take_rate"]),
         "Payment gateway": price * V["payment_fee"],
         "Uniwise (net)": price * (V["take_rate"] - V["payment_fee"])}
net_per_local = split["Uniwise (net)"]
net_per_brand = V["brand_campaign_price"] * (V["take_rate"] - V["payment_fee"])
creator_hourly = split["Creator"] / 4  # ASSUMPTION 4 hours per reel

# ---------------------------------------------------------------- 5. 36-month platform scenarios
# month 1 = Nov 2026. Seasonality by calendar month (ASSUMPTION: exams Dec/May, summer break Jun-Jul, fest season Feb)
season = {1: 1.0, 2: 1.3, 3: 1.1, 4: 0.9, 5: 0.4, 6: 0.2, 7: 0.3, 8: 1.0, 9: 1.1, 10: 1.2, 11: 0.9, 12: 0.4}
SC = {
 "Bear": dict(adopt=0.10, freq=0.5, leak=0.45, brand_start=13, brand_max=2, soc=0.10, du_biz=300, delhi_biz=0,
              ramp=12, team_cost=[(1, 2000), (13, 8000)]),
 "Base": dict(adopt=0.20, freq=1.0, leak=0.30, brand_start=7, brand_max=8, soc=0.20, du_biz=600, delhi_biz=800,
              ramp=9, team_cost=[(1, 5000), (7, 20000), (19, 60000)]),
 "Bull": dict(adopt=0.30, freq=1.5, leak=0.15, brand_start=5, brand_max=25, soc=0.35, du_biz=900, delhi_biz=1500,
              ramp=6, team_cost=[(1, 5000), (7, 30000), (19, 120000)]),
}
DTU_BIZ = 80        # ASSUMPTION: student-facing businesses within ~2 km of DTU (verify on Google Maps)
SOCIETIES = 50      # ASSUMPTION: DTU societies & fest teams buying promotion
def scen(p):
    rows = []; cum = 0
    for m in range(1, 37):
        cal = (10 + m) % 12 + 1  # m=1 -> Nov
        s = season[cal]
        def ramp(start):
            return 0 if m < start else min(1.0, (m - start + 1) / p["ramp"])
        biz = DTU_BIZ * ramp(1) + p["du_biz"] * ramp(7) + p["delhi_biz"] * ramp(19)
        local_n = biz * p["adopt"] * p["freq"] * s
        # leakage: share of repeat business that goes direct (applies to on-platform volume after month 3)
        local_n *= (1 - p["leak"] * min(1, max(0, (m - 3) / 6)))
        soc_n = (SOCIETIES * ramp(1) + 4 * SOCIETIES * ramp(7)) * p["soc"] * 2 / 12 * s * (1.8 if cal in (1, 2, 9, 10) else 1)
        brand_n = 0 if m < p["brand_start"] else p["brand_max"] * min(1, (m - p["brand_start"] + 1) / 12) * s
        rev = local_n * net_per_local + soc_n * 1500 * 0.18 + brand_n * net_per_brand
        gmv = (local_n + soc_n) * 1500 + brand_n * V["brand_campaign_price"]
        cost = [c for start, c in p["team_cost"] if m >= start][-1]
        cum += rev - cost
        rows.append(dict(m=m, cal=cal, local=local_n, soc=soc_n, brand=brand_n, gmv=gmv, rev=rev, cost=cost, cum=cum))
    return rows
scen_out = {k: scen(p) for k, p in SC.items()}

def year(rows, y): return sum(r["rev"] for r in rows[(y-1)*12:y*12]), sum(r["gmv"] for r in rows[(y-1)*12:y*12]), sum(r["cost"] for r in rows[(y-1)*12:y*12])

# break-even volumes
breakeven = {f"Rs {c:,}/month": (c / net_per_local, c / net_per_brand) for c in (10000, 25000, 60000, 150000)}

# DTU-only ceiling
dtu_ceiling = {a: DTU_BIZ * a * 1.0 * net_per_local for a in (0.1, 0.2, 0.3, 0.5)}

# creator supply
creator_need = {}
for k, rows in scen_out.items():
    peak = max(r["local"] + r["soc"] + r["brand"] * 5 for r in rows)
    creator_need[k] = (peak, peak / 3)  # max 3 sponsored reels per creator per month (ASSUMPTION)

out = dict(A=A, platform_fit=platform_fit, viral_table=viral_table, p1=p1, at_least_one=at_least_one,
           meta_cpm_inr=meta_cpm_inr, creator_cpm=creator_cpm, cpm_ratio=cpm_ratio, mc=mc, tornado=tornado,
           roi_base=roi_base, split=split, net_per_local=net_per_local, net_per_brand=net_per_brand,
           creator_hourly=creator_hourly, breakeven=breakeven, dtu_ceiling=dtu_ceiling, creator_need=creator_need,
           years={k: [year(r, y) for y in (1, 2, 3)] for k, r in scen_out.items()},
           scen=scen_out, SC=SC, season=season)
np.save("/tmp/claude-0/-home-claude/e69a13b9-40dd-5b3c-88f2-6602cf32c48e/scratchpad/roi_total.npy", roi_total)
json.dump(out, open("/tmp/claude-0/-home-claude/e69a13b9-40dd-5b3c-88f2-6602cf32c48e/scratchpad/model_out.json", "w"), indent=1, default=float)
if __name__ == "__main__":
    for k in ("platform_fit", "p1", "at_least_one", "meta_cpm_inr", "creator_cpm", "cpm_ratio", "mc", "roi_base",
              "split", "net_per_brand", "creator_hourly", "breakeven", "dtu_ceiling", "creator_need", "years"):
        print(k, "=", out[k])
    for r in viral_table: print(r)
    for t in tornado: print(t)

# ---------------------------------------------------------------- 6. category economics: new customers needed to repay Rs 1,500
CATS = [  # name, profit per new customer over a semester (ASSUMPTIONS, stated in report)
 ("Campus cafe / food stall", 180 * 0.5 * 2),        # Rs180 ticket, 50% margin, 2 visits
 ("Bubble tea / dessert shop", 220 * 0.55 * 2),
 ("Gym (3-month plan)", 1800 * 3 * 0.6),
 ("Print / stationery shop", 60 * 0.4 * 6),
 ("PG / hostel bed (1st month)", 9000 * 0.3),
 ("Coaching / test-prep course", 25000 * 0.3),
 ("Fest / event tickets", 300 * 0.7),
]
cat_table = [(n, p, 1500 / p) for n, p in CATS]
rev_mix = {}
for k, rows in scen_out.items():
    y2 = rows[12:24]
    rev_mix[k] = dict(local=sum(r["local"] for r in y2) * net_per_local,
                      soc=sum(r["soc"] for r in y2) * 1500 * 0.18,
                      brand=sum(r["brand"] for r in y2) * net_per_brand)
breakeven_visit = 0.015 / roi_base
out.update(cat_table=cat_table, rev_mix=rev_mix, breakeven_visit=breakeven_visit)
json.dump(out, open("/tmp/claude-0/-home-claude/e69a13b9-40dd-5b3c-88f2-6602cf32c48e/scratchpad/model_out.json", "w"), indent=1, default=float)
if __name__ == "__main__":
    print(cat_table); print(rev_mix); print(breakeven_visit)
    for k, rows in scen_out.items():
        print(k, [round(r["cum"]) for r in rows][::6], "first month rev>cost:", next((r["m"] for r in rows if r["rev"] > r["cost"]), None))
