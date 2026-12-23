"""UniWize workflow v2: small first-principles models behind the Task 1 retry.

Every input marked ASSUMPTION is a guess to be replaced with pilot data.
Run:  python3 workflow_model.py
"""
import math

# ---------------------------------------------------------------- liquidity
# A host posts a game that still needs k players. Each weekly-active player of
# that sport independently (a) is within the host's skill band, (b) is free and
# willing at that time, (c) sees the post in time and actually joins.
# Joiners ~ Poisson(N * p).  P(fill) = P(X >= k).
P_LEVEL = 0.6          # ASSUMPTION: within +-1 band of host (3 bands)
P_TIME_ADHOC = 0.15    # ASSUMPTION: free + willing for an ad-hoc time in next 24h
P_TIME_SLOT = 0.45     # ASSUMPTION: free for a fixed weekly slot known in advance
P_RESPOND = 0.30       # ASSUMPTION: sees the post in time and commits

def p_fill(n_active, k, p_time, p_level=P_LEVEL, p_respond=P_RESPOND):
    lam = n_active * p_level * p_time * p_respond
    cdf = sum(math.exp(-lam) * lam**i / math.factorial(i) for i in range(k))
    return 1 - cdf

def n_for_fill(target, k, p_time):
    n = 1
    while p_fill(n, k, p_time) < target:
        n += 1
    return n

# ---------------------------------------------------------------- messaging
WA_MARKETING = 0.8631  # Rs per message, India, Jan 2026 (Meta via Leminai)
WA_UTILITY = 0.115     # Rs per message
WEEKS_PER_MONTH = 4.33
GST = 0.18

def wa_cost_everything(users, mkt_per_week=3, util_per_week=2):
    m = users * mkt_per_week * WEEKS_PER_MONTH * WA_MARKETING
    u = users * util_per_week * WEEKS_PER_MONTH * WA_UTILITY
    return (m + u) * (1 + GST)

def wa_cost_lean(users, active_share=0.30, util_per_week=1):
    # broadcasts go out free (WhatsApp Channel, push, email, Instagram);
    # paid API only for a reminder to people who joined a game or event
    u = users * active_share * util_per_week * WEEKS_PER_MONTH * WA_UTILITY
    return u * (1 + GST)

# ---------------------------------------------------------------- team hours
# ASSUMPTION: weekly person-hours to run each workflow at DTU pilot scale
HOURS = {
    "Events Hub (30 listings/wk x 8 min check, weekly card, 5 society onboardings)": 10,
    "Community Hub (2 Game Nights x 2 people x 4 h, matching help, ladder)": 21,
    "Sponsors Hub (20 prospects, 4 meetings, 1 proposal, reports)": 15,
    "Creators Hub (4 campaigns x 3 h of our time, vetting)": 15,
    "Content (Task 3 cadence)": 9,
    "Product build (forms now, app in winter break)": 18,
    "Trust and safety, support, finance admin": 5,
}

# ---------------------------------------------------------------- revenue stack
# One good term month at DTU; every line is ASSUMPTION except the creator net,
# which comes from the Creators Hub quant study (Rs 270 per Rs 1,500 campaign).
STACK = [
    ("Creator campaigns", 15, 270, "15 local campaigns x Rs 270 net (quant study)"),
    ("Society sponsorships brokered", 3, 0.15 * 30000, "3 deals x Rs 30K x 15% commission"),
    ("Brand activation at UniWize Game Night / league", 1, 20000 - 5000, "Rs 20K fee (Red FM college activation is Rs 20-22K) minus Rs 5K costs"),
    ("Featured event listings", 10, 300, "10 x Rs 300"),
    ("Venue partner commission", 40, 0.10 * 1200, "40 off-campus bookings x Rs 1,200 x 10%"),
]

if __name__ == "__main__":
    print("== Liquidity: weekly-active players of ONE sport needed for a game to fill")
    for k in (1, 2, 4):
        for target in (0.8, 0.9):
            a = n_for_fill(target, k, P_TIME_ADHOC)
            s = n_for_fill(target, k, P_TIME_SLOT)
            print(f"  needs {k} more, {int(target*100)}% fill: ad-hoc {a:4d} | fixed slot {s:4d}")
    print("  curve (k=2):")
    for n in (10, 25, 50, 75, 100, 150, 200, 300):
        print(f"    N={n:3d}  ad-hoc {p_fill(n,2,P_TIME_ADHOC):.2f}  slot {p_fill(n,2,P_TIME_SLOT):.2f}  slot+2 house players(k=0) 1.00")
    print("\n== WhatsApp cost per month incl. 18% GST (Rs)")
    for u in (1000, 5000, 10000):
        print(f"  {u:6d} users: everything on API {wa_cost_everything(u):10,.0f} | lean {wa_cost_lean(u):8,.0f}")
    print("\n== Team hours per week at pilot scale")
    tot = 0
    for k, v in HOURS.items():
        tot += v
        print(f"  {v:3d}  {k}")
    print(f"  {tot:3d}  TOTAL")
    print("\n== Revenue stack, one good term month at DTU (illustrative)")
    g = 0
    for name, qty, unit, note in STACK:
        line = qty * unit
        g += line
        print(f"  {name:48s} Rs {line:8,.0f}   ({note})")
    print(f"  {'TOTAL':48s} Rs {g:8,.0f}")
    for label, f in (("Dec (x0.4)", 0.4), ("Feb fest (x1.3)", 1.3), ("Jun (x0.2)", 0.2)):
        print(f"  seasonality {label}: Rs {g*f:,.0f}")
