"""Builds UniWize Task 3 v2 (content workflow) as a PDF with ReportLab.

Usage: python3 build_pdf.py <out.pdf> <fonts_dir>
fonts_dir holds Inter converted to TrueType (see otf2ttf.py); Helvetica is used if they are missing.
"""
import os
import sys

from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Frame, KeepTogether, NextPageTemplate, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

from content_v2_data import *  # noqa: F401,F403

OUT = sys.argv[1] if len(sys.argv) > 1 else "UniWize_Task3_Content_Workflow_v2.pdf"
FONTS = sys.argv[2] if len(sys.argv) > 2 else "fonts"

# ---------------------------------------------------------------- fonts
try:
    for name, file in [("Body", "Inter-Regular"), ("Body-It", "Inter-Italic"), ("Body-Md", "Inter-Medium"),
                       ("Body-Sb", "Inter-SemiBold"), ("Body-Bd", "Inter-Bold"), ("Disp-Bd", "InterDisplay-Bold"),
                       ("Disp-Sb", "InterDisplay-SemiBold")]:
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, file + ".ttf")))
    pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bd", italic="Body-It", boldItalic="Body-Bd")
    F, FI, FM, FSB, FB, FD = "Body", "Body-It", "Body-Md", "Body-Sb", "Body-Bd", "Disp-Bd"
except Exception:  # fall back to built-in fonts
    F, FI, FM, FSB, FB, FD = "Helvetica", "Helvetica-Oblique", "Helvetica", "Helvetica-Bold", "Helvetica-Bold", "Helvetica-Bold"

# ---------------------------------------------------------------- palette and styles
INK = colors.HexColor("#141414")
INK2 = colors.HexColor("#55534e")
MUTE = colors.HexColor("#8a8780")
ACCENT = colors.HexColor(ACC)
ACC_BG = colors.HexColor("#eef4fc")
RULE = colors.HexColor("#dcdad4")
HEAD_BG = colors.HexColor("#f3f2ee")
AMBER_BG = colors.HexColor("#fff7e6")
AMBER = colors.HexColor("#9a6700")

PW, PH = A4
LW, LH = landscape(A4)
ML = MR = 18 * mm
CW = PW - ML - MR            # portrait content width
LML = LMR = 14 * mm
LCW = LW - LML - LMR         # landscape content width

EYEBROW = ParagraphStyle("eyebrow", fontName=FSB, fontSize=8, leading=10, textColor=ACCENT, spaceAfter=4)
H1 = ParagraphStyle("h1", fontName=FD, fontSize=24, leading=28, textColor=INK, spaceAfter=6)
SUB = ParagraphStyle("sub", fontName=F, fontSize=9.4, leading=13.4, textColor=INK2, spaceAfter=10)
H2 = ParagraphStyle("h2", fontName=FB, fontSize=14, leading=18, textColor=INK, spaceBefore=4, spaceAfter=6)
H3 = ParagraphStyle("h3", fontName=FSB, fontSize=10.4, leading=13.5, textColor=INK, spaceBefore=7, spaceAfter=4)
B = ParagraphStyle("b", fontName=F, fontSize=9, leading=13, textColor=INK, spaceAfter=5, alignment=TA_LEFT)
BS = ParagraphStyle("bs", parent=B, fontSize=8.2, leading=11.4, textColor=INK2)
BUL = ParagraphStyle("bul", parent=B, leftIndent=13, bulletIndent=2, spaceAfter=3, bulletFontSize=9)
NUM = ParagraphStyle("num", parent=B, leftIndent=15, bulletIndent=1, spaceAfter=3.5, bulletFontName=FSB, bulletFontSize=9)
TC = ParagraphStyle("tc", fontName=F, fontSize=7.9, leading=10.3, textColor=INK)
TCS = ParagraphStyle("tcs", parent=TC, fontSize=7.5, leading=9.7)
TH = ParagraphStyle("th", parent=TC, fontName=FSB, textColor=INK)
TG = ParagraphStyle("tg", parent=TC, fontName=FSB, textColor=ACCENT, fontSize=8)
BOX = ParagraphStyle("box", parent=B, fontSize=8.8, leading=12.6, spaceAfter=0)
SRC = ParagraphStyle("src", parent=B, fontSize=7.1, leading=8.9, textColor=INK2, leftIndent=16, bulletIndent=0,
                     spaceAfter=0.8, bulletFontSize=7.1, bulletFontName=FM)


def P(t, st=B):
    return Paragraph(t, st)


def bullets(items, st=BUL):
    return [Paragraph(i, st, bulletText="•") for i in items]


def numbered(items, st=NUM):
    return [Paragraph(i, st, bulletText=f"{n}.") for n, i in enumerate(items, 1)]


def table(rows, widths, head=True, style=TC, hstyle=TH, groups=(), zebra=False, pad=3.2):
    """rows: list of lists of str. groups: row indexes rendered as full-width group labels."""
    data = []
    for i, r in enumerate(rows):
        if i in groups:
            data.append([Paragraph(r[0], TG)] + [""] * (len(widths) - 1))
        else:
            st = hstyle if (head and i == 0) else style
            data.append([c if not isinstance(c, str) else Paragraph(c, st) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), pad), ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE)]
    if head:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), HEAD_BG), ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK)]
    for g in groups:
        cmds += [("SPAN", (0, g), (-1, g)), ("TOPPADDING", (0, g), (-1, g), 6), ("LINEBELOW", (0, g), (-1, g), 0.6, ACCENT)]
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0 and i not in groups:
                cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#fafaf8")))
    t.setStyle(TableStyle(cmds))
    return t


def callout(text, width=None, bg=ACC_BG, bar=ACCENT):
    t = Table([[Paragraph(text, BOX)]], colWidths=[width or CW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 6.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t


def two_col(left, right, gap=6 * mm, width=None):
    w = (width or CW)
    cw = (w - gap) / 2
    t = Table([[left, "", right]], colWidths=[cw, gap, cw])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def flow_diagram(width):
    """Capture -> Log -> Plan -> Make -> Check -> Ship -> Learn, with Learn looping back to Plan and Archive below."""
    labels = ["Capture", "Log", "Plan", "Make", "Check", "Ship and\nspread", "Learn"]
    subs = ["daily", "daily", "Monday", "Tue-Thu", "24 h max", "per plan", "Sunday"]
    n = len(labels)
    gap = 5.2 * mm
    bw = (width - gap * (n - 1)) / n
    bh = 15.5 * mm
    h = 37 * mm
    top = h - 2 * mm
    d = Drawing(width, h)
    y0 = top - bh
    for i, (lab, sub) in enumerate(zip(labels, subs)):
        x = i * (bw + gap)
        fill = ACC_BG if i in (2, 6) else colors.white
        d.add(Rect(x, y0, bw, bh, rx=2.2 * mm, ry=2.2 * mm, fillColor=fill, strokeColor=ACCENT, strokeWidth=0.9))
        lines = lab.split("\n")
        base = y0 + bh / 2 + (2.0 * mm if len(lines) == 1 else 3.6 * mm)
        for j, ln in enumerate(lines):
            d.add(String(x + bw / 2, base - j * 3.3 * mm, ln, fontName=FSB, fontSize=8.2, fillColor=INK, textAnchor="middle"))
        d.add(String(x + bw / 2, y0 + 2.6 * mm, sub, fontName=F, fontSize=6.6, fillColor=INK2, textAnchor="middle"))
        if i < n - 1:
            ax0, ax1, ay = x + bw + 0.8 * mm, x + bw + gap - 0.8 * mm, y0 + bh / 2
            d.add(Line(ax0, ay, ax1 - 1.2 * mm, ay, strokeColor=INK2, strokeWidth=0.8))
            d.add(Polygon([ax1, ay, ax1 - 1.6 * mm, ay + 1.0 * mm, ax1 - 1.6 * mm, ay - 1.0 * mm], fillColor=INK2,
                          strokeColor=INK2, strokeWidth=0.1))
    # loop: Learn -> Plan
    lx = 6 * (bw + gap) + bw / 2
    px = 2 * (bw + gap) + bw / 2
    ly = y0 - 5.5 * mm
    d.add(Line(lx, y0, lx, ly, strokeColor=ACCENT, strokeWidth=0.9))
    d.add(Line(lx, ly, px, ly, strokeColor=ACCENT, strokeWidth=0.9))
    d.add(Line(px, ly, px, y0 - 1.6 * mm, strokeColor=ACCENT, strokeWidth=0.9))
    d.add(Polygon([px, y0, px - 1.0 * mm, y0 - 1.7 * mm, px + 1.0 * mm, y0 - 1.7 * mm], fillColor=ACCENT,
                  strokeColor=ACCENT, strokeWidth=0.1))
    d.add(String((lx + px) / 2, ly - 3.4 * mm, "Sunday's scorecard sets Monday's plan", fontName=FM, fontSize=7,
                 fillColor=ACCENT, textAnchor="middle"))
    # archive band
    d.add(Rect(0, 0, width, 6.2 * mm, rx=1.5 * mm, ry=1.5 * mm, fillColor=HEAD_BG, strokeColor=RULE, strokeWidth=0.6))
    d.add(String(width / 2, 2.0 * mm, "Archive, monthly: final exports, selects, numbers and consent go to Drive; raw footage is purged",
                 fontName=F, fontSize=7, fillColor=INK2, textAnchor="middle"))
    return d


# ---------------------------------------------------------------- page furniture
FOOT = "UniWize · Content Engine v2 (Task 3) · October 2026"


def on_page(c, d):
    c.saveState()
    w, h = c._pagesize
    lm = ML if w < h else LML
    c.setFont(F, 7)
    c.setFillColor(MUTE)
    c.drawString(lm, 9.5 * mm, FOOT)
    c.drawRightString(w - lm, 9.5 * mm, f"Page {d.page}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.4)
    c.line(lm, 13 * mm, w - lm, 13 * mm)
    c.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        super().__init__(fn, pagesize=A4, title="UniWize Content Engine v2", author="UniWize team",
                         subject="Task 3: reels, content distribution and documenting the startup journey", **kw)
        portrait = Frame(ML, 17 * mm, CW, PH - 17 * mm - 15 * mm, id="p", leftPadding=0, rightPadding=0, topPadding=0,
                         bottomPadding=0)
        land = Frame(LML, 17 * mm, LCW, LH - 17 * mm - 13 * mm, id="l", leftPadding=0, rightPadding=0, topPadding=0,
                     bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="portrait", frames=[portrait], pagesize=A4, onPage=on_page),
                               PageTemplate(id="landscape", frames=[land], pagesize=landscape(A4), onPage=on_page)])


s = []

# ================================================================ summary
s += [P("TASK 3 · DEEPER VERSION · 12 OCTOBER 2026", EYEBROW),
      P("UniWize Content Engine, v2", H1),
      P("The workflow for our reels, content distribution and documenting the startup journey. It builds on Riyo's 25-video "
        "journey plan, Aditya's notes, the team proposal and our first version, and adds 2025-26 platform research. "
        "Numbers in brackets point to the sources in Appendix B; anything we could not verify is marked "
        f"{A}. Prepared for the team discussion on Wednesday 14 October.", SUB),
      P("The answer on one page", H2),
      P("Content does three jobs for UniWize. One weekly workflow can do all three if we design for it from the start."),
      table(OUTPUTS, [CW * 0.2, CW * 0.31, CW * 0.25, CW * 0.24]),
      Spacer(1, 5),
      P("Eight moves that make it work", H3)]
s += numbered(MOVES)
s += [Spacer(1, 3), callout(FIXED_FROM_V1), Spacer(1, 7),
      P("<b>In this pack:</b> this PDF and UniWize_Content_Kit_v2.xlsx, the companion spreadsheet with the tracker and its "
        "scorecard formulas, all 25 episodes, the Journey and Numbers logs, the hook bank, the calendar and a consent log "
        "(import it into Google Sheets with File, Import, Upload). For Wednesday, read section 12; to get started, section 13.",
        BS),
      PageBreak()]

# ================================================================ 1. research
s += [P("1. What the research says, and what we do about it", H2),
      P("We checked platform announcements and 2025-26 benchmark studies instead of leaning on old rules of thumb. Each row "
        "is a finding with its source, and the change it makes to our workflow.")]
rows = [["Finding", "What we do"]]
groups = []
for g, items in RESEARCH:
    groups.append(len(rows))
    rows.append([g, ""])
    rows += [[f, w] for f, w in items]
s += [table(rows, [CW * 0.6, CW * 0.4], groups=groups, pad=3.0), Spacer(1, 8), CondPageBreak(95 * mm)]

# ================================================================ 2. engine
s += [P("2. How the engine runs", H2),
      P("2.1 The workflow at a glance", H3),
      flow_diagram(CW), Spacer(1, 6),
      table(WORKFLOW, [CW * 0.14, CW * 0.37, CW * 0.17, CW * 0.14, CW * 0.18]),
      Spacer(1, 4), CondPageBreak(45 * mm),
      P("2.2 The content map: twelve recurring series", H3),
      P("Recurring series beat one-off ideas: the team knows what to make each week, and followers know what to expect. Each "
        "series has a hub and a job in the funnel. The map merges the team proposal's five pillars, Aditya's ideas and v1.")]
srows = [["Series", "Hub", "Format and length", "Cadence", "Job", "Example hook", "Comes from"]]
sgroups = [1]
srows.append(["Campus feed: brings users", "", "", "", "", "", ""])
srows += [[f"<b>{r[0]}</b>"] + r[1:] for r in SERIES_B]
sgroups.append(len(srows))
srows.append(["Building UniWize: builds trust", "", "", "", "", "", ""])
srows += [[f"<b>{r[0]}</b>"] + r[1:] for r in SERIES_A]
s += [table(srows, [CW * 0.14, CW * 0.11, CW * 0.18, CW * 0.11, CW * 0.1, CW * 0.2, CW * 0.16], groups=sgroups,
            style=TCS, pad=2.6)]
s += [CondPageBreak(70 * mm), P("2.3 The default week on the feed", H3),
      table(WEEK_FEED, [CW * 0.1, CW * 0.4, CW * 0.5]),
      Spacer(1, 3),
      P(f"Every day: 2-4 Stories (Build Log, polls, reposts of tags). Posting time: start with 6-9 pm and then follow Insights' "
        f"most-active hours ({A}).", BS),
      NextPageTemplate("landscape"), PageBreak()]

# ================================================================ 3. episodes (landscape)
s += [P("3. Building UniWize: the 25-episode series, v2", H2),
      P("Riyo's plan follows our build order, which is the right spine. Viewers, though, follow questions and stakes, not "
        "progress. So every episode keeps Riyo's milestone and adds four things: the question a viewer wants answered (with the "
        "hook that opens the episode), what we must film before the moment passes, what the episode becomes if the experiment "
        "fails, and one call to action. Numbers in [brackets] are filled in with real figures when we film; we never invent them."),
      table(SEASONS, [LCW * 0.15, LCW * 0.08, LCW * 0.3, LCW * 0.47]),
      Spacer(1, 3),
      P("Dates follow real launches, not the calendar. If the team takes the Task 1 and Task 2 advice to launch Community and "
        "Events first, swap the seasons; each one stands alone.", BS),
      Spacer(1, 2)]
erows = [["Ep", "Riyo's plan", "Viewer's question, and the hook on screen", "Capture now, before the moment passes",
          "If it flops, the episode becomes", "Call to action"]]
egroups = []
season_names = {1: "Season 1: Creators Hub", 2: "Season 2: Sponsors Hub", 3: "Season 3: Events Hub", 4: "Season 4: Community Hub"}
cur = None
for e in EPISODES:
    if e["season"] != cur:
        cur = e["season"]
        egroups.append(len(erows))
        erows.append([season_names[cur], "", "", "", "", ""])
    plan = e["plan"] if e["ep"] != "6" else f"<i>{e['plan']}</i>"
    erows.append([f"<b>{e['ep']}</b>", plan, f"<b>{e['q']}</b> {e.get('qnote', '')}<br/>“{e['hook']}” {e.get('ref', '')}", e["capture"], e["flop"], e["cta"]])
s += [table(erows, [LCW * 0.035, LCW * 0.14, LCW * 0.3, LCW * 0.235, LCW * 0.165, LCW * 0.125], groups=egroups, style=TCS,
            pad=2.5)]
s += [CondPageBreak(60 * mm), P("Episode template and series rules", H3)]
left = [table(BEATS, [LCW * 0.07, LCW * 0.12, LCW * 0.27])]
right = bullets([
    "<b>Same look every time:</b> a 1-second intro sting, the cover template and the title “Building UniWize · Ep NN”.",
    "<b>Linked and co-authored:</b> each episode links to the one before and goes out as a collab with the founders on camera; "
    "the Shorts copy goes up the same day and a founder posts the LinkedIn cut next morning.",
    "<b>Big episodes</b> (2, 6, 10, 15, 24) also get a 5-slide lesson carousel for LinkedIn.",
    "<b>Recurring devices:</b> Riyo's notebook page opens Ep 1 and closes Ep 25; an on-screen counter (creators, events, games) "
    "grows across episodes; the same students rate us in Ep 16 and Ep 22; each season ends with a numbers carousel and a "
    "6-10 minute documentary on YouTube.",
    "<b>Skip rule (kept from v1):</b> no real news this week means no episode; post a campus reel instead. A thin episode costs "
    "more trust than a missed week.",
])
SCRIPT_W = [LCW * 0.06, LCW * 0.1, LCW * 0.27, LCW * 0.35, LCW * 0.22]
s += [two_col(left, right, width=LCW), PageBreak(),
      P("Ready to shoot: two worked examples", H2),
      P("The first Tuesday shoot block covers both: the series opener and the first campus reel. Words in [brackets] are "
        "filled in on the day."),
      P("Episode 1: founders and core team intro (about 58 seconds)", H3),
      table(EP1_SCRIPT, SCRIPT_W, style=TCS, pad=2.4),
      Spacer(1, 2), P("<b>Caption:</b> " + EP1_CAPTION, BS),
      P("Street Questions #1: what's missing at DTU? (about 30 seconds)", H3),
      table(SQ1_SCRIPT, SCRIPT_W, style=TCS, pad=2.4),
      Spacer(1, 2), P("<b>Caption:</b> " + SQ1_CAPTION, BS),
      P("Shoot notes for both", H3),
      two_col(bullets(SHOOT_NOTES[:3]), bullets(SHOOT_NOTES[3:]), width=LCW),
      NextPageTemplate("portrait"), PageBreak()]

# ================================================================ 4. rhythm
s += [P("4. The weekly rhythm, roles and hours", H2),
      P("4.1 The week", H3),
      table(WEEK, [CW * 0.09, CW * 0.5, CW * 0.18, CW * 0.23]),
      P("4.2 Roles", H3),
      table(ROLES, [CW * 0.22, CW * 0.5, CW * 0.12, CW * 0.16]),
      Spacer(1, 4),
      P(f"<b>Approval rule:</b> one approver, the content lead, with a 24-hour limit. Whoever owns a number checks it. Anything "
        f"showing a shop, society or creator needs their OK first. Duolingo's team credits its speed to the same thing: few "
        f"approval layers and a one-week turnaround {R(19)}."),
      P("4.3 Time budget", H3),
      table(TIME_BUDGET, [CW * 0.56, CW * 0.18, CW * 0.26]),
      P(f"All hours are our estimates ({A}). Replace them with real numbers from the tracker after four weeks.", BS),
      CondPageBreak(30 * mm),
      P("4.4 Exam mode", H3),
      P(f"Before end-sems, bank six finished videos. During exams, post two banked videos a week plus Stories, run DTU This Week "
        f"only if events exist, and don't shoot. Come back with a “we survived end-sems” Build Log. Last year's end-terms "
        f"ran from late November into December {R(34)}; confirm the window when the 2026 date sheet is out."),
      P("4.5 Pre-post checklist", H3)]
s += bullets(CHECKLIST)
s += [Spacer(1, 8), CondPageBreak(90 * mm)]

# ================================================================ 5. distribution
s += [P("5. Distribution: where each piece goes", H2),
      table(PLATFORMS, [CW * 0.14, CW * 0.17, CW * 0.27, CW * 0.14, CW * 0.28]),
      P("5.1 One video, many pieces", H3),
      P("A single episode becomes: the Instagram reel (collab, linked to the last episode), a Story with a poll, the Shorts copy, "
        "a founder's LinkedIn post, a 3-slide quote carousel when the episode has a lesson, a line in the WhatsApp Channel when "
        "it matters to students, and the archive. A campus reel becomes: the reel, a Story, the Shorts copy, a forward-ready "
        "card for ambassadors, and Need 2 More callouts if it is about games."),
      P("5.2 The first-hour routine for every post", H3)]
s += numbered(FIRST_HOUR)
s += [P("Replies and sends to the people a post is about are good practice. We are not claiming a secret first-hour "
        "algorithm rule.", BS),
      P("5.3 Collab map", H3),
      table(COLLABS, [CW * 0.35, CW * 0.65]),
      P("5.4 Comment-to-DM and borrowed audiences", H3),
      P(f"“Comment GAME, CREATOR or EVENT and we'll DM you the link” turns viewers into leads. Do it by hand first; "
        f"ManyChat's free plan covers up to 1,000 contacts when volume grows {R(27)}. For reach beyond our followers, Task 2's "
        f"gatekeepers (society heads, CRs, hostel reps, captains, meme pages) get a forward-ready version of every DTU This Week "
        f"card: one vertical image and one line of text."),
      Spacer(1, 8), CondPageBreak(90 * mm)]

# ================================================================ 6. measurement
s += [P("6. Measuring what matters", H2),
      P("6.1 Attribution, set up in 15 minutes", H3)]
s += bullets([
    "One sign-up Google Form with the question “Where did you get this link?”. For each post, use the form's "
    "“Get pre-filled link” to set that answer, for example IG-Ep04 or WA-Week43, and use that link in the Story "
    "sticker, the bio link list and DMs.",
    "Sign-up also asks “How did you hear about UniWize?” (multiple choice plus other). It catches word of mouth, "
    "which links never show.",
    "Keyword DMs (GAME, CREATOR, EVENT) are counted as intent.",
    "The hub sheets (games, RSVPs, creator applications) record the same source code, so we can see who came back.",
])
s += [P("6.2 The weekly scorecard", H3),
      table(SCORECARD, [CW * 0.1, CW * 0.37, CW * 0.2, CW * 0.33]),
      P("6.3 The ratio that settles arguments", H3),
      P("Activated sign-ups per team hour, by channel. Task 2 v2's planning model expects reels from a new account to take over "
        "2 team-hours per sign-up, against 7 to 14 minutes for gatekeepers such as captains and class reps. If our numbers "
        "show a gap like that, content's main job is proof and recall, not acquisition, and hours move accordingly. The "
        "Channels tab does the sums."),
      P("6.4 What good looks like", H3)]
s += bullets([
    f"There is no universal benchmark for skip rate or stayed-to-watch, so we compare against our own last ten posts {R(2, 9)}.",
    f"For context, in 2025 accounts with 1-5K followers averaged 580 views per reel and 993 per carousel {R(6)}.",
    f"Our Creators Hub model put the chance of a campus reel passing 10K views at about 1 in 290 {R(28)}. We plan for steady "
    f"local reach, not virality.",
    f"The first four weeks set our baselines. After that, aim for 10-20% better medians on sends per reach and sign-ups per "
    f"post ({A}).",
])
s += [P("6.5 Decision rules", H3)]
s += bullets(DECISION_RULES)
s += [CondPageBreak(55 * mm), P("6.6 Four experiments for the first six weeks", H3),
      P("Each one is falsifiable: a test, a pass mark and a decision we commit to before we see the result."),
      table(EXPERIMENTS, [CW * 0.05, CW * 0.31, CW * 0.2, CW * 0.16, CW * 0.28], pad=2.8),
      Spacer(1, 8), CondPageBreak(110 * mm)]

# ================================================================ 7. calendar
s += [P("7. Calendar: October 2026 to February 2027", H2),
      P("The first six weeks are dated; after that, episodes follow real milestones. Launch week follows Task 2 v2's launch "
        "hour (without it, Ep 1, DTU This Week #1 and the open call spread across the week). The Creators Hub dates come from "
        "Task 4, so Season 1 and the pilot share one timeline and one set of footage."),
      table(CALENDAR, [CW * 0.15, CW * 0.46, CW * 0.11, CW * 0.28], pad=2.6),
      Spacer(1, 6)]

# ================================================================ 8. documenting
s += [CondPageBreak(80 * mm), P("8. Documenting the journey", H2),
      P("We can't film Episode 3 after it happens. Aditya's notes ask for founder updates every 1-2 days, a day in the life "
        "every 1-2 weeks, and regular numbers on how many users UniWize connects. This section turns that into habits that take "
        "minutes, and an archive where things can be found again."),
      P("8.1 Capture habits", H3),
      table(CAPTURE, [CW * 0.38, CW * 0.16, CW * 0.13, CW * 0.07, CW * 0.26]),
      P("8.2 Two logs, one sheet each", H3),
      P("<b>Journey Log</b> (one row a day): " + ", ".join(JOURNEY_LOG_COLS) + ". The Monday call reads last week's rows to "
        "find episode material."),
      P("<b>Numbers Log</b> (one row a month): " + ", ".join(NUMBERS_LOG_COLS) + ". It feeds UniWize in Numbers, Ep 24 and "
        "every sponsor deck. Both are tabs in the companion spreadsheet."),
      P("8.3 What we share, and what we don't", H3),
      P(f"Founders who built in public before us stopped when sharing fed copycats or turned into pressure {R(18)}, so we "
        f"draw the line here."),
      two_col([P("<b>We share</b>", B)] + bullets(SHARE), [P("<b>We keep private</b>", B)] + bullets(DONT_SHARE)),
      P("8.4 Storage budget and Drive structure", H3),
      P(f"Phones record 1080p at about 60 MB a minute in HEVC and 130 MB in H.264; 4K is about 170 MB or more {R(30)}. At about "
        f"15 minutes of team footage a day, a free 15 GB Drive fills in two to three weeks (our estimate). So: shoot 1080p, keep "
        f"selects, purge raw footage monthly, and if needed pay for 100 GB, about Rs 130 a month {R(31)}. The folders:"),
      table(DRIVE, [CW * 0.25, CW * 0.75], pad=2.8),
      P("8.5 How the archive pays us back", H3)]
s += bullets([
    "A 6-10 minute documentary on YouTube after each season, for sponsors, incubators and new teammates.",
    f"A 1-minute founders video for incubator and accelerator applications. Y Combinator asks for exactly this: one minute, "
    f"founders only, unscripted {R(32)}.",
    "Sponsor decks with real screenshots and numbers, recruiting posts for new members, and the E-Cell or incubation cell pitch.",
    "Ep 24 and Ep 25 are cut from seven months of logs, so they cost almost nothing to make.",
])
s += [Spacer(1, 8), CondPageBreak(80 * mm)]

# ================================================================ 9-11
s += [P("9. Rules we don't break", H2)]
s += bullets(RULES)
s += [Spacer(1, 4), P("10. Pre-mortem: how this dies, and how we stop it", H2),
      P("Imagine it is March 2027 and the content engine has stopped. These are the likeliest causes, most likely first."),
      table(PREMORTEM, [CW * 0.05, CW * 0.24, CW * 0.33, CW * 0.38]),
      CondPageBreak(70 * mm),
      P("11. Tools and kit", H2),
      table(TOOLS, [CW * 0.24, CW * 0.48, CW * 0.28], pad=2.6),
      CondPageBreak(55 * mm),
      P("12. Decisions for Wednesday", H2)]
s += numbered(DECISIONS)
s += [Spacer(1, 4), CondPageBreak(70 * mm),
      P("13. The first week after Wednesday", H2),
      P("Everything the engine needs before launch week (19-25 October), in order: about ten person-hours plus the daily "
        "habits."),
      table(FIRST_WEEK, [CW * 0.62, CW * 0.22, CW * 0.16], pad=2.6),
      PageBreak()]

# ================================================================ appendix A
s += [P("Appendix A. Hook bank and caption template", H2),
      P("Thirty openings to start from, grouped by series. Test them with Trial Reels and keep the winners. Every number "
        "in a hook must be true on the day we post it, so swap in our real ones.")]
hrows = [["Series", "Hook"]] + [[f"<b>{a}</b>", b] for a, b in HOOKS]
half = (len(hrows) - 1) // 2 + 1
left_t = table([hrows[0]] + hrows[1:half], [CW * 0.19, CW * 0.29], pad=2.6)
right_t = table([hrows[0]] + hrows[half:], [CW * 0.19, CW * 0.29], pad=2.6)
s += [two_col([left_t], [right_t], gap=4 * mm), Spacer(1, 6),
      P("Caption template", H3)]
s += bullets(CAPTION_TEMPLATE)
s += [P("Calls to action we reuse: " + "; ".join(CTAS) + ".", B),
      P("Build Log prompts for quiet days", H3),
      P("The daily 30-second selfie is easiest with a question to answer. Pick one:"),
      two_col(bullets(BUILD_LOG_PROMPTS[:4]), bullets(BUILD_LOG_PROMPTS[4:])),
      PageBreak()]

# ================================================================ appendix B
s += [P("Appendix B. Sources", H2),
      P("Checked on 12 October 2026. Platform features change often; recheck anything we build a habit on.", BS)]
for n, title, url in SOURCES:
    links = " ; ".join(f'<a href="{u}" color="#2a78d6">{u}</a>' if u.startswith("http") else u
                       for u in (x.strip() for x in url.split(" ; ")))
    s.append(Paragraph(f"{title}. {links}", SRC, bulletText=f"[{n}]"))
s += [Spacer(1, 3), P(INTERNAL_INPUTS, BS)]

Doc(OUT, leftMargin=ML, rightMargin=MR, topMargin=15 * mm, bottomMargin=17 * mm).build(s)
print("wrote", OUT)
