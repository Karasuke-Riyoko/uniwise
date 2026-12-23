"""Creator Hub v2: extra numbers on top of the October 2026 Creators Hub quant study.

Re-uses the quant study's campaign model (uniwise/creators-hub/model/model.py, same input ranges) and adds:
  1. Creator Ads: the same money split between a creator fee and a targeted boost, plus shared food-guide slots.
  2. Team-hour economics: what UniWize earns per hour of its own team's time, by product.
  3. Category economics with researched price anchors (PG, coaching, gym, cafe).
  4. Client lifetime value at benchmark churn, and break-even volumes.
Every input is tagged SOURCE or ASSUMPTION. Run: python3 creator_hub_v2_model.py  (prints JSON)
"""
import json
import numpy as np

rng = np.random.default_rng(7)
N = 200_000


def tri(lo, mode, hi, n=N):
    return rng.triangular(lo, mode, hi, n)


def lognorm_from_mean(mean, sigma, n=N):
    return rng.lognormal(np.log(mean) - sigma ** 2 / 2, sigma, n)


# ------------------------------------------------------------------ fixed inputs
META_CPM_INR = 1.35 * 85      # SOURCE: Superads median Meta CPM India Jul 2025-Jul 2026 ($1.35) at Rs 85/$ (quant study)
DELHI_MIN_WAGE_MONTH = 18456  # SOURCE: Delhi unskilled minimum wage, 1 Apr-30 Sep 2026 (Zimyo summary)
HOURS_PER_MONTH = 26 * 8      # ASSUMPTION: 26 working days x 8 hours
MIN_WAGE_HOUR = DELHI_MIN_WAGE_MONTH / HOURS_PER_MONTH
PAY_FEE = 0.02                # SOURCE: Razorpay standard 2% (+GST); quant study used 2%

# ------------------------------------------------------------------ 1. cafe economics: organic vs Creator Ads vs shared slots
# organic part: identical ranges to the quant study
views = lognorm_from_mean(tri(500, 800, 1500), 1.2)    # SOURCE-anchored: Socialinsider 2025 nano averages
local_share = tri(0.2, 0.4, 0.6)                        # ASSUMPTION (quant study)
visit_rate = tri(0.005, 0.015, 0.04)                    # SOURCE-anchored: F&B conversion 1-3% (Umbrex), offer code at top
aov = tri(120, 180, 300)                                # ASSUMPTION (quant study)
margin = tri(0.40, 0.50, 0.60)                          # ASSUMPTION (quant study)
repeat = tri(0.0, 1.0, 3.0)                             # ASSUMPTION (quant study)
profit_per_cust = aov * margin * (1 + repeat)
cust_organic = views * local_share * visit_rate

# boosted part: all ASSUMPTIONS, to be replaced by the week-1 Rs 300 test boost and the pilot A/B
local_cpm = tri(150, 230, 400)      # ASSUMPTION: 1-mile pin + age 18-24 costs 1.3-3.5x the national median CPM
frequency = tri(1.3, 1.6, 2.2)      # ASSUMPTION: impressions per person reached
boost_local = tri(0.60, 0.80, 0.95)       # ASSUMPTION: Meta treats the radius as a preference, so some reach spills
trust_factor = tri(0.05, 0.20, 0.40)  # ASSUMPTION: a stranger seeing the boosted reel acts at 5-40% of a follower's rate


def boosted_customers(spend):
    reached = spend / local_cpm * 1000 / frequency
    return reached * boost_local * visit_rate * trust_factor


def p_breakeven(cust, price):
    return float(((cust * profit_per_cust) / price >= 1).mean())


def median_roi(cust, price):
    return float(np.median(cust * profit_per_cust / price))


def summary(cust, price):
    return dict(price=price, p=p_breakeven(cust, price), roi=median_roi(cust, price), cust=float(np.median(cust)))


cafe = {
    "organic_1500": summary(cust_organic, 1500),                          # v1 / quant-study product
    "organic_800": summary(cust_organic, 800),                            # quant-study cheaper food price
    "ads_1000_500": summary(cust_organic + boosted_customers(500), 1500),  # same Rs 1,500: creator Rs 1,000 + boost Rs 500
    "base_2000_500": summary(cust_organic + boosted_customers(500), 2500),  # v2 base package + boost, bought by a cafe
}
# shared food-guide reel: 5 cafes x Rs 700 = Rs 3,500 pool, Rs 700 of it is boost
fmt = tri(1.0, 1.5, 2.5)            # ASSUMPTION: a useful "5 places under Rs 150" reel gets 1-2.5x a normal reel's views
slot_share = tri(0.20, 0.30, 0.45)  # ASSUMPTION: each cafe gets 20-45% of the effect a solo reel would give it
per_cafe = (views * fmt * local_share * visit_rate + boosted_customers(700)) * slot_share
cafe["guide_slot_700"] = summary(per_cafe, 700)

# point estimates at the most-likely values, used in the text
mode = dict(views=800, local=0.4, visit=0.015, aov=180, margin=0.5, repeat=1.0, cpm=230, freq=1.6, blocal=0.8, trust=0.20)
ppc_mode = mode["aov"] * mode["margin"] * (1 + mode["repeat"])                 # Rs 180 per new customer
local_views_mode = mode["views"] * mode["local"]                                 # 320
reached_per_rupee = 1000 / mode["cpm"] / mode["freq"]
point = dict(
    ppc=ppc_mode, local_views=local_views_mode, meta_cpm=META_CPM_INR,
    cpm1000_local_organic=1500 / local_views_mode * 1000,                       # ~Rs 4,690 per 1,000 local views
    cpm1000_local_boost=1000 / (reached_per_rupee * mode["blocal"]),            # ~Rs 460 per 1,000 local people reached
    be_visit_organic=1500 / ppc_mode / local_views_mode,                        # 2.6% of local viewers must visit
    be_visit_boost=1 / ppc_mode / (reached_per_rupee * mode["blocal"]),         # ~0.26% of boosted local people
)

# one-at-a-time sensitivity of the Rs 1,000 + Rs 500 mix to each boost assumption
sens = {}
for name, arr, lo, hi in [("trust_factor", trust_factor, 0.05, 0.40), ("local_cpm", local_cpm, 400, 150),
                          ("boost_local", boost_local, 0.60, 0.95)]:
    res = []
    for v in (lo, hi):
        saved = arr.copy(); arr[:] = v
        res.append(p_breakeven(cust_organic + boosted_customers(500), 1500))
        arr[:] = saved
    sens[name] = res

# ------------------------------------------------------------------ 2. team-hour economics (hours are ASSUMPTIONS)
# net = UniWize's share minus the 2% payment fee on everything the client pays UniWize (ad spend is passed through)
PRODUCTS = [
    # key, label, billed by UniWize, UniWize share before fee, team hours first job, repeat job
    ("single", "Single Rs 1,500 reel at 20% (v1)", 1500, 300, 4.0, 2.5),
    ("base", "Campus Campaign, Rs 2,000 base", 2000, 800, 4.5, 3.0),
    ("guide", "Food-guide reel, 5 slots x Rs 700", 3500, 1000, 6.5, 3.0),
    ("base_pg", "Campaign + 1 PG tenant (Rs 1,500 success fee)", 3500, 800 + 0.7 * 1500, 5.0, 3.0),
    ("squad", "Fest Content Squad, Rs 12,000 at 18%", 12000, 0.18 * 12000, 4.0, 3.0),
    ("program", "Campus Program, Rs 25,000 at 30%", 25000, 0.30 * 25000, 25.0, 10.0),
]
team = []
for key, label, billed, share, h1, h2 in PRODUCTS:
    net = share - PAY_FEE * billed
    team.append(dict(key=key, label=label, billed=billed, net=net, h_first=h1, h_repeat=h2,
                     per_hour_first=net / h1, per_hour_repeat=net / h2))
NET = {t["key"]: t["net"] for t in team}

# ------------------------------------------------------------------ 3. category economics with researched ticket sizes
CATS = {  # client profit per new customer: low / mid / high. Ticket SOURCES in comments; margins/durations ASSUMPTIONS
    "Cafe / food stall": (120 * 0.4 * 1, 180 * 0.5 * 2, 300 * 0.6 * 4),          # quant study ranges
    "Gym member (3 months)": (500 * 3 * 0.6, 1000 * 3 * 0.7, 2000 * 3 * 0.8),     # Lyfskills May 2026: Rs 500-2,000/month
    "PG tenant (first month)": (8000 * 0.25, 12000 * 0.3, 15000 * 0.35),          # PTI Sep 2026; Newslaundry Nov 2024
    "PG tenant (10-month stay)": (8000 * 0.25 * 6, 12000 * 0.3 * 10, 15000 * 0.35 * 10),
    "Coaching enrolment (CAT/GATE)": (25000 * 0.3, 35000 * 0.4, 50000 * 0.5),     # Cracku Feb 2026; Collegedunia 2026
}
cat_rows = [dict(cat=k, lo=lo, mid=mid, hi=hi, cust_needed_2500=2500 / mid, campaigns_paid_by_one=mid / 2500)
            for k, (lo, mid, hi) in CATS.items()]

# ------------------------------------------------------------------ 4. client lifetime value and break-even volumes
annual_churn = (0.50, 0.60)          # SOURCE: BIA on local-media SMB churn (LSA sampling, 50-60% a year)
life_months = [1 / (1 - (1 - a) ** (1 / 12)) for a in annual_churn]
active_share = 9 / 12                # ASSUMPTION: about 3 dead months a year (exams, summer); 1 campaign per active month
ltv = {label: [NET[k] * lm * active_share for lm in life_months] for label, k in (("single", "single"), ("base", "base"))}
breakeven_25k = {k: 25000 / NET[k] for k in ("single", "base", "guide", "squad", "program")}

out = dict(cafe=cafe, point=point, sens=sens, team=team, min_wage_hour=MIN_WAGE_HOUR, cat_rows=cat_rows,
           life_months=life_months, ltv=ltv, breakeven_25k=breakeven_25k)

if __name__ == "__main__":
    print(json.dumps(out, indent=1, default=float))
