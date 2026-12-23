"""Builds UniWize_Content_Kit_v2.xlsx, the companion spreadsheet to the Task 3 v2 PDF.

Usage: python3 build_xlsx.py <out.xlsx>
Content comes from content_v2_data.py, with the PDF markup stripped.
"""
import datetime as dt
import html
import re
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from content_v2_data import (BUILD_LOG_PROMPTS, CALENDAR, DECISION_RULES, EPISODES, EXPERIMENTS, FIRST_WEEK, HOOKS,
                             JOURNEY_LOG_COLS, NUMBERS_LOG_COLS, SERIES_A, SERIES_B)

OUT = sys.argv[1] if len(sys.argv) > 1 else "UniWize_Content_Kit_v2.xlsx"
TRACKER_ROWS = 200          # formula rows pre-filled in the Tracker
FONT = "Arial"

HEAD_FILL = PatternFill("solid", fgColor="F3F2EE")
INPUT_FILL = PatternFill("solid", fgColor="FFFFFF")
CALC_FILL = PatternFill("solid", fgColor="EEF4FC")
THIN = Side(style="thin", color="DCDAD4")
HEAD_BORDER = Border(bottom=Side(style="medium", color="141414"))
WRAP_TOP = Alignment(wrap_text=True, vertical="top")


def plain(s):
    """Strip ReportLab markup and source markers from a data string."""
    s = re.sub(r'<font size="6\.6"[^>]*>\[[^\]]*\]</font>', "", str(s))
    s = s.replace("<br/>", " ")
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([.,;:)])", r"\1", s)
    s = s.replace("( ", "(")
    return s


def header(ws, cols, widths, row=1):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(name=FONT, bold=True, size=10)
        cell.fill = HEAD_FILL
        cell.border = HEAD_BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 30
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def body_font(ws, min_row, max_row, max_col):
    for r in ws.iter_rows(min_row=min_row, max_row=max_row, max_col=max_col):
        for c in r:
            c.font = Font(name=FONT, size=10, bold=c.font.bold if c.font else False)
            c.alignment = WRAP_TOP
            c.border = Border(bottom=THIN)


def add_list(ws, values, ref, prompt=None):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    dv.error = "Pick a value from the list"
    if prompt:
        dv.prompt = prompt
    ws.add_data_validation(dv)
    dv.add(ref)


wb = Workbook()

# ================================================================ Start here
ws = wb.active
ws.title = "Start here"
ws.column_dimensions["A"].width = 4
ws.column_dimensions["B"].width = 70
ws.column_dimensions["C"].width = 24
ws.column_dimensions["D"].width = 14
ws.column_dimensions["E"].width = 10
r = 1
ws.cell(row=r, column=2, value="UniWize Content Kit v2").font = Font(name=FONT, bold=True, size=16)
r += 1
ws.cell(row=r, column=2, value="Companion to UniWize_Task3_Content_Workflow_v2.pdf (12 October 2026). Upload it to Google "
        "Drive and open it with Google Sheets (File, Import, Upload), or use it in Excel.").font = Font(name=FONT, size=10,
                                                                                                      color="55534E")
ws.cell(row=r, column=2).alignment = WRAP_TOP
r += 2


def section(title):
    global r
    ws.cell(row=r, column=2, value=title).font = Font(name=FONT, bold=True, size=12, color="2A78D6")
    r += 1


def line(text, col=2, bold=False):
    global r
    c = ws.cell(row=r, column=col, value=text)
    c.font = Font(name=FONT, size=10, bold=bold)
    c.alignment = WRAP_TOP
    r += 1
    return c


section("The weekly loop")
for n, t in enumerate([
    "Monday: plan the week's rows in Tracker (status Idea, then Scripted) and post DTU This Week.",
    "Daily: record the Build Log and add one row to Journey Log. Move each post's status as work happens.",
    "48 hours after each post: fill reach, views, skip rate, sends, saves, follows, link taps and sign-ups in Tracker.",
    "Seven days after each post: fill activated sign-ups from the hub sheets.",
    "Sunday: Scorecard fills itself from Tracker. Apply the decision rules below and set keep, fix or drop.",
    "1st of each month: one row in Numbers Log and the month's rows in Channels.",
], 1):
    ws.cell(row=r, column=1, value=n).font = Font(name=FONT, size=10, bold=True)
    ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    line(t)
r += 1

section("The tabs")
for name, desc in [
    ("Tracker", "Every post from idea to results. Blue columns are formulas; leave them alone."),
    ("Scorecard", "Weekly totals and rates, calculated from Tracker."),
    ("Channels", "Activated sign-ups per team hour for content against on-ground channels (PDF section 6.3)."),
    ("Episodes", "Riyo's 25 episodes with the viewer question, hook, capture list, plan B and call to action."),
    ("Journey Log", "One line a day: what happened, one number, the clip link. Episode material."),
    ("Numbers Log", "One row a month. Feeds UniWize in Numbers, Ep 24 and sponsor decks."),
    ("Experiments", "The four tests (H1 to H4) with pass marks agreed in advance."),
    ("Hook bank", "Thirty openings to test with Trial Reels."),
    ("Calendar", "October 2026 to February 2027."),
    ("Consent log", "Who agreed to appear, and take-down requests. Keep this tab private."),
]:
    ws.cell(row=r, column=1, value="•").font = Font(name=FONT, size=10)
    ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    c = line(name + ": " + desc)
r += 1

section("Decision rules")
for t in DECISION_RULES:
    ws.cell(row=r, column=1, value="•").font = Font(name=FONT, size=10)
    ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    line(plain(t))
r += 1

section("The first week after Wednesday")
for i, h in enumerate(["Step", "Owner", "Time", "Done?"], 2):
    c = ws.cell(row=r, column=i, value=h)
    c.font = Font(name=FONT, bold=True, size=10)
    c.fill = HEAD_FILL
    c.border = HEAD_BORDER
first_week_top = r + 1
r += 1
for step, owner, time in FIRST_WEEK[1:]:
    for i, v in enumerate([plain(step), owner, time], 2):
        c = ws.cell(row=r, column=i, value=v)
        c.font = Font(name=FONT, size=10)
        c.alignment = WRAP_TOP
        c.border = Border(bottom=THIN)
    ws.cell(row=r, column=5).border = Border(bottom=THIN)
    r += 1
add_list(ws, ["Yes", "No"], f"E{first_week_top}:E{r - 1}")
r += 1

section("Build Log prompts for quiet days")
for t in BUILD_LOG_PROMPTS:
    ws.cell(row=r, column=1, value="•").font = Font(name=FONT, size=10)
    ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    line(t)

# ================================================================ Tracker
ws = wb.create_sheet("Tracker")
TCOLS = [
    ("ID", 9), ("Planned date", 12), ("Week of (Mon)", 12), ("Track", 15), ("Series", 18), ("Topic", 30),
    ("Hook (first 3 seconds)", 38), ("Hub", 12), ("Format", 12), ("Owner", 12), ("Faces", 14), ("Status", 11),
    ("Posted date", 12), ("Platforms", 16), ("Collab co-authors", 18), ("Source code", 12), ("Pre-filled link", 22),
    ("Consent done", 11), ("Disclosure label needed", 12), ("Team hours", 8), ("Reach", 9), ("Views", 9),
    ("Skip rate (%)", 9), ("Avg watch (s)", 9), ("Sends", 8), ("Saves", 8), ("Follows", 8), ("Profile visits", 9),
    ("Link taps", 8), ("Sign-ups", 8), ("Activated in 7 days", 10), ("Sends per 1K reach", 10),
    ("Saves per 1K reach", 10), ("Follows per 1K reach", 10), ("Sign-ups per 1K reach", 10),
    ("Activated per team hour", 10), ("Keep, fix or drop", 11), ("Notes", 30),
]
header(ws, [c for c, _ in TCOLS], [w for _, w in TCOLS])
ws.freeze_panes = "D2"
col = {name: get_column_letter(i) for i, (name, _) in enumerate(TCOLS, 1)}

D = dt.date
planned = [
    # (id, date, track, series, topic, hook, hub, format, platforms, source code, notes)
    # Launch week follows Task 2 v2's launch hour: the account goes public on Fri 23 Oct at 5 pm, Game Night at 6.
    ("EP01", D(2026, 10, 23), "Building UniWize", "Building UniWize", "Ep 1: founders and core team intro",
     "About 3,800 new students join DTU every year...", "All", "Reel", "IG, Shorts, LinkedIn", "IG-Ep01",
     "First public post at the 5 pm launch hour (Task 2 v2). Script in the PDF."),
    ("GN01", D(2026, 10, 24), "Campus feed", "Need 2 More", "Game Night #1 highlight reel",
     "Friday's first UniWize Game Night: [N] players, most of them strangers", "Community", "Reel", "IG, Shorts", "IG-GN01",
     "Film Game Night at 6 pm on 23 Oct"),
    ("DTW01", D(2026, 10, 26), "Campus feed", "DTU This Week", "DTU This Week #1 (first Monday card)",
     "[N] things happening at DTU this week", "Events", "Carousel", "IG, WA Channel", "IG-DTW01", ""),
    ("SQ01", D(2026, 10, 27), "Campus feed", "Street Questions", "Street Questions #1: what's missing at DTU?",
     "What's one thing DTU should have but doesn't?", "All", "Reel", "IG, Shorts", "IG-SQ01", "Script in the PDF"),
    ("EP02", D(2026, 10, 28), "Building UniWize", "Building UniWize", "Ep 2: why start with creators?",
     "We modelled campus influencer ads...", "Creators", "Reel", "IG, Shorts, LinkedIn", "IG-Ep02", ""),
    ("FC01", D(2026, 10, 29), "Campus feed", "Creator Spotlight", "Founding Creators open call (Task 4)",
     "We're looking for 20 Founding Creators at DTU", "Creators", "Reel", "IG, Shorts", "IG-FC01",
     "Task 4 target: 20 creators by 31 Oct"),
    ("POV01", D(2026, 10, 30), "Campus feed", "Campus POV", "POV: the football group is one short",
     "POV: your football group has 9 people and you need 10", "Community", "Reel", "IG, Shorts", "IG-POV01",
     "Ends with this week's Game Night callout"),
    ("DTW02", D(2026, 11, 2), "Campus feed", "DTU This Week", "DTU This Week #2",
     "[N] things happening at DTU this week", "Events", "Carousel", "IG, WA Channel", "IG-DTW02", ""),
    ("SQ02", D(2026, 11, 3), "Campus feed", "Street Questions", "Street Questions #2: what nobody told first-years",
     "First-years: what did nobody tell you about DTU?", "All", "Reel", "IG, Shorts", "IG-SQ02", ""),
    ("EP03", D(2026, 11, 4), "Building UniWize", "Building UniWize", "Ep 3: are there enough good creators?",
     "We messaged [N] DTU creators. Here's what one reel costs.", "Creators", "Reel", "IG, Shorts, LinkedIn", "IG-Ep03", ""),
    ("CS01", D(2026, 11, 5), "Campus feed", "Creator Spotlight", "Creator Spotlight #1 (a first trial reel)",
     "This 2nd-year edits better than most agencies. Watch.", "Creators", "Reel", "IG, Shorts", "IG-CS01",
     "Collab with the creator"),
    ("DIW01", D(2026, 11, 6), "Campus feed", "Need 2 More", "Diwali: who's staying back at the hostels?",
     "Staying back for Diwali? [N] people want a game on Sunday night.", "Community", "Reel", "IG, Shorts", "IG-DIW01",
     "Diwali is Sun 8 Nov"),
]
for i in range(2, TRACKER_ROWS + 2):
    rr = str(i)
    ws[col["Week of (Mon)"] + rr] = (f'=IF({col["Posted date"]}{rr}<>"",{col["Posted date"]}{rr}-WEEKDAY({col["Posted date"]}{rr},3),'
                                     f'IF({col["Planned date"]}{rr}="","",{col["Planned date"]}{rr}-WEEKDAY({col["Planned date"]}{rr},3)))')
    reach = col["Reach"] + rr
    for out, src in [("Sends per 1K reach", "Sends"), ("Saves per 1K reach", "Saves"), ("Follows per 1K reach", "Follows"),
                     ("Sign-ups per 1K reach", "Sign-ups")]:
        ws[col[out] + rr] = f'=IF(N({reach})=0,"",N({col[src]}{rr})/{reach}*1000)'
    hours = col["Team hours"] + rr
    ws[col["Activated per team hour"] + rr] = f'=IF(N({hours})=0,"",N({col["Activated in 7 days"]}{rr})/{hours})'
for j, p in enumerate(planned, 2):
    pid, date, track, series, topic, hook, hub, fmt, platforms, code, notes = p
    vals = {"ID": pid, "Planned date": date, "Track": track, "Series": series, "Topic": topic, "Hook (first 3 seconds)": hook,
            "Hub": hub, "Format": fmt, "Status": "Idea", "Platforms": platforms, "Source code": code, "Notes": notes}
    for k, v in vals.items():
        ws[col[k] + str(j)] = v
body_font(ws, 2, TRACKER_ROWS + 1, len(TCOLS))
for i in range(2, TRACKER_ROWS + 2):
    rr = str(i)
    for k in ("Planned date", "Week of (Mon)", "Posted date"):
        ws[col[k] + rr].number_format = "d mmm yy"
    for k in ("Sends per 1K reach", "Saves per 1K reach", "Follows per 1K reach", "Sign-ups per 1K reach",
              "Activated per team hour"):
        ws[col[k] + rr].number_format = "0.0"
    for k in ("Week of (Mon)", "Sends per 1K reach", "Saves per 1K reach", "Follows per 1K reach", "Sign-ups per 1K reach",
              "Activated per team hour"):
        ws[col[k] + rr].fill = CALC_FILL
last = TRACKER_ROWS + 1
series_names = [s[0] for s in SERIES_B] + [s[0] for s in SERIES_A] + ["Other"]
add_list(ws, ["Campus feed", "Building UniWize"], f"{col['Track']}2:{col['Track']}{last}")
add_list(ws, series_names, f"{col['Series']}2:{col['Series']}{last}")
add_list(ws, ["All", "Creators", "Sponsors", "Events", "Community", "Product"], f"{col['Hub']}2:{col['Hub']}{last}")
add_list(ws, ["Reel", "Carousel", "Story", "Short", "LinkedIn post", "Channel post", "Long video"],
         f"{col['Format']}2:{col['Format']}{last}")
add_list(ws, ["Idea", "Scripted", "Shot", "Edited", "Approved", "Posted", "Reviewed"], f"{col['Status']}2:{col['Status']}{last}")
add_list(ws, ["Yes", "No", "Not needed"], f"{col['Consent done']}2:{col['Consent done']}{last}")
add_list(ws, ["Yes", "No"], f"{col['Disclosure label needed']}2:{col['Disclosure label needed']}{last}")
add_list(ws, ["Keep", "Fix", "Drop"], f"{col['Keep, fix or drop']}2:{col['Keep, fix or drop']}{last}")
status_ref = f"{col['Status']}2:{col['Status']}{last}"
ws.conditional_formatting.add(status_ref, CellIsRule(operator="equal", formula=['"Posted"'],
                                                     fill=PatternFill("solid", fgColor="E3F4E6")))
ws.conditional_formatting.add(status_ref, CellIsRule(operator="equal", formula=['"Reviewed"'],
                                                     fill=PatternFill("solid", fgColor="DCEBFA")))
ws[col["Source code"] + "1"].comment = Comment(
    "Use the same code as the answer in the sign-up form's pre-filled link, e.g. IG-Ep04 or WA-Week43.", "UniWize")
ws[col["Skip rate (%)"] + "1"].comment = Comment("From Instagram Insights: share of viewers who skipped in the first "
                                                 "3 seconds. Type 35 for 35%.", "UniWize")
ws[col["Team hours"] + "1"].comment = Comment("Total person-hours spent on this post: script, shoot, edit, posting.",
                                              "UniWize")

# ================================================================ Scorecard
ws = wb.create_sheet("Scorecard")
SC = [("Week of (Mon)", 13), ("Posts planned", 9), ("Posts shipped", 9), ("Reach", 10), ("Sends", 9),
      ("Sends per 1K reach", 10), ("Follows", 9), ("Follows per 1K reach", 10), ("Sign-ups", 9), ("Activated", 9),
      ("Team hours", 9), ("Activated per team hour", 10), ("Decisions this week", 44)]
header(ws, [c for c, _ in SC], [w for _, w in SC])
tr = f"Tracker!${col['Week of (Mon)']}$2:${col['Week of (Mon)']}${last}"


def trng(name):
    return f"Tracker!${col[name]}$2:${col[name]}${last}"


start = D(2026, 10, 19)
for k in range(30):
    rr = k + 2
    ws.cell(row=rr, column=1, value=start + dt.timedelta(weeks=k)).number_format = "d mmm yy"
    ws.cell(row=rr, column=2, value=f"=COUNTIFS({tr},$A{rr})")
    ws.cell(row=rr, column=3, value=f'=COUNTIFS({tr},$A{rr},{trng("Status")},"Posted")+COUNTIFS({tr},$A{rr},{trng("Status")},"Reviewed")')
    ws.cell(row=rr, column=4, value=f"=SUMIFS({trng('Reach')},{tr},$A{rr})")
    ws.cell(row=rr, column=5, value=f"=SUMIFS({trng('Sends')},{tr},$A{rr})")
    ws.cell(row=rr, column=6, value=f'=IF(D{rr}=0,"",E{rr}/D{rr}*1000)')
    ws.cell(row=rr, column=7, value=f"=SUMIFS({trng('Follows')},{tr},$A{rr})")
    ws.cell(row=rr, column=8, value=f'=IF(D{rr}=0,"",G{rr}/D{rr}*1000)')
    ws.cell(row=rr, column=9, value=f"=SUMIFS({trng('Sign-ups')},{tr},$A{rr})")
    ws.cell(row=rr, column=10, value=f"=SUMIFS({trng('Activated in 7 days')},{tr},$A{rr})")
    ws.cell(row=rr, column=11, value=f"=SUMIFS({trng('Team hours')},{tr},$A{rr})")
    ws.cell(row=rr, column=12, value=f'=IF(K{rr}=0,"",J{rr}/K{rr})')
body_font(ws, 2, 31, len(SC))
for rr in range(2, 32):
    ws.cell(row=rr, column=1).number_format = "d mmm yy"
    for c in range(2, 13):
        ws.cell(row=rr, column=c).fill = CALC_FILL
    for c in (6, 8, 12):
        ws.cell(row=rr, column=c).number_format = "0.0"

# ================================================================ Channels
ws = wb.create_sheet("Channels")
CH = [("Month", 11), ("Channel", 34), ("Team hours", 10), ("Activated sign-ups", 11), ("Activated per team hour", 11),
      ("Notes", 44)]
header(ws, [c for c, _ in CH], [w for _, w in CH])
channels = ["Content (Instagram, Shorts, LinkedIn)", "Canteen table or stall (Task 2)", "Ambassadors and gatekeepers",
            "WhatsApp groups through admins", "Events and Game Night"]
for k in range(60):
    rr = k + 2
    ws.cell(row=rr, column=5, value=f'=IF(N(C{rr})=0,"",N(D{rr})/C{rr})')
for k, chn in enumerate(channels):
    ws.cell(row=k + 2, column=1, value=D(2026, 11, 1))
    ws.cell(row=k + 2, column=2, value=chn)
body_font(ws, 2, 61, len(CH))
for rr in range(2, 62):
    ws.cell(row=rr, column=1).number_format = "mmm yyyy"
    ws.cell(row=rr, column=5).number_format = "0.0"
    ws.cell(row=rr, column=5).fill = CALC_FILL
ws["B1"].comment = Comment("Section 6.3 of the PDF: compare channels on activated sign-ups per team hour, then move "
                           "hours to what works.", "UniWize")

# ================================================================ Episodes
ws = wb.create_sheet("Episodes")
EC = [("Ep", 5), ("Season", 18), ("Riyo's plan", 28), ("Viewer's question", 30), ("Hook", 44), ("Capture now", 44),
      ("If it flops, the episode becomes", 34), ("Call to action", 24), ("Status", 11), ("Target date", 12),
      ("Posted date", 12), ("Link", 22), ("Notes", 30)]
header(ws, [c for c, _ in EC], [w for _, w in EC])
season_names = {1: "1. Creators Hub", 2: "2. Sponsors Hub", 3: "3. Events Hub", 4: "4. Community Hub"}
for k, e in enumerate(EPISODES):
    rr = k + 2
    q = plain(e["q"]) + ((" " + plain(e["qnote"])) if e.get("qnote") else "")
    vals = [int(e["ep"]), season_names[e["season"]], plain(e["plan"]), q, plain(e["hook"]), plain(e["capture"]),
            plain(e["flop"]), plain(e["cta"]), "Idea"]
    for c, v in enumerate(vals, 1):
        ws.cell(row=rr, column=c, value=v)
body_font(ws, 2, len(EPISODES) + 1, len(EC))
for rr in range(2, len(EPISODES) + 2):
    ws.cell(row=rr, column=10).number_format = "d mmm yy"
    ws.cell(row=rr, column=11).number_format = "d mmm yy"
add_list(ws, ["Idea", "Scripted", "Shot", "Edited", "Approved", "Posted", "Reviewed", "Skipped"],
         f"I2:I{len(EPISODES) + 1}")

# ================================================================ Journey Log
ws = wb.create_sheet("Journey Log")
widths = {"Date": 12, "Who": 12, "What happened (one line)": 50, "One number": 14, "Good, bad or weird": 12,
          "Clip link": 26, "Possible episode": 14, "Private? (Y/N)": 10}
header(ws, JOURNEY_LOG_COLS, [widths.get(c, 14) for c in JOURNEY_LOG_COLS])
body_font(ws, 2, 400, len(JOURNEY_LOG_COLS))
for rr in range(2, 401):
    ws.cell(row=rr, column=1).number_format = "d mmm yy"
add_list(ws, ["Good", "Bad", "Weird"], "E2:E400")
add_list(ws, ["Y", "N"], "H2:H400")

# ================================================================ Numbers Log
ws = wb.create_sheet("Numbers Log")
header(ws, NUMBERS_LOG_COLS, [11] + [12] * (len(NUMBERS_LOG_COLS) - 2) + [36])
months = [D(2026, 10, 1), D(2026, 11, 1), D(2026, 12, 1), D(2027, 1, 1), D(2027, 2, 1), D(2027, 3, 1), D(2027, 4, 1)]
for k, m in enumerate(months):
    ws.cell(row=k + 2, column=1, value=m)
body_font(ws, 2, len(months) + 1, len(NUMBERS_LOG_COLS))
for rr in range(2, len(months) + 2):
    ws.cell(row=rr, column=1).number_format = "mmm yyyy"
ws["A1"].comment = Comment("Fill on the 1st of each month. October is the baseline.", "UniWize")

# ================================================================ Experiments
ws = wb.create_sheet("Experiments")
XC = [("#", 5), ("Hypothesis", 40), ("Test", 28), ("Pass if", 20), ("What we do with the answer", 36), ("Start", 11),
      ("End", 11), ("Result (numbers)", 24), ("Passed?", 9), ("Decision taken", 30)]
header(ws, [c for c, _ in XC], [w for _, w in XC])
for k, row in enumerate(EXPERIMENTS[1:]):
    for c, v in enumerate(row, 1):
        ws.cell(row=k + 2, column=c, value=plain(v))
body_font(ws, 2, len(EXPERIMENTS), len(XC))
for rr in range(2, len(EXPERIMENTS) + 1):
    ws.cell(row=rr, column=6).number_format = "d mmm yy"
    ws.cell(row=rr, column=7).number_format = "d mmm yy"
add_list(ws, ["Yes", "No", "Unclear"], f"I2:I{len(EXPERIMENTS)}")

# ================================================================ Hook bank
ws = wb.create_sheet("Hook bank")
HC = [("Series", 18), ("Hook", 56), ("Tested on", 11), ("Skip rate, version A (%)", 11), ("Skip rate, version B (%)", 11),
      ("Winner", 10), ("Notes", 30)]
header(ws, [c for c, _ in HC], [w for _, w in HC])
for k, (sr, hk) in enumerate(HOOKS):
    ws.cell(row=k + 2, column=1, value=sr)
    ws.cell(row=k + 2, column=2, value=hk)
body_font(ws, 2, len(HOOKS) + 41, len(HC))
for rr in range(2, len(HOOKS) + 42):
    ws.cell(row=rr, column=3).number_format = "d mmm yy"
add_list(ws, ["A", "B"], f"F2:F{len(HOOKS) + 41}")
ws["B1"].comment = Comment("Every number in a hook must be true on the day we post it.", "UniWize")

# ================================================================ Calendar
ws = wb.create_sheet("Calendar")
header(ws, CALENDAR[0], [16, 60, 14, 44])
for k, row in enumerate(CALENDAR[1:]):
    for c, v in enumerate(row, 1):
        ws.cell(row=k + 2, column=c, value=plain(v))
body_font(ws, 2, len(CALENDAR), 4)

# ================================================================ Consent log
ws = wb.create_sheet("Consent log")
CC = [("Date", 11), ("Name", 20), ("Contact (phone or email)", 22), ("Instagram handle", 16), ("Appears in (post ID)", 14),
      ("18 or over?", 9), ("Parent's OK if under 18", 11), ("Consent form response (link)", 26),
      ("Take-down requested", 12), ("Take-down done", 12), ("Notes", 30)]
header(ws, [c for c, _ in CC], [w for _, w in CC])
body_font(ws, 2, 300, len(CC))
for rr in range(2, 301):
    for c in (1, 9, 10):
        ws.cell(row=rr, column=c).number_format = "d mmm yy"
add_list(ws, ["Yes", "No"], "F2:F300")
add_list(ws, ["Yes", "No", "Not needed"], "G2:G300")
ws["A1"].comment = Comment("Private: share this tab only with the content lead and the producer-editor. Take-downs "
                           "within 24 hours of a request. Under-18s appear only with a parent's OK.", "UniWize")

for sheet in wb.worksheets:
    sheet.sheet_view.zoomScale = 100
wb.properties.title = "UniWize Content Kit v2"
wb.properties.creator = "UniWize team"
wb.save(OUT)
print("wrote", OUT)
