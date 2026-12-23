"""Charts for the zero-budget marketing v2 report. Reads model_out.json from UW_BUILD and writes PNGs there."""
import json, os, datetime as dt
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

D = os.environ.get("UW_BUILD", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
o = json.load(open(os.path.join(D, "model_out.json")))
BLUE, ORANGE, GRAY = "#2a78d6", "#eb6834", "#c3c2b7"
INK, INK2, MUTED, GRID, AXIS = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
                     "figure.facecolor": "white", "axes.facecolor": "white"})
SHORT = {"teaser": "Launch-hour Instagram teaser", "captains": "Captains post 'need N more'",
         "hostel": "Hostel wing reps + tournaments", "society": "Society events on UniWize",
         "cr": "Class reps' weekly class card", "guide": "Freshers' survival guide", "posters": "Posters (approved boards)",
         "tables": "Canteen table cards", "gamenight": "Weekly Game Night", "meme": "Meme / confession page collabs",
         "whatsapp": "Monday 'What's on' card", "desk": "Help desk at crowd spots", "reels": "Instagram reels + collabs"}
CORE = {"teaser", "captains", "hostel", "society", "cr"}
RITUAL = {"gamenight", "whatsapp"}


def save(fig, name):
    fig.savefig(os.path.join(D, name), dpi=220, bbox_inches="tight", pad_inches=0.05); plt.close(fig)


# 1. Week-4 active users per 10 team-hours, by channel (planning case: every input at its most likely value)
bc = o["base_chan"]
ch = sorted([dict(key=k, ret_per_10h=v["retained"] / v["hours"] * 10) for k, v in bc.items()], key=lambda x: -x["ret_per_10h"])
fig, ax = plt.subplots(figsize=(6.7, 3.6))
y = np.arange(len(ch))[::-1]
cols = [BLUE if c["key"] in CORE else ORANGE if c["key"] in RITUAL else GRAY for c in ch]
ax.barh(y, [c["ret_per_10h"] for c in ch], color=cols, height=0.62)
for yi, c in zip(y, ch):
    ax.text(c["ret_per_10h"] + 0.3, yi, f"{c['ret_per_10h']:.0f}", va="center", fontsize=7.5, color=INK2)
ax.set_yticks(y); ax.set_yticklabels([SHORT[c["key"]] for c in ch])
ax.set_xlabel("Students still active in week 4, per 10 team-hours spent (planning case)")
ax.grid(axis="y", visible=False); ax.set_xlim(0, max(c["ret_per_10h"] for c in ch) * 1.15)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=BLUE, label="Core: run first"), Patch(color=ORANGE, label="Rituals: run anyway (supply and retention)"),
                   Patch(color=GRAY, label="Support: if hours allow")], frameon=False, fontsize=7.5, loc="lower right")
save(fig, "c_efficiency.png")

# 2. Distribution of 30-day verified sign-ups
s = np.load(os.path.join(D, "signups_mc.npy"))
fig, ax = plt.subplots(figsize=(6.7, 2.5))
counts, _, _ = ax.hist(s, bins=70, color=BLUE, rwidth=0.85)
top = counts.max() * 1.22
ax.set_ylim(0, top)
for x, lab in ((300, "300: Task 1 gate"), (1000, "1,000: first-version target")):
    ax.axvline(x, color=INK2, lw=1)
    ax.text(x + 15, top * 0.985, lab, color=INK, fontsize=7.5, va="top",
            bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
p10, p50, p90 = o["mc"]["signups"]
ax.text(0.99, 0.62, f"10th to 90th percentile:\n{p10:,.0f} to {p90:,.0f}\nmedian {p50:,.0f}", transform=ax.transAxes,
        ha="right", va="top", fontsize=7.5, color=INK2)
ax.set_xlabel("Verified DTU sign-ups after 30 days (50,000 simulated sprints)"); ax.set_ylabel("Simulated sprints")
ax.set_xlim(0, max(2000, np.percentile(s, 99.5)))
save(fig, "c_signups.png")

# 3. Tornado: what moves week-4 active users
t = o["tornado"]; base = o["base"]["retained"]
fig, ax = plt.subplots(figsize=(6.7, 3.3))
for i, (name, a, b) in enumerate(t):
    lo, hi = min(a, b), max(a, b); yi = len(t) - 1 - i
    ax.barh(yi, hi - lo, left=lo, color=BLUE, height=0.55)
    ax.text(lo - 4, yi, f"{lo:.0f}", va="center", ha="right", fontsize=7.2, color=INK2)
    ax.text(hi + 4, yi, f"{hi:.0f}", va="center", ha="left", fontsize=7.2, color=INK2)
ax.set_yticks(range(len(t))[::-1])
ax.set_yticklabels([n.replace("Hostel wing reps + weekly hostel tournament", "Hostel reps")
                    .replace("Society events run on UniWize", "Society events")
                    .replace("Launch-hour teaser on Instagram", "Instagram teaser") for n, _, _ in t])
ax.axvline(base, color=INK2, lw=1)
ax.text(base + 3, len(t) - 0.35, f"most likely case: {base:.0f}", fontsize=7.5, color=INK)
ax.set_xlabel("Students active in week 4, moving one input at a time from low to high")
ax.grid(axis="y", visible=False); ax.set_xlim(40, 430)
save(fig, "c_tornado.png")

# 4. Diminishing returns: add channels in priority order
curve = o.get("curve")
if curve:
    fig, ax = plt.subplots(figsize=(6.7, 2.6))
    h = [0] + [c["hours"] for c in curve]; su = [0] + [c["signups"] for c in curve]; r = [0] + [c["retained"] for c in curve]
    ax.plot(h, su, color=BLUE, lw=2, marker="o", ms=4, mec="white", mew=1.2)
    ax.plot(h, r, color=ORANGE, lw=2, marker="o", ms=4, mec="white", mew=1.2)
    ax.text(h[-1] + 4, su[-1], f"Sign-ups: {su[-1]:.0f}", va="center", fontsize=7.5, color=INK)
    ax.text(h[-1] + 4, r[-1], f"Active in week 4: {r[-1]:.0f}", va="center", fontsize=7.5, color=INK)
    ax.set_xlabel("Team person-hours over the 30 days (channels added in priority order)"); ax.set_ylabel("Students")
    ax.set_xlim(0, h[-1] * 1.22)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2, label="Verified sign-ups"),
                       Line2D([0], [0], color=ORANGE, lw=2, label="Active in week 4")], frameon=False, fontsize=7.5, loc="upper left")
    save(fig, "c_curve.png")

# 5. Calendar: when to push, Oct 2026 to Mar 2027
d = lambda s_: dt.date.fromisoformat(s_)
rows = [
    ("DTU", [("2026-10-15", "2026-11-06", BLUE, "Sprint 1"), ("2026-11-07", "2026-11-11", GRAY, "Diwali"),
             ("2026-11-12", "2026-11-20", BLUE, "Push"), ("2026-11-21", "2026-12-20", GRAY, "End-terms"),
             ("2026-12-21", "2027-01-04", GRAY, "Break"), ("2027-01-05", "2027-01-31", BLUE, "New sem"),
             ("2027-02-01", "2027-02-28", ORANGE, "Fest season"), ("2027-03-01", "2027-03-20", GRAY, "Mid-terms")]),
    ("DU", [("2026-10-18", "2026-10-25", GRAY, "Break"), ("2026-10-26", "2026-11-19", BLUE, "Champions"),
            ("2026-11-20", "2026-12-31", GRAY, "Exams + break"), ("2027-01-01", "2027-01-31", BLUE, "Launch DU"),
            ("2027-02-01", "2027-03-20", ORANGE, "Fest season"), ("2027-03-21", "2027-03-28", GRAY, "Break")]),
]
fig, ax = plt.subplots(figsize=(6.7, 1.75))
for yi, (lab, segs) in enumerate(rows[::-1]):
    for a, b, col, txt in segs:
        x0, x1 = mdates.date2num(d(a)), mdates.date2num(d(b) + dt.timedelta(days=1))
        ax.barh(yi, x1 - x0 - 0.6, left=x0, color=col, height=0.5)
        if x1 - x0 >= 1.6 * len(txt) + 3:
            ax.text((x0 + x1) / 2, yi, txt, ha="center", va="center", fontsize=6.3,
                    color="white" if col in (BLUE, ORANGE) else INK)
ax.set_yticks([0, 1]); ax.set_yticklabels([r[0] for r in rows[::-1]])
ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.set_xlim(mdates.date2num(d("2026-10-12")), mdates.date2num(d("2027-03-31")))
ax.grid(axis="y", visible=False)
for day, nm in (("2026-10-20", "Dussehra"),):
    ax.axvline(mdates.date2num(d(day)), color=INK2, lw=0.8)
    ax.text(mdates.date2num(d(day)) + 1, 1.42, nm, fontsize=6.3, color=INK2, va="center")
ax.set_ylim(-0.45, 1.6)
ax.legend(handles=[Patch(color=BLUE, label="Push"), Patch(color=ORANGE, label="Fest season"), Patch(color=GRAY, label="Low: exams, holidays")],
          frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3)
save(fig, "c_calendar.png")
print("charts ok")
