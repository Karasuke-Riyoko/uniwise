"""UniWize zero-budget marketing: 30-day DTU sprint planning model (v2, 12 Oct 2026).

Every channel input below is an ASSUMPTION (low, most likely, high) unless its note names a source.
The model is for ranking channels and sizing a realistic range, not a forecast. Replace the inputs
with the tracking sheet's real numbers after the first two weeks and re-run.

Run:  UW_BUILD=/some/dir python3 model.py   (writes model_out.json there; default ./build)
"""
import json, math, os
import numpy as np

OUT = os.environ.get("UW_BUILD", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
os.makedirs(OUT, exist_ok=True)

# Students reachable on DTU's main campus. NIRF 2025 (University category): 13,189 UG + PG and
# 1,381 PhD on roll; we leave out most BBA/MBA students at the East Delhi (Vivek Vihar) campus.
POOL = 12_500  # ASSUMPTION built on NIRF 2025

# units  = times we run the channel in 30 days
# reach  = people reached per unit (for game night and captains: new sign-ups per unit directly)
# steps  = conversion steps from reached to verified sign-up (multiplied)
# hours  = team person-hours per unit; fixed = one-off hours
# w4     = share of these sign-ups who do something real (play, RSVP, attend) in week 4
CHANNELS = [
    dict(key="captains", name="Team captains post 'need N more' games",
         units=(4, 6, 12), reach=(3, 8, 18), steps=[], hours=(1, 1.5, 3), fixed=0, w4=(0.40, 0.50, 0.65),
         basis="Hard side first (Chen 2021); new players per captain is an assumption"),
    dict(key="teaser", name="Launch-hour teaser on Instagram (tbh method)",
         units=(1, 1, 1), reach=(120, 300, 800), steps=[(0.20, 0.35, 0.50)], hours=(6, 10, 15), fixed=0,
         w4=(0.15, 0.25, 0.35), basis="tbh launch method (Indie Hackers); follow-request numbers assumed"),
    dict(key="hostel", name="Hostel wing reps + weekly hostel tournament",
         units=(3, 6, 10), reach=(50, 80, 140), steps=[(0.10, 0.20, 0.35)], hours=(2, 3, 5), fixed=0,
         w4=(0.30, 0.45, 0.60), basis="Group-by-group launches (Tinder, Snackpass); numbers assumed"),
    dict(key="society", name="Society events run on UniWize (free RSVP + check-in)",
         units=(2, 4, 7), reach=(50, 100, 250), steps=[(0.25, 0.40, 0.65)], hours=(4, 6, 10), fixed=0,
         w4=(0.20, 0.30, 0.45), basis="Organiser loop (Unstop); Fizz formal 50 to ~700 RSVPs; numbers assumed"),
    dict(key="cr", name="Class reps share a weekly class card",
         units=(8, 15, 30), reach=(55, 65, 75), steps=[(0.04, 0.10, 0.22)], hours=(0.5, 1, 1.5), fixed=0,
         w4=(0.15, 0.25, 0.40), basis="~160 B.Tech sections if ~65 per section (assumption)"),
    dict(key="guide", name="Freshers' survival guide (full version needs sign-up)",
         units=(1, 1, 1), reach=(800, 1500, 3000), steps=[(0.02, 0.05, 0.10)], hours=(8, 14, 20), fixed=0,
         w4=(0.15, 0.25, 0.35), basis="New batch every year (Fizz/Stanford Social Media Lab); numbers assumed"),
    dict(key="gamenight", name="Weekly Game Night (same day, same place)",
         units=(3, 4, 5), reach=(6, 15, 35), steps=[], hours=(6, 8, 12), fixed=0, w4=(0.40, 0.55, 0.70),
         basis="Launch parties (Tinder), in-person events (Fizz, Snackpass); numbers assumed"),
    dict(key="posters", name="Posters on approved noticeboards",
         units=(8, 15, 30), reach=(200, 500, 1500), steps=[(0.005, 0.015, 0.04), (0.15, 0.30, 0.50)],
         hours=(0.25, 0.4, 0.75), fixed=0, w4=(0.10, 0.18, 0.28),
         basis="Poster scan rate 1-4% (Linkbreakers vendor benchmark); rest assumed"),
    dict(key="tables", name="Canteen table cards with a live count",
         units=(2, 3, 5), reach=(400, 800, 1800), steps=[(0.02, 0.06, 0.15), (0.15, 0.30, 0.50)],
         hours=(2, 3, 4), fixed=0, w4=(0.10, 0.20, 0.30),
         basis="Table cards scan far better than posters (Linkbreakers); campus rates assumed lower"),
    dict(key="whatsapp", name="Monday 'What's on at DTU' card via group admins",
         units=(15, 30, 60), reach=(60, 120, 250), steps=[(0.01, 0.03, 0.07), (0.20, 0.35, 0.50)],
         hours=(0.1, 0.15, 0.25), fixed=12, w4=(0.20, 0.30, 0.40),
         basis="Curation-led growth (LBB, Delhi); WhatsApp 500M+ users in India; rates assumed"),
    dict(key="desk", name="Help desk at crowd spots with a live demo",
         units=(3, 5, 8), reach=(20, 40, 90), steps=[(0.25, 0.40, 0.60)], hours=(4, 5, 6), fixed=0,
         w4=(0.12, 0.20, 0.30), basis="Manual recruiting (Graham 2013); numbers assumed"),
    dict(key="meme", name="Meme / confession page collabs",
         units=(1, 2, 5), reach=(1500, 4000, 10000), steps=[(0.003, 0.008, 0.02), (0.25, 0.35, 0.50)],
         hours=(2, 3, 4), fixed=0, w4=(0.10, 0.18, 0.25), basis="Fizz used campus meme pages; numbers assumed"),
    dict(key="reels", name="Instagram reels and collab posts",
         units=(6, 10, 16), reach=(300, 1000, 4000), steps=[(0.002, 0.006, 0.015), (0.25, 0.35, 0.50)],
         hours=(3, 4, 6), fixed=0, w4=(0.10, 0.20, 0.30),
         basis="Collabs, trial reels, sends (Instagram 2024-25); reach of a new account assumed"),
]
K = (0.10, 0.20, 0.40)        # ASSUMPTION: new sign-ups each sign-up brings via share cards + invites, per 2-week cycle
W4_LOOP = (0.25, 0.35, 0.45)  # ASSUMPTION: week-4 activity of people who came via a friend's link
LOOP_HOURS = 8                # share-card template + referral tracking
# Channels are not independent: if students do not want UniWize, every channel converts worse at once.
# Most likely values sit below 1.0 on purpose: plans tend to overestimate results (the planning fallacy),
# so every channel is shaded down 15% and every retention input 10% before anything is measured.
APPEAL = (0.30, 0.85, 1.30)   # ASSUMPTION: multiplies every channel's sign-up conversion
STICKY = (0.50, 0.90, 1.25)   # ASSUMPTION: multiplies week-4 activity and the invite loop
MUST_RUN = ["gamenight", "captains"]  # the supply side: without games there is nothing to sign up for


def mode(t): return t[1]


def pert(rng, t, n):
    """Beta-PERT draw: most likely value carries 4x the weight of the extremes (mean = (a + 4m + b) / 6)."""
    a, m, b = t
    if a == b:
        return np.full(n, float(m))
    al, be = 1 + 4 * (m - a) / (b - a), 1 + 4 * (b - m) / (b - a)
    return a + (b - a) * rng.beta(al, be, n)


def run(params, k, w4_loop, appeal=1.0, sticky=1.0):
    """params: dict key -> dict(units, reach, steps(list), hours, w4) as arrays or floats."""
    seed, ret, hrs, per = 0.0, 0.0, LOOP_HOURS, {}
    for c in CHANNELS:
        p = params[c["key"]]
        conv = appeal
        for s in p["steps"]:
            conv = conv * s
        conv = np.minimum(conv, 0.95) if p["steps"] else conv
        s_i = p["units"] * p["reach"] * conv
        h_i = p["units"] * p["hours"] + (c["fixed"] if np.any(p["units"] > 0) else 0)
        w4 = np.minimum(p["w4"] * sticky, 0.95)
        per[c["key"]] = (s_i, h_i, s_i * w4)
        seed, ret, hrs = seed + s_i, ret + s_i * w4, hrs + h_i
    k = k * sticky
    w4_loop = np.minimum(w4_loop * sticky, 0.95)
    loop_raw = seed * (k + k * k)              # two referral cycles inside 30 days
    total_raw = seed + loop_raw
    total = POOL * (1 - np.exp(-total_raw / POOL))  # people reached twice only sign up once
    f = total / total_raw
    retained = f * (ret + loop_raw * w4_loop)
    per = {key: (s * f, h, r * f) for key, (s, h, r) in per.items()}
    return total, retained, hrs, per, f * loop_raw


def g0():
    return mode(APPEAL), mode(STICKY)


def mode_params():
    return {c["key"]: dict(units=mode(c["units"]), reach=mode(c["reach"]), steps=[mode(s) for s in c["steps"]],
                           hours=mode(c["hours"]), w4=mode(c["w4"])) for c in CHANNELS}


# ---------------------------------------------------------------- Monte Carlo
N = 50_000
rng = np.random.default_rng(2026)
mc_params = {c["key"]: dict(units=np.round(pert(rng, c["units"], N)), reach=pert(rng, c["reach"], N),
                            steps=[pert(rng, s, N) for s in c["steps"]], hours=pert(rng, c["hours"], N),
                            w4=pert(rng, c["w4"], N)) for c in CHANNELS}
k_mc, wl_mc = pert(rng, K, N), pert(rng, W4_LOOP, N)
ap_mc, st_mc = pert(rng, APPEAL, N), pert(rng, STICKY, N)
tot, ret, hrs, per, loop = run(mc_params, k_mc, wl_mc, ap_mc, st_mc)
pct = lambda a, q: float(np.percentile(a, q))
mc = dict(signups=[pct(tot, q) for q in (10, 50, 90)], retained=[pct(ret, q) for q in (10, 50, 90)],
          hours=[pct(hrs, q) for q in (10, 50, 90)], share_retained=float(np.median(ret / tot)),
          p_ge_300=float((tot >= 300).mean()), p_ge_600=float((tot >= 600).mean()), p_ge_1000=float((tot >= 1000).mean()),
          p_ret_ge_250=float((ret >= 250).mean()), loop_share=float(np.median(loop / tot)))
np.save(os.path.join(OUT, "signups_mc.npy"), tot)

chan = []
for c in CHANNELS:
    s, h, r = per[c["key"]]
    chan.append(dict(key=c["key"], name=c["name"], signups=float(np.mean(s)), hours=float(np.mean(h)),
                     retained=float(np.mean(r)), basis=c["basis"],
                     signups_p10=pct(s, 10), signups_p90=pct(s, 90),
                     ret_per_10h=float(np.mean(r) / np.mean(h) * 10), su_per_10h=float(np.mean(s) / np.mean(h) * 10),
                     min_per_signup=float(np.mean(h) * 60 / np.mean(s))))
chan.sort(key=lambda x: -x["ret_per_10h"])

# ---------------------------------------------------------------- base case (all inputs at most likely)
bp = mode_params()
b_tot, b_ret, b_hrs, b_per, b_loop = run(bp, mode(K), mode(W4_LOOP), *g0())
base_chan = {key: dict(signups=float(s), hours=float(h), retained=float(r)) for key, (s, h, r) in b_per.items()}
base = dict(signups=float(b_tot), retained=float(b_ret), hours=float(b_hrs), loop=float(b_loop))

# ---------------------------------------------------------------- tornado on week-4 active users
labels = {"units": "times run", "reach": "reach per run", "hours": "hours", "w4": "week-4 activity"}
rows = []
for c in CHANNELS:
    for fld in ("units", "reach", "w4"):
        vals = []
        for end in (0, 2):
            p = mode_params(); p[c["key"]][fld] = c[fld][end]
            vals.append(float(run(p, mode(K), mode(W4_LOOP), *g0())[1]))
        rows.append((f"{c['name'].split(' (')[0]}: {labels[fld]}", vals[0], vals[1]))
    for i, s in enumerate(c["steps"]):
        vals = []
        for end in (0, 2):
            p = mode_params(); p[c["key"]]["steps"][i] = s[end]
            vals.append(float(run(p, mode(K), mode(W4_LOOP), *g0())[1]))
        rows.append((f"{c['name'].split(' (')[0]}: conversion step {i + 1}", vals[0], vals[1]))
for nm, t, which in (("Share-card and invite loop (k)", K, "k"), ("Week-4 activity of invited friends", W4_LOOP, "wl")):
    vals = []
    for end in (0, 2):
        kk = t[end] if which == "k" else mode(K)
        wl = t[end] if which == "wl" else mode(W4_LOOP)
        vals.append(float(run(mode_params(), kk, wl, *g0())[1]))
    rows.append((nm, vals[0], vals[1]))
for nm, t, which in (("Student appeal (every channel's conversion)", APPEAL, "ap"),
                     ("Stickiness (week-4 activity and invites)", STICKY, "st")):
    vals = []
    for end in (0, 2):
        vals.append(float(run(mode_params(), mode(K), mode(W4_LOOP),
                              t[end] if which == "ap" else mode(APPEAL), t[end] if which == "st" else mode(STICKY))[1]))
    rows.append((nm, vals[0], vals[1]))
rows.sort(key=lambda r: -abs(r[2] - r[1]))
tornado = rows[:10]

# ---------------------------------------------------------------- what to run on a smaller time budget
greedy = {}
order = MUST_RUN + [c["key"] for c in chan if c["key"] not in MUST_RUN]
for budget in (80, 120, 180):
    picked, used = [], LOOP_HOURS
    for key in order:
        cm = next(c for c in CHANNELS if c["key"] == key)
        h = mode(cm["units"]) * mode(cm["hours"]) + cm["fixed"]
        if used + h <= budget:
            picked.append(key); used += h
    p = mode_params()
    for c in CHANNELS:
        if c["key"] not in picked:
            p[c["key"]]["units"] = 0
    t_, r_, h_, _, _ = run(p, mode(K), mode(W4_LOOP), *g0())
    greedy[budget] = dict(channels=picked, signups=float(t_), retained=float(r_), hours=float(h_))

# cumulative curve: add channels in priority order (supply rituals first, then by efficiency)
curve, picked = [], []
for key in order:
    picked.append(key)
    p = mode_params()
    for c in CHANNELS:
        if c["key"] not in picked:
            p[c["key"]]["units"] = 0
    t_, r_, h_, _, _ = run(p, mode(K), mode(W4_LOOP), *g0())
    curve.append(dict(key=key, hours=float(h_), signups=float(t_), retained=float(r_)))

out = dict(pool=POOL, N=N, mc=mc, chan=chan, base=base, base_chan=base_chan, tornado=tornado, greedy=greedy, curve=curve,
           inputs=[dict(name=c["name"], units=c["units"], reach=c["reach"], steps=c["steps"], hours=c["hours"],
                        fixed=c["fixed"], w4=c["w4"], basis=c["basis"]) for c in CHANNELS],
           K=K, W4_LOOP=W4_LOOP, LOOP_HOURS=LOOP_HOURS, APPEAL=APPEAL, STICKY=STICKY, MUST_RUN=MUST_RUN)
json.dump(out, open(os.path.join(OUT, "model_out.json"), "w"), indent=1)

print(f"MC sign-ups P10/50/90: {[round(x) for x in mc['signups']]}  retained: {[round(x) for x in mc['retained']]}"
      f"  hours: {[round(x) for x in mc['hours']]}")
print(f"P(>=300) {mc['p_ge_300']:.2f}  P(>=600) {mc['p_ge_600']:.2f}  P(>=1000) {mc['p_ge_1000']:.2f}"
      f"  P(ret>=250) {mc['p_ret_ge_250']:.2f}  share retained {mc['share_retained']:.2f}  loop share {mc['loop_share']:.2f}")
print(f"Base: {base}")
for c in chan:
    print(f"{c['name'][:52]:52s} su {c['signups']:6.0f} ({c['signups_p10']:4.0f}-{c['signups_p90']:4.0f})"
          f" h {c['hours']:5.1f} ret {c['retained']:5.0f} ret/10h {c['ret_per_10h']:5.1f} su/10h {c['su_per_10h']:5.1f}"
          f" min/su {c['min_per_signup']:5.1f}")
for r in tornado:
    print(f"{r[0][:60]:60s} {r[1]:6.0f} {r[2]:6.0f}")
for b, g in greedy.items():
    print(b, g)
for c in curve:
    print(f"curve {c['key']:10s} h {c['hours']:6.1f} su {c['signups']:6.0f} ret {c['retained']:5.0f}")
