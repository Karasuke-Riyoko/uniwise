import json, math, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
D = "/tmp/claude-0/-home-claude/e69a13b9-40dd-5b3c-88f2-6602cf32c48e/scratchpad/"
o = json.load(open(D + "model_out.json"))
C1, C2, C3, INK, INK2, GRID = "#2a78d6", "#eb6834", "#1baf7a", "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True})

def save(fig, name):
    fig.tight_layout(); fig.savefig(D + name, dpi=200); plt.close(fig)

# 1. views distribution for a campus creator (mean 800, sigma 1.2)
rng = np.random.default_rng(1)
v = rng.lognormal(math.log(800) - 0.72, 1.2, 200000)
fig, ax = plt.subplots(figsize=(6.4, 2.7))
bins = np.logspace(1, 5.3, 60)
ax.hist(v, bins=bins, color=C1, rwidth=0.85)
ax.set_xscale("log"); ax.axvline(1e4, color=INK2, lw=1, ls="--")
ax.text(1.1e4, ax.get_ylim()[1]*0.85, "10K views\n(about 1 reel in 290)", color=INK, fontsize=8)
ax.axvline(np.median(v), color=INK2, lw=1)
ax.text(np.median(v)*1.1, ax.get_ylim()[1]*0.92, f"median {np.median(v):.0f}", color=INK, fontsize=8)
ax.set_xlabel("Views per reel (log scale)"); ax.set_ylabel("Simulated reels")
save(fig, "c_views.png")

# 2. ROI distribution
r = np.load(D + "roi_total.npy")
fig, ax = plt.subplots(figsize=(6.4, 2.7))
ax.hist(np.clip(r, 0, 4), bins=np.linspace(0, 4, 61), color=C1, rwidth=0.85)
ax.axvline(1, color=C2, lw=1.5)
ax.text(1.05, ax.get_ylim()[1]*0.85, f"break-even\n{o['mc']['p_roi_total_ge1']*100:.0f}% of campaigns to the right", color=INK, fontsize=8)
ax.set_xlabel("Cafe's return on a Rs 1,500 reel (gross profit / cost; values over 4 shown at 4)"); ax.set_ylabel("Simulated campaigns")
save(fig, "c_roi.png")

# 3. tornado
t = o["tornado"]; base = o["roi_base"]
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for i, (name, a, b) in enumerate(t):
    lo, hi = min(a, b), max(a, b)
    ax.barh(i, hi - lo, left=lo, color=C1, height=0.55)
    ax.text(lo - 0.02, i, f"{lo:.2f}", va="center", ha="right", fontsize=7.5, color=INK2)
    ax.text(hi + 0.02, i, f"{hi:.2f}", va="center", ha="left", fontsize=7.5, color=INK2)
ax.set_yticks(range(len(t))); ax.set_yticklabels([x[0] for x in t])
ax.axvline(base, color=INK2, lw=1); ax.axvline(1, color=C2, lw=1.5, ls="--")
ax.text(1.01, len(t) - 0.4, "break-even", color=INK, fontsize=8)
ax.set_xlabel(f"Cafe ROI on one reel (base case {base:.2f})"); ax.set_xlim(0, 1.75)
save(fig, "c_tornado.png")

# 4. category: new customers needed
ct = sorted(o["cat_table"], key=lambda x: x[2])
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.barh([c[0] for c in ct], [c[2] for c in ct], color=[C3 if c[2] < 1 else C1 for c in ct], height=0.55)
for i, c in enumerate(ct): ax.text(c[2] + 0.15, i, f"{c[2]:.1f}", va="center", fontsize=8, color=INK)
ax.axvline(o["mc"]["new_cust_median"], color=C2, lw=1.5, ls="--")
ax.text(o["mc"]["new_cust_median"] + 0.15, -0.9, f"median new customers per reel: {o['mc']['new_cust_median']:.1f}", color=INK, fontsize=8)
ax.set_xlabel("New customers needed to repay a Rs 1,500 reel"); ax.set_ylim(-1.3, len(ct) - 0.5)
save(fig, "c_category.png")

# 5. cumulative cash by scenario
fig, ax = plt.subplots(figsize=(6.4, 2.9))
for (k, rows), c in zip(o["scen"].items(), (C2, C1, C3)):
    y = [r["cum"] / 1e5 for r in rows]
    ax.plot(range(1, 37), y, color=c, lw=2)
    ax.text(36.4, y[-1] + {"Bear": -1.6, "Base": 1.4, "Bull": 0}[k], f"{k} ({y[-1]:+.1f})", color=INK, va="center", fontsize=8.5)
ax.axhline(0, color=INK2, lw=0.8)
ax.set_xticks([1, 7, 13, 19, 25, 31, 36]); ax.set_xticklabels(["Nov 26", "May 27", "Nov 27", "May 28", "Nov 28", "May 29", "Oct 29"])
ax.set_ylabel("Cumulative cash, Rs lakh"); ax.set_xlim(1, 42)
save(fig, "c_cash.png")

# 6. monthly revenue base scenario stacked by line
rows = o["scen"]["Base"]
loc = np.array([r["local"] * o["net_per_local"] for r in rows]); soc = np.array([r["soc"] * 270 for r in rows])
br = np.array([r["brand"] * o["net_per_brand"] for r in rows]); cost = [r["cost"] for r in rows]
fig, ax = plt.subplots(figsize=(6.4, 2.8))
x = np.arange(1, 37)
ax.bar(x, loc / 1e3, color=C1, width=0.8, label="Local businesses")
ax.bar(x, soc / 1e3, bottom=loc / 1e3, color=C3, width=0.8, label="Societies & fests")
ax.bar(x, br / 1e3, bottom=(loc + soc) / 1e3, color=C2, width=0.8, label="Student-focused brands")
ax.step(x, np.array(cost) / 1e3, where="mid", color=INK, lw=1.2, label="Monthly team & running cost")
ax.set_xticks([1, 7, 13, 19, 25, 31, 36]); ax.set_xticklabels(["Nov 26", "May 27", "Nov 27", "May 28", "Nov 28", "May 29", "Oct 29"])
ax.set_ylabel("Rs thousand per month"); ax.legend(frameon=False, fontsize=7.5, loc="upper left")
save(fig, "c_base_monthly.png")
print("ok")
