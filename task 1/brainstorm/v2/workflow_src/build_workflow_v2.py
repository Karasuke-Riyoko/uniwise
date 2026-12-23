"""Builds UniWize_Workflow_v2.pdf (Task 1 retry). Run: python3 build_workflow_v2.py [output.pdf]"""
import sys, math, datetime as dt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
                                KeepTogether, CondPageBreak)
from reportlab.graphics.shapes import Drawing, Rect, Line, PolyLine, String, Circle, Polygon

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from workflow_model import p_fill, n_for_fill, P_TIME_ADHOC, P_TIME_SLOT

OUT = sys.argv[1] if len(sys.argv) > 1 else "UniWize_Workflow_v2.pdf"

# ------------------------------------------------------------------ fonts & colours
FD = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS", FD + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LS-B", FD + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("LS-I", FD + "LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("LS-BI", FD + "LiberationSans-BoldItalic.ttf"))
addMapping("LS", 0, 0, "LS"); addMapping("LS", 1, 0, "LS-B"); addMapping("LS", 0, 1, "LS-I"); addMapping("LS", 1, 1, "LS-BI")

HX = colors.HexColor
INK, INK2, MUTED = HX("#0b0b0b"), HX("#52514e"), HX("#898781")
GRID, AXIS, RULE = HX("#e1e0d9"), HX("#c3c2b7"), HX("#d9d8d3")
SURF = HX("#fcfcfb")
ACC, ACC_BG = HX("#2a78d6"), HX("#eef4fc")
S1, S2, S3 = HX("#2a78d6"), HX("#eb6834"), HX("#1baf7a")          # categorical slots 1-3 (validated)
R_LOW, R_MID, R_HIGH = HX("#86b6ef"), HX("#3987e5"), HX("#1c5cab")  # ordinal ramp (validated)
OFF = HX("#d9d8d3")
CRIT, SER, WARN = HX("#d03b3b"), HX("#ec835a"), HX("#fab219")       # status palette

W = 174 * mm  # content width

H1 = ParagraphStyle("h1", fontName="LS-B", fontSize=20, leading=24, textColor=INK, spaceAfter=3)
SUB = ParagraphStyle("sub", fontName="LS", fontSize=9.4, leading=12.8, textColor=INK2, spaceAfter=8)
H2 = ParagraphStyle("h2", fontName="LS-B", fontSize=13.5, leading=17, textColor=INK, spaceBefore=7, spaceAfter=4)
H3 = ParagraphStyle("h3", fontName="LS-B", fontSize=10.3, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
B = ParagraphStyle("b", fontName="LS", fontSize=9.1, leading=12.6, textColor=INK, spaceAfter=4.5)
SMALL = ParagraphStyle("s", parent=B, fontSize=7.6, leading=9.8, textColor=INK2, spaceAfter=3)
CAP = ParagraphStyle("cap", parent=B, fontSize=7.8, leading=10.2, textColor=INK2, spaceAfter=6)
BUL = ParagraphStyle("bul", parent=B, leftIndent=11, bulletIndent=1, spaceAfter=2.4)
BOX = ParagraphStyle("box", parent=B, fontSize=9.1, leading=12.8, spaceAfter=0)
TC = ParagraphStyle("tc", parent=B, fontSize=7.9, leading=10.1, spaceAfter=0)
TCS = ParagraphStyle("tcs", parent=TC, fontSize=7.3, leading=9.2)
TH = ParagraphStyle("th", parent=TC, fontName="LS-B")
THS = ParagraphStyle("ths", parent=TCS, fontName="LS-B")
SRC = ParagraphStyle("src", parent=B, fontSize=7.2, leading=9.1, textColor=INK2, spaceAfter=1.6, leftIndent=14, firstLineIndent=-14)


def P(t, st=B): return Paragraph(t, st)
def bullets(items, st=BUL): return [Paragraph(i, st, bulletText="•") for i in items]
def numbered(items, st=BUL): return [Paragraph(i, st, bulletText=f"{n}.") for n, i in enumerate(items, 1)]


def table(rows, widths, small=False, head=True, zebra=False, bold_first_col=False):
    tc, th = (TCS, THS) if small else (TC, TH)
    data = []
    for i, r in enumerate(rows):
        row = []
        for j, c in enumerate(r):
            if isinstance(c, (Paragraph, Drawing, Table)):
                row.append(c)
            else:
                st = th if (head and i == 0) or (bold_first_col and j == 0) else tc
                row.append(Paragraph(str(c), st))
        data.append(row)
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if head else 0)
    style = [("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE),
             ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
             ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    if head:
        style.append(("LINEBELOW", (0, 0), (-1, 0), 0.8, INK))
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), HX("#f6f6f4")))
    t.setStyle(TableStyle(style))
    return t


def callout(text, bg=ACC_BG, bar=ACC):
    t = Table([[Paragraph(text, BOX)]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 5.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5)]))
    return t


def sev_cell(score):
    """Severity: number + word, with a status-coloured square (never colour alone)."""
    if score >= 20:
        col, word = CRIT, "Critical"
    elif score >= 15:
        col, word = SER, "High"
    elif score >= 10:
        col, word = WARN, "Medium"
    else:
        col, word = AXIS, "Low"
    d = Drawing(6, 6)
    d.add(Rect(0, 0, 6, 6, fillColor=col, strokeColor=None))
    t = Table([[d, Paragraph(f"<b>{score}</b><br/>{word}", TCS)]], colWidths=[3 * mm, 10 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (0, 0), 2.2),
                           ("TOPPADDING", (1, 0), (1, 0), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def footer(c, d):
    c.saveState()
    c.setFont("LS", 7.2); c.setFillColor(INK2)
    c.drawString(18 * mm, 10 * mm, "UniWize | Overall workflow, v2 (Task 1 retry) | 12 October 2026")
    c.drawRightString(192 * mm, 10 * mm, f"Page {d.page}")
    c.setStrokeColor(RULE); c.setLineWidth(0.4); c.line(18 * mm, 13.5 * mm, 192 * mm, 13.5 * mm)
    c.restoreState()


# ------------------------------------------------------------------ figures
def txt(d, x, y, s, size=7.2, font="LS", color=INK2, anchor="start"):
    d.add(String(x, y, s, fontName=font, fontSize=size, fillColor=color, textAnchor=anchor))


def arrow(d, x1, y1, x2, y2, color=MUTED, w=1.0, head=4.2):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=w))
    ang = math.atan2(y2 - y1, x2 - x1)
    hx1 = x2 - head * math.cos(ang - 0.45); hy1 = y2 - head * math.sin(ang - 0.45)
    hx2 = x2 - head * math.cos(ang + 0.45); hy2 = y2 - head * math.sin(ang + 0.45)
    d.add(Polygon([x2, y2, hx1, hy1, hx2, hy2], fillColor=color, strokeColor=None))


def machine_diagram():
    w, h = W, 168
    d = Drawing(w, h)
    boxes = [
        ("1  Supply", ["Societies, captains,", "hostel reps, venues,", "brands post moments"], "Community, Events"),
        ("2  Moments", ["Games, events,", "activations: a time,", "a place, a capacity"], "Community, Events"),
        ("3  Verified attendance", ["College-verified people,", "QR check-ins, results,", "one-time codes"], "All four hubs"),
        ("4  Proof", ["Organiser reports,", "rankings, case studies,", "redemption counts"], "Events, Sponsors"),
        ("5  Paid products", ["Activations, brokered", "sponsorships, creator", "campaigns, listings"], "Sponsors, Creators"),
    ]
    bw, gap, top, bh = 89, (w - 5 * 89) / 4, h - 8, 74
    for i, (title, lines, hubs) in enumerate(boxes):
        x = i * (bw + gap)
        y = top - bh
        d.add(Rect(x, y, bw, bh, rx=4, ry=4, fillColor=ACC_BG if i != 4 else HX("#e3edf9"),
                   strokeColor=HX("#c9dcf3"), strokeWidth=0.8))
        txt(d, x + 7, top - 15, title, size=8.4, font="LS-B", color=INK)
        for k, ln in enumerate(lines):
            txt(d, x + 7, top - 29 - k * 10.5, ln, size=7.4, color=INK2)
        txt(d, x + 7, y - 11, "Hubs: " + hubs, size=6.8, color=MUTED)
        if i < 4:
            arrow(d, x + bw + 2, top - bh / 2, x + bw + gap - 2, top - bh / 2, color=INK2, w=1.1)
    # return loop
    ly = 26
    x5 = 4 * (bw + gap) + bw / 2
    x1 = bw / 2
    d.add(Line(x5, top - bh - 16, x5, ly, strokeColor=ACC, strokeWidth=1.3))
    d.add(Line(x5, ly, x1, ly, strokeColor=ACC, strokeWidth=1.3))
    arrow(d, x1, ly, x1, top - bh - 16, color=ACC, w=1.3)
    txt(d, w / 2, ly + 5, "Money funds prizes, turf slots and bigger moments; creators amplify them; more students show up",
        size=7.6, color=INK, anchor="middle")
    txt(d, w / 2, ly - 12, "The paying groups (step 5) only pay for what steps 1-4 have already produced.",
        size=7.2, color=INK2, anchor="middle")
    return d


def density_chart():
    w, h = W, 196
    d = Drawing(w, h)
    L, R, Bm, T = 42, 74, 34, 34
    pw, ph = w - L - R, h - Bm - T
    xmax = 300
    X = lambda n: L + pw * n / xmax
    Y = lambda p: Bm + ph * p
    for p in (0, .25, .5, .75, 1.0):
        d.add(Line(L, Y(p), L + pw, Y(p), strokeColor=GRID if p else AXIS, strokeWidth=0.5))
        txt(d, L - 5, Y(p) - 2.5, f"{int(p*100)}%", size=7, color=MUTED, anchor="end")
    for n in range(0, xmax + 1, 50):
        txt(d, X(n), Bm - 11, str(n), size=7, color=MUTED, anchor="middle")
    txt(d, L + pw / 2, Bm - 24, "Weekly-active UniWize players of one sport", size=7.4, color=INK2, anchor="middle")
    txt(d, L - 34, h - 10, "Chance a game that needs 2 more players fills", size=7.4, color=INK2)
    # 90% reference (solid hairline, labelled at the right)
    d.add(Line(L, Y(.9), L + pw, Y(.9), strokeColor=MUTED, strokeWidth=0.6))
    txt(d, L + pw + 4, Y(.9) - 2.5, "9 in 10 games fill", size=7, color=INK2)
    series = [("Fixed weekly slot", P_TIME_SLOT, S2), ("Ad-hoc, any time", P_TIME_ADHOC, S1)]
    for name, pt, col in series:
        pts = []
        for n in range(0, xmax + 1, 3):
            pts += [X(n), Y(p_fill(n, 2, pt))]
        d.add(PolyLine(pts, strokeColor=col, strokeWidth=1.6, strokeLineJoin=1, strokeLineCap=1))
    # threshold markers + selective direct labels (ink text; the marker carries the colour)
    for name, pt, col in series:
        n90 = n_for_fill(0.9, 2, pt)
        cx, cy = X(n90), Y(p_fill(n90, 2, pt))
        d.add(Circle(cx, cy, 4.2, fillColor=col, strokeColor=SURF, strokeWidth=1.6))
        if pt == P_TIME_SLOT:   # left of the marker, above the curve
            txt(d, cx - 8, cy + 5, f"{n90} players", size=7.4, font="LS-B", color=INK, anchor="end")
        else:                   # right of the marker, below the curve
            txt(d, cx + 8, cy - 13, f"{n90} players", size=7.4, font="LS-B", color=INK)
    # legend, top right (always present for 2+ series)
    lx = L + pw - 196
    for name, pt, col in series:
        d.add(Line(lx, h - 7.5, lx + 12, h - 7.5, strokeColor=col, strokeWidth=1.8))
        txt(d, lx + 16, h - 10, name, size=7.2, color=INK2)
        lx += 100
    return d


def calendar_chart():
    w, h = W, 122
    d = Drawing(w, h)
    start, end = dt.date(2026, 10, 1), dt.date(2027, 6, 30)
    L, R = 70, 6
    pw = w - L - R
    span = (end - start).days + 1
    X = lambda day: L + pw * (day - start).days / span
    rows = {
        "DTU (approx.)": [("2026-10-01", "2026-11-27", "A"), ("2026-11-28", "2026-12-18", "E"), ("2026-12-19", "2027-01-11", "O"),
                          ("2027-01-12", "2027-01-31", "A"), ("2027-02-01", "2027-02-28", "P"), ("2027-03-01", "2027-03-07", "A"),
                          ("2027-03-08", "2027-03-14", "E"), ("2027-03-15", "2027-04-30", "A"), ("2027-05-01", "2027-05-31", "E"),
                          ("2027-06-01", "2027-06-30", "O")],
        "DU": [("2026-10-01", "2026-10-17", "A"), ("2026-10-18", "2026-10-25", "O"), ("2026-10-26", "2026-11-19", "A"),
               ("2026-11-20", "2026-12-24", "E"), ("2026-12-25", "2026-12-31", "O"), ("2027-01-01", "2027-03-20", "A"),
               ("2027-03-21", "2027-03-28", "O"), ("2027-03-29", "2027-04-29", "A"), ("2027-04-30", "2027-06-02", "E"),
               ("2027-06-03", "2027-06-30", "O")],
    }
    fill = {"P": R_HIGH, "A": R_MID, "E": R_LOW, "O": OFF}
    rh, y0 = 17, h - 46
    for r, (name, segs) in enumerate(rows.items()):
        y = y0 - r * (rh + 9)
        txt(d, 0, y + 5, name, size=7.6, font="LS-B", color=INK)
        for a, b, k in segs:
            da, db = dt.date.fromisoformat(a), dt.date.fromisoformat(b) + dt.timedelta(days=1)
            x1, x2 = X(da) + 1, X(db) - 1
            d.add(Rect(x1, y, max(x2 - x1, 0.5), rh, fillColor=fill[k], strokeColor=None))
    # Engifest label
    xe = X(dt.date(2027, 2, 14))
    txt(d, xe, y0 + rh + 4, "Engifest (usually Feb)", size=6.8, color=INK2, anchor="middle")
    # plan row
    y = y0 - 2 * (rh + 9) - 3
    txt(d, 0, y + 5, "UniWize plan", size=7.6, font="LS-B", color=INK)
    phases = [("2026-10-13", "2026-11-27", "A  Prove density"), ("2026-11-28", "2026-12-18", "B  Exams"),
              ("2026-12-19", "2027-01-11", "C  Build"), ("2027-01-12", "2027-02-28", "D  Fest + DU pilot"),
              ("2027-03-01", "2027-04-30", "E  Scale DU, renew"), ("2027-05-01", "2027-06-30", "Exams, then build")]
    for a, b, lab in phases:
        da, db = dt.date.fromisoformat(a), dt.date.fromisoformat(b) + dt.timedelta(days=1)
        x1, x2 = X(da) + 1, X(db) - 1
        d.add(Rect(x1, y, x2 - x1, rh, fillColor=SURF, strokeColor=AXIS, strokeWidth=0.6))
        size = 6.6 if (x2 - x1) > 60 else 5.9
        txt(d, (x1 + x2) / 2, y + 5.5, lab, size=size, color=INK, anchor="middle")
    # month ticks
    yb = y - 12
    m = dt.date(2026, 10, 1)
    while m <= end:
        x = X(m)
        d.add(Line(x, yb + 8, x, yb + 11, strokeColor=AXIS, strokeWidth=0.5))
        lab = m.strftime("%b")
        if m.month in (10, 1):
            lab += " " + str(m.year)
        txt(d, x + 2, yb, lab, size=6.8, color=MUTED)
        m = dt.date(m.year + (m.month // 12), m.month % 12 + 1, 1)
    # today marker
    xt = X(dt.date(2026, 10, 12))
    d.add(Line(xt, y - 1, xt, y0 + rh + 1, strokeColor=INK, strokeWidth=0.7))
    txt(d, xt + 2, y0 + rh + 4, "Today", size=6.8, font="LS-B", color=INK)
    # legend
    lx, ly = L, h - 8
    for k, lab in (("P", "Fest season (peak)"), ("A", "Teaching weeks (active)"), ("E", "Exams and prep (low)"), ("O", "Break (off)")):
        d.add(Rect(lx, ly - 1, 9, 7, fillColor=fill[k], strokeColor=None))
        txt(d, lx + 12, ly, lab, size=7, color=INK2)
        lx += 100
    return d


# ------------------------------------------------------------------ content
s = []

# ======== PAGE 1: read this first
s += [P("UniWize: the whole workflow, stress-tested", H1),
      P("Task 1, second version: how the four hubs run as one machine, where it breaks, and how to fix it. Built on 33 public "
        "sources and four small models; every guess is marked ASSUMPTION. Prepared for the core team, 12 October 2026. "
        "Version 1 (brainstorm/UniWize_Workflow.pdf) still stands wherever this document does not revise it.", SUB),
      P("Read this first: three shifts", H2),
      P("Version 1 mapped each hub and listed 20 gaps. This version checks that map against what competitors, simple maths "
        "and Indian rules actually say. Three findings change how the workflow should run."),
      callout("<b>1. UniWize is one weekly loop with four ways to earn from it, not four products.</b> Four hubs are four "
              "two-sided markets: eight groups to win over with a student team. The workflow only holds if each group's "
              "activity creates the next group's supply: societies and captains create moments, students check in, "
              "check-ins become proof, payers buy proof, and their money funds bigger moments. Everything here runs on one "
              "unit, the <b>moment</b>: a game, event or activation with a time, a place and verified attendance."),
      Spacer(1, 4),
      callout("<b>2. Density beats features.</b> In our model, a game that still needs two players fills 9 times in 10 only "
              "when about <b>145</b> weekly-active players of that sport use UniWize if games can be posted for any time, but "
              "only about <b>49</b> if games run in a fixed weekly slot people plan around (section 3.1). So the launch is two "
              "sports in two fixed weekly slots, each seeded with 'house players', not an open matching app."),
      Spacer(1, 4),
      callout("<b>3. Be the record, not the chat.</b> Even Facebook shut its college-only network in 2022, saying students "
              "were better served by the Groups they already used [6]. Playo already offers skill-level matching to a claimed "
              "5M+ players [1]. UniWize should own what WhatsApp and Playo do not: free campus grounds, college-verified "
              "identity, fixtures, results, rankings, check-ins and one-time redemption codes. The talking can stay on "
              "WhatsApp, as long as every join, result and pass goes through UniWize."),
      Spacer(1, 6),
      P("Nine more findings that change how we work", H3),
      table([["Finding", "Evidence", "What changes"],
             ["<b>Paid WhatsApp blasts would cost more than all our other tech combined</b>",
              "Meta's India rate is Rs 0.8631 per marketing message (Jan 2026) [10]. Three promos a week to 10,000 students "
              "is about Rs 1.3 lakh a month with GST.",
              "Broadcast free (Channel, push, email, Instagram); pay only for reminders at Rs 0.115 to people who joined something."],
             ["<b>RSVPs overstate attendance</b>",
              "Median no-show for free events is 28% (389 events); many planners plan for 50% [13].",
              "Overbook free games by 25%. Sell sponsors check-ins, never RSVPs."],
             ["<b>App opens are the wrong scoreboard</b>",
              "Social apps keep 1.6% (Android) and 3.0% (iOS) of installers active on day 30 [12].",
              "North star: verified real-world actions per week, wherever the chat happened."],
             ["<b>Some first-years are under 18</b>",
              "From 14 May 2027 the DPDP Rules need verifiable parental consent for under-18s and bar tracking, behavioural "
              "monitoring and targeted ads aimed at them [17]. The Act's ceiling for these duties is Rs 200 crore [18]. "
              "ASSUMPTION: most students finish Class 12 at 17 or 18, so some freshers join at 17.",
              "Date of birth at signup; under-18s get a junior mode with no sponsor targeting."],
             ["<b>Group features carry ragging risk</b>",
              "UGC, July 2025: harassing juniors through informal WhatsApp groups 'amounts to ragging' [20].",
              "Report button and anti-ragging policy on every group feature; same-day escalation path."],
             ["<b>The work needs more hours than the team has</b>",
              "Running all four hubs at pilot scale takes about 93 person-hours a week (our estimate, section 3.2).",
              "Sequence the hubs; give 8-10 juniors defined 3-5 hour roles."],
             ["<b>Only about six teaching weeks are left this term</b>",
              "DTU end-semester exams from about 1 Dec, break to about 12 Jan [28]; DU autumn break 18-25 Oct, exams from "
              "4 Dec [27]; Engifest is usually in February [29].",
              "Pilot at DTU now, build in the breaks, sell February sponsorships now, start DU in January."],
             ["<b>DU verification is easier than v1 assumed</b>",
              "DU colleges issued college-domain email IDs in 2026, e.g. @srcc.du.ac.in and @kalindi.du.ac.in [26].",
              "College-email OTP works beyond DTU; keep the ID-card check as a fallback."],
             ["<b>DTU proves the model; it does not pay for it</b>",
              "A good term month across all hubs is about Rs 40K; about Rs 4 lakh a year after exam dips (illustrative, 3.5).",
              "Treat DTU revenue as proof. Real money needs multi-college packages and fest season."]],
            [42, 72, 60]),
      ]
s.append(PageBreak())

# ======== PAGE 2: what changed
s += [P("What changed since version 1", H2),
      P("Kept means the v1 idea survived the research. Revised means the idea stays but the mechanics change. New means v1 "
        "did not cover it."),
      table([["Kept", "Revised", "New in v2"],
             [P("<br/>".join([
                 "• Free hubs first; paid hubs sell what the free hubs prove",
                 "• Verified students only; no anonymous accounts",
                 "• Moderator checks on events, badges and strikes",
                 "• Reliability score, reminders, peer level checks",
                 "• Collect from the client before work; pay creators after proof",
                 "• Aggregate-only data for sponsors",
                 "• One owner per hub and a weekly dashboard",
                 "• Manual pilot (Forms, Sheets, WhatsApp) before an app"]), TC),
              P("<br/>".join([
                  "• Launch: two sports in two fixed slots with house players, not open matching (v1 3.2)",
                  "• WhatsApp: from 'accept leakage' to a designed split: talk on WhatsApp, record on UniWize; broadcast free (v1 G2, G20)",
                  "• Phases follow the exam calendar, not week counts (v1 section 4)",
                  "• DU verification: college-domain email exists (v1 G14)",
                  "• Sponsor proof: check-ins and one-time codes, not RSVPs or shared coupons (v1 G9)",
                  "• Money: company account, GST, TDS, principal vs marketplace (v1 G12)",
                  "• DPDP: adds the under-18 rules and dates (v1 G16)",
                  "• Targets anchored to benchmarks (v1 section 6)"]), TC),
              P("<br/>".join([
                  "• What competitors and dead startups teach (section 2)",
                  "• Density model and slot rules (3.1)",
                  "• Team-hours budget (3.2) and cost to serve (3.3)",
                  "• Calendar map (3.4) and revenue stack (3.5)",
                  "• Weekly operating rhythm (4.1)",
                  "• One data model built on 'moments' (4.8)",
                  "• Back office: IT Rules, anti-ragging, entity and IP (4.7)",
                  "• Pre-mortem with tripwires (5); 32-gap register with severity (6)",
                  "• 20-week plan with two gates (8) and decisions (9)"]), TC)]],
            [52, 64, 58]),
      Spacer(1, 8),
      P("1. The machine on one page", H2),
      P("Every hub is a different face of the same loop. The free side produces moments and verified attendance; the paid "
        "side buys proof that those moments happened and reached the right students."),
      machine_diagram(),
      P("Figure 1. The UniWize loop. Each numbered step is owned by specific hubs; section 4 details each one.", CAP),
      P("Who is in the loop", H3),
      table([["Group", "Gives UniWize", "Gets", "Pays? (price anchor)"],
             ["Students", "Attention, check-ins, results, invites", "Games at their level, things to do, perks", "Never. Free forever."],
             ["Societies and fest teams", "Events, members, credibility", "Free listing, RSVP, QR check-in, attendee export, sponsor leads",
              "Sometimes, for creative services (Task 4)"],
             ["Captains and hostel reps", "Practice slots, teams, rivalry", "Players on demand, leagues, ladders", "No"],
             ["Student creators", "Content, local trust", "Paid gigs, portfolio", "Paid by UniWize, about 80% of campaign value [32]"],
             ["Local businesses (cafes, gyms, PGs, coaching)", "Offers, cash", "Walk-ins they can count",
              "Yes: campaigns around Rs 1,500, of which UniWize nets about Rs 270 [32]"],
             ["Brands", "Cash, samples, prizes", "Verified student reach, sampling, content",
              "Yes: Red FM lists a Delhi college activation at Rs 20-22K [15]; fest stalls Rs 20-30K, title Rs 4 lakh at a 17K-footfall fest [16]"],
             ["Venues and turfs", "Off-peak slots", "Filled empty hours", "Commission (ASSUMPTION 10%) on Rs 800-2,000 an hour slots [14]"],
             ["UniWize team", "Hours and judgement", "Learning, ownership, CV", "Pays in time (section 3.2)"]],
            [33, 38, 52, 51], small=True),
      Spacer(1, 5),
      callout("<b>The rule that follows:</b> moments first, proof second, sales third. A hub that needs a paying customer "
              "before it has moments (Sponsors, Creators) cannot lead the launch; it can only sell moments the free hubs "
              "already run."),
      ]
s.append(CondPageBreak(90 * mm))

# ======== SECTION 2: evidence
s += [P("2. What the market already tells us", H2),
      P("Only facts that change the workflow are listed. Claims made by companies about themselves are marked as claims."),
      table([["Who", "What happened", "What it means for our workflow"],
             ["<b>Playo</b>", "Claims 5M+ players. Users join or host games, match 'based on your sport and skill level', chat in "
              "groups and book venues for 50+ sports [1].",
              "Generic 'find players near you' is solved. Compete only where Playo earns nothing: free college grounds and "
              "hostel courts, verified classmates, inter-hostel and inter-college formats."],
             ["<b>Hudle and Sportido</b>", "Hudle raised $2.5M in July 2025 and lists 2,000 venues in 60 cities including "
              "Delhi. In 2023 it took a controlling stake in Sportido, a Delhi app for finding 'places and people to play' [2][3].",
              "Off-campus discovery and booking is consolidating into funded booking companies. Partner with venues for "
              "student off-peak rates; do not build booking."],
             ["<b>District (Zomato)</b>", "Bought Paytm's Insider and TicketNew for Rs 2,048 crore in August 2024. That business "
              "sold over Rs 2,000 crore of tickets for Rs 297 crore of revenue in FY24 [4].",
              "City events (comedy, concerts) already have a dominant home. Events Hub owns campus and society events, which "
              "these apps do not carry."],
             ["<b>Unstop</b>", "Revenue Rs 33.1 crore and a loss of Rs 12.8 crore in FY25 [5].",
              "Competitions and hackathons already have a home, and it loses money at scale. Link to Unstop and Devfolio "
              "pages instead of rebuilding registration."],
             ["<b>Facebook Campus</b>", "A college-only network for verified students, live at 204 US schools, shut in "
              "March 2022 because 'the best way to support students is through Facebook Groups' [6].",
              "Students stay in the group tool they already use. In India that is WhatsApp. Make WhatsApp carry our links; "
              "keep the record on UniWize."],
             ["<b>Yik Yak and JuicyCampus</b>", "Yik Yak raised $73M+, was valued above $350M, lost 76% of downloads in 2016 "
              "amid bullying, threats and school bans, and shut in 2017. JuicyCampus (2007-09) shut for lack of revenue [7].",
              "Moderation and a revenue model are launch-day workflow, not later features. No anonymous posting."],
             ["<b>Fizz</b>", "Raised $41.5M and grew through paid student ambassadors (and free donuts) [8]. Claims 95% of "
              "students at Stanford, Howard and Duke; sells one native brand placement a day and claims 4-18% click rates "
              "against 0.5-2% on Meta or TikTok [9].",
              "Campus attention earns a premium, but only once most of a campus is on the app. Until then sell outcomes "
              "(check-ins, samples handed out, redemptions), not impressions."],
             ["<b>Price anchors</b>", "Red FM Delhi lists a college activation at Rs 22K, minimum billing Rs 20K [15]. A "
              "17,000-footfall Pune fest priced stalls at Rs 20-30K and its title at Rs 4 lakh [16]. Meta reach costs about "
              "Rs 115 per 1,000 views [32].",
              "First sponsor products should sit at Rs 10-25K with proof attached, and never compete on raw reach."]],
            [27, 75, 72]),
      Spacer(1, 6),
      P("3. Five constraints that shape the workflow", H2),
      P("Software for a campus app is nearly free. What is scarce is density of players, team hours, student attention, "
        "calendar weeks and money per deal. Each one sets a rule."),
      P("3.1 Density: how many players a game needs", H3),
      P("Andrew Chen calls the smallest network that can stand on its own the 'atomic network'; for early Uber it was "
        "'5pm at the Caltrain station at 5th and King St.' [31]. For Community Hub it is one sport, one time slot, one "
        "campus. The question is how many players that takes."),
      P("<b>Model.</b> Someone posts a game that still needs <i>k</i> players. Each weekly-active UniWize player of that "
        "sport joins only if they are in the right skill band (ASSUMPTION 60%), free at that time (ASSUMPTION 15% for an "
        "ad-hoc time, 45% for a fixed weekly slot people plan around) and see the post in time and commit (ASSUMPTION 30%). "
        "Joiners then follow a Poisson distribution. The script is in workflow_src/."),
      ]
s += [table([["Players still needed", "Ad-hoc game (any time)", "Fixed weekly slot", "Example"],
             ["1 more", f"{n_for_fill(.9,1,P_TIME_ADHOC)} weekly actives", f"{n_for_fill(.9,1,P_TIME_SLOT)} weekly actives", "Singles badminton, table tennis"],
             ["2 more", f"{n_for_fill(.9,2,P_TIME_ADHOC)}", f"{n_for_fill(.9,2,P_TIME_SLOT)}", "Doubles badminton"],
             ["4 more", f"{n_for_fill(.9,4,P_TIME_ADHOC)}", f"{n_for_fill(.9,4,P_TIME_SLOT)}", "Topping up a 5-a-side football game"]],
            [34, 42, 42, 56]),
      P("Weekly-active players of one sport needed for 9 in 10 games to fill. For scale: if about 8% of DTU's 12,247 "
        "students [32] play badminton weekly (ASSUMPTION, about 980 players), the fixed-slot model needs about 1 in 20 of "
        "them active on UniWize; the ad-hoc model needs about 1 in 7.", CAP),
      KeepTogether([density_chart(),
      P("Figure 2. Chance that a game needing 2 more players fills, by weekly-active UniWize players of that sport. The "
        "inputs are assumptions; the gap between the two lines, not the exact numbers, is the point.", CAP)]),
      P("<b>Rules for the workflow</b>", B)]
s += bullets([
    "Launch two sports in two fixed weekly slots. Add a sport only after its slot fills four weeks running.",
    "Seed every slot with two house players: ambassadors who promise to show up. A game that needs two and has two "
    "guaranteed always fills, the way a market-maker keeps a thin market alive.",
    "Show skill bands but do not enforce them until a sport passes about 100 weekly actives. Until then a mixed game beats no game.",
    "Open 'post a game any time' for a sport only after it passes about 150 weekly actives.",
])
s += [P("3.2 Team hours", H3),
      table([["Workflow at DTU pilot scale", "Person-hours a week"],
             ["Events Hub: 30 listings a week at about 8 minutes each, the Monday card, 5 society onboardings", "10"],
             ["Community Hub: 2 Game Nights x 2 people x 4 hours, matching help, ladder updates", "21"],
             ["Sponsors Hub: 20 prospects, 4 meetings, 1 proposal, reports", "15"],
             ["Creators Hub: 4 campaigns x 3 hours of our time, creator vetting", "15"],
             ["Content (Task 3 cadence)", "9"],
             ["Product build (forms now, app in the winter break)", "18"],
             ["Trust and safety, support, finance admin", "5"],
             ["<b>Total</b>", "<b>93</b>"]],
            [140, 34]),
      P("All hours are ASSUMPTIONS; log real hours for two weeks and replace them. A five-person core team giving 10-12 hours "
        "a week in term has 50-60 hours (ASSUMPTION), a gap of 35-45 hours, and much less in exam weeks.", CAP),
      P("<b>Rule:</b> run Events and Community at full speed, Sponsors as a pipeline, Creators at Task 4's pilot size, and push "
        "the app build into the winter break. Fill the gap with 8-10 juniors in defined 3-5 hour roles: moderator, Game Night "
        "host, house player, sales runner, content."),
      ]
s.append(CondPageBreak(75 * mm))
s += [P("3.3 Cost to serve one student", H3),
      table([["Item", "Unit cost", "At 10,000 students"],
             ["College-email OTP", "About Rs 0", "About Rs 0"],
             ["SMS OTP (optional)", "Rs 0.10-0.45 each; MSG91 about Rs 0.15 [11]", "Rs 1,000-4,500, once"],
             ["WhatsApp marketing message", "Rs 0.8631 [10]", "About Rs 1.3 lakh a month for 3 a week, with GST"],
             ["WhatsApp utility message (reminder)", "Rs 0.115 [10]", "About Rs 1,800 a month for 1 a week to 3,000 actives, with GST"],
             ["WhatsApp Channel, app push, email, Instagram", "Free", "Free"],
             ["Payment gateway", "About 2% per payment, 0.25% per split payout, 18% GST on fees [22]", "About 2.5% of what we collect"],
             ["Hosting and database", "Free tiers usually cover pilot scale (ASSUMPTION; check current limits)", "Rs 0-2,000 a month"]],
            [52, 66, 56]),
      Spacer(1, 3),
      P("Two details matter for design. Each WhatsApp business number gets 1,000 free service replies a month, and since 1 "
        "October 2026 utility templates sent inside the 24-hour window are charged too [10]. A WhatsApp Community holds about "
        "2,000 members in total (WhatsApp Help Center, as summarised by Kanal [33]), so one community cannot hold all of DTU: "
        "use a Channel for broadcast and small groups per sport and hostel."),
      P("<b>Rule:</b> software is nearly free at our scale. The two costs that can surprise us are paid WhatsApp promos and "
        "our own hours."),
      P("3.4 The calendar", H3),
      calendar_chart(),
      P("Figure 3. Teaching, exam and break weeks to June 2027. DU dates are from the official 2026-27 calendar [27]; DTU dates "
        "are approximate (third-party calendar and DTU's date-sheet notices [28]); Engifest is usually in February [29].", CAP),
      P("From today to the end of June 2027 there are about 21 teaching weeks at DTU and about 20 at DU outside exams and breaks.")]
s += bullets([
    "This term: pilot at DTU only, 13 October to 27 November. DU is on autumn break 18-25 October and in exams from 4 December.",
    "Exam weeks run in exam mode: one study-break game a week, content, case studies, building.",
    "The winter break is for building the app and closing February sponsors. Fest season is the first real selling window "
    "(DU fests also cluster in February-March: ASSUMPTION, team to confirm).",
    "Start DU in January; DU's even semester begins on 1 January.",
])
s += [KeepTogether([P("3.5 Money per deal", H3),
      P("What one good term month at DTU could look like if every line works. Illustrative: every input except the creator "
        "figure is an ASSUMPTION."),
      table([["Line", "How", "Per month"],
             ["Creator campaigns", "15 local campaigns x Rs 270 net (quant study [32])", "Rs 4,050"],
             ["Brokered society and fest sponsorships", "3 deals x Rs 30K x 15% commission", "Rs 13,500"],
             ["Brand activation at a Game Night or league", "Rs 20K fee minus Rs 5K costs (anchor: Rs 20-22K [15])", "Rs 15,000"],
             ["Featured event listings", "10 x Rs 300", "Rs 3,000"],
             ["Venue partner referrals", "40 bookings x Rs 1,200 x 10%", "Rs 4,800"],
             ["<b>Total</b>", "", "<b>Rs 40,350</b>"]],
            [62, 82, 30]),
      Spacer(1, 3),
      P("After exam and holiday dips (quant-study seasonality: February 1.3x, December and May 0.4x, June 0.2x [32]) that is "
        "about Rs 4 lakh a year, an average of about Rs 33,000 a month before anyone on the team is paid. Two lines, brokered sponsorships and activations, could "
        "each out-earn creator reels at DTU. That is why the Sponsors Hub pipeline starts in week one, selling February "
        "moments, while Creators Hub runs its tracked pilot.")]),
      ]
s.append(CondPageBreak(85 * mm))

# ======== SECTION 4: workflow
s += [P("4. The workflow, end to end", H2),
      P("4.1 The weekly rhythm (term weeks)", H3),
      P("The whole machine runs on a fixed week. Fixed days make density (3.1) and team hours (3.2) work: students learn when "
        "things happen, and juniors know what their slot is."),
      table([["Day", "What runs", "Who"],
             ["Mon", "9 am: the 'This week at DTU' card (events and Game Night slots) goes to the WhatsApp Channel, Instagram and "
              "every ambassador's groups. 30-minute dashboard review; pick one experiment for the week.", "Events owner; all owners"],
             ["Tue", "Society intake and onboarding. Sponsor prospecting block (20 prospects). Creator briefs out.",
              "Events, Sponsors and Creators owners"],
             ["Wed", "Game Night 1 (for example badminton, 7-9 pm): QR check-in, results logged on the spot, photos for content.",
              "Community owner + 2 house players"],
             ["Thu", "Moderation batch. Organiser reports (within 48 hours of each event). Sponsor meetings.", "Moderators; Sponsors owner"],
             ["Fri", "Game Night 2 (for example football). Ladder and Hostel Wars points updated; share cards out.", "Community owner"],
             ["Sat", "Weekend events push; creator posting window; tournaments when scheduled.", "Content; Creators owner"],
             ["Sun", "Buffer. Draft next week's card.", "Events owner"],
             ["Daily", "Two moderation sweeps (10 am, 9 pm). Every report acknowledged within 24 hours.", "Moderators; grievance officer"]],
            [14, 118, 42]),
      P("4.2 The student journey", H3),
      table([["Step", "What happens", "Rule or target"],
             ["1 Discover", "Poster QR, society post, ambassador link or share card. Each channel has its own link.",
              "Judge channels by active users, not sign-ups"],
             ["2 Verify (30 s)", "College-email OTP: DTU's institutional email (confirm the exact domain), DU college domains such "
              "as @srcc.du.ac.in [26]. Fallback: ID-card photo checked by a moderator within 12 hours.",
              "80%+ complete; no anonymous accounts"],
             ["3 Age and consent (10 s)", "Date of birth. One-screen notice: what we collect, why, never sold, sponsors see totals only.",
              "Under 18: junior mode (4.7)"],
             ["4 Profile (45 s)", "Sports with a self-rated band, 3 interests, year, branch, hostel or day scholar.",
              "Ask for everything else later"],
             ["5 First real moment", "The home screen shows the next two Game Night slots and three events this week. One tap on "
              "'I'm in' gives a pass to share on WhatsApp.", "40%+ check in somewhere within 7 days"],
             ["6 Habit", "Monday card, fixed slots, the ladder, Hostel Wars points. At most 2 pushes a week per person.",
              "25%+ of week-1 actives still active in week 4"],
             ["7 Invite", "After every check-in: a share card ('Played at UniWize Game Night') and a squad link.",
              "Track invites per active user"]],
            [28, 98, 48]),
      ]
s.append(CondPageBreak(70 * mm))
s += [P("4.3 Community Hub", H3),
      table([["Step", "How it works in v2", "Why"],
             ["Supply", "Two fixed Game Nights a week run by UniWize. Captains and hostel reps post practice slots. Two house "
              "players committed to every slot.", "Fills even at low density (3.1)"],
             ["Join", "One tap from the WhatsApp card or the app. Capacity plus waitlist; free games overbooked by 25%.",
              "Free-event no-shows run near 28% [13]"],
             ["Day of", "Utility reminder 2 hours before (Rs 0.115). 'Can't come' frees the spot to the waitlist automatically.",
              "Cheap; cuts no-shows"],
             ["Play", "QR check-in on the court or the host's phone. No GPS tracking.", "Check-in is the proof sponsors buy"],
             ["Result", "Score entered on the spot. A rating per sport (Elo) after 5 games sets the band.", "Fixes self-reported levels"],
             ["Reputation", "Reliability score visible to hosts; 3 no-shows in 30 days means a 2-week pause from slot games.",
              "Keeps slots reliable"],
             ["Formats that earn", "Hostel Wars season, inter-college cups, a Midnight League in exam week. These carry sponsor "
              "titles, prizes and sampling.", "Where Community Hub makes money"],
             ["Off campus", "Student off-peak rates at partner turfs (Rs 800-2,000 an hour [14]). Booking stays on the venue's "
              "own system or Hudle/Playo; a referral fee if agreed (ASSUMPTION).", "Do not rebuild booking (2)"],
             ["Safety", "Same-college default, women-only option, public venues only, report button on every game, anti-ragging "
              "policy, first-aid kit at Game Nights.", "One incident can end trust"]],
            [24, 104, 46]),
      ]
s.append(CondPageBreak(80 * mm))
s += [P("4.4 Events Hub", H3),
      table([["Step", "How it works in v2", "Why"],
             ["Intake", "<b>Society OS</b>: a society posts once and gets a listing, an Instagram-size card, RSVP, QR check-in and an "
              "attendee export. Competitions on Unstop or Devfolio are linked, not rebuilt.", "Saves societies work; real supply"],
             ["Verify", "Tier A, trusted society (3 clean events): auto-publish, spot check. Tier B, new society: a moderator checks "
              "the handle, poster and venue within 12 hours. Tier C, outside or paid event: organiser ID, venue confirmation and "
              "a call. UniWize never holds ticket money in the pilot.", "Speed where trust exists; care where it does not"],
             ["Publish", "Monday card plus a feed by date and category. 'Featured' is clearly labelled, at most 2 a week at launch.",
              "Keeps the featured board credible"],
             ["Attend", "RSVP, then a pass, then QR check-in at the door by a volunteer or the organiser.", "RSVP is not attendance [13]"],
             ["After", "Organiser report within 48 hours: RSVPs, check-ins, check-in rate, new vs repeat attendees, rating.",
              "Our best sales tool"],
             ["Quality", "Three strikes for fake or misleading listings; ratings shown.", "Lessons from Yik Yak and JuicyCampus [7]"]],
            [20, 110, 44]),
      P("4.5 Sponsors Hub", H3),
      P("Sponsors buy moments the other hubs already run. The product ladder follows the proof we can show."),
      table([["Stage", "What we sell", "Price anchor", "Proof we give"],
             ["1. Now to Feb", "(a) Brokered society and fest sponsorships for a commission. (b) Activations at UniWize moments: "
              "sampling at Game Nights, a Hostel Wars season title, prizes.",
              "Activation Rs 10-25K (Red FM's Delhi college activation is Rs 20-22K [15]; a fest stall Rs 20-30K [16]). "
              "Commission 10-20% (ASSUMPTION).", "Check-ins, samples handed out, photos, sign-ups"],
             ["2. Feb to Jun", "Student Pass offers with one-time codes; creator campaigns (Task 4); multi-college packages once "
              "DU colleges join.", "Rs 1,500 local campaign; Rs 10K+ package [32]", "Redemptions per code, cost per customer"],
             ["3. Later", "Native daily placements on a campus feed (the Fizz model).",
              "Only when most of a campus uses UniWize weekly [9]", "Clicks and actions"]],
            [20, 62, 52, 40]),
      Spacer(1, 3)]
s += [KeepTogether([P("<b>The money workflow, every deal</b>")] + numbered([
    "Monday lead list of 20 prospects; aim for 4 meetings and 1 proposal a week (ASSUMPTION rates; track them).",
    "Pitch with last month's proof: check-ins, a case study, photos.",
    "One-page agreement: deliverables, the metric and how it is counted, dates, price, payment terms, disclosure rules.",
    "Advance of 50-100% into the company account, never a personal UPI.",
    "Deliver through Community, Events or Creators; quality check before anything goes live.",
    "Report within 7 days: counts, screenshots, what we would change.",
    "Invoice (with GST once registered). Expect brands to deduct TDS and plan cash for it.",
    "Ask for the renewal on report day.",
]))]
s += [P("4.6 Creators Hub", H3),
      P("Task 4's plan stays the detailed playbook (20 founding creators by 31 October, 15-20 tracked campaigns in November). "
        "v2 adds four workflow rules:")]
s += bullets([
    "Creators amplify UniWize moments first (Game Nights, Hostel Wars, society events): credited work that also trains them.",
    "Track with one-time, per-student QR codes from the Student Pass, not shared coupon codes that get forwarded in groups.",
    "Every paid post carries a paid-partnership label in the video and the caption. Endorsement rules allow fines of Rs 10 "
    "lakh, up to Rs 50 lakh for repeats [23].",
    "Until a split-payout gateway is set up, UniWize sells campaigns as principal: it invoices the client and pays creators "
    "as vendors, so client money never sits in a personal account.",
])
s.append(CondPageBreak(95 * mm))
s += [P("4.7 Back office: the parts nobody sees until they fail", H3),
      table([["Area", "Workflow", "Source"],
             ["<b>Trust and safety</b>", "Published community rules; no anonymous posting; a report button on every game, event "
              "and group. A named grievance officer; complaints acknowledged within 24 hours and resolved within 15 days; "
              "impersonation and intimate-image complaints acted on within 24 hours. Ragging reports go to the college "
              "anti-ragging committee the same day.", "IT Rules 2021 [19]; UGC [20]"],
             ["<b>Data and consent</b>", "Consent notice at signup; collect only what a hub uses; sponsors see totals, never "
              "names. Under-18s get junior mode: no sponsor targeting, no offer tracking, excluded from individual-level "
              "reports, with a parental-consent flow built before May 2027. A written breach plan. Registration records kept "
              "180 days after an account is deleted.", "DPDP Act and Rules [17][18]; IT Rules [19]"],
             ["<b>Money and entity</b>", "Register an entity before the first sponsor rupee (a CA can advise between a sole "
              "proprietorship and a private limited company, which matters once investors come in). Company current account and "
              "payment links. GST is mandatory above Rs 20 lakh turnover for services and worth doing earlier if brands want "
              "input tax credit. TDS sits under section 393 of the Income-tax Act, 2025 since 1 April 2026. Aggregators that "
              "hold other people's money must be RBI-authorised, so when UniWize moves from principal to marketplace it uses a "
              "licensed gateway's split payouts (Razorpay Route: 0.25% per transfer).", "[21][22][24][25]"],
             ["<b>Ownership</b>", "Founders' agreement with vesting; IP assignment from everyone who writes code or makes content; "
              "short agreements for ambassadors and creators. Investors check these first.", "Common diligence practice"],
             ["<b>College relations</b>", "Work through societies and the student-welfare office. Ask DTU-IIF (65 active "
              "startups) about incubation. Never use college logos; 'Verified DTU student' is a factual badge.", "[30]"]],
            [26, 116, 32]),
      Spacer(1, 4),
      P("4.8 One data model: everything is a moment", H3),
      P("Every hub writes to the same two tables, Moment and Attendance. That is what makes hand-offs automatic: a sponsor buys "
        "moments, a creator amplifies moments, a report counts attendance. In the pilot each entity is a tab in one Google "
        "Sheet with these columns, so moving to a database later is a copy, not a redesign."),
      table([["Entity", "Key fields", "Used by"],
             ["Person", "college, verified_via, year, branch, hostel or day scholar, birth date (age band), sports {sport, band, "
              "rating}, interests, creator flag, consent flags", "All hubs"],
             ["Org", "type (society, club, business, brand, venue), trust tier, contacts", "Events, Sponsors"],
             ["Place", "name, on or off campus, sports, capacity, partner terms", "Community, Events"],
             ["<b>Moment</b>", "type (game, event, activation), host, place, start, capacity, band, sponsor, visibility", "All hubs"],
             ["<b>Attendance</b>", "person, moment, status (interested, joined, checked in, no-show), method (QR, host)", "All hubs"],
             ["Result", "moment, sides, score, rating changes, peer level check", "Community"],
             ["Offer, Redemption", "business, terms, one-time code per person, redeemed at, staff confirmation", "Sponsors, Creators"],
             ["Campaign", "client, deliverables, creators, linked moments and offers, agreed metric, price", "Sponsors, Creators"],
             ["Report", "moment or campaign, aggregates built automatically, screenshots", "Events, Sponsors"],
             ["Payment", "invoice, amount, GST, TDS, payout, status", "Back office"],
             ["Case", "reporter, type (safety, ragging, spam, data), severity, opened, acknowledged, closed", "Back office"]],
            [26, 118, 30], small=True),
      ]
s.append(CondPageBreak(95 * mm))

# ======== SECTION 5: pre-mortem
s += [P("5. Pre-mortem: how UniWize dies, so we can avoid it", H2),
      P("Assume it is October 2029 and UniWize has shut down. These are the most likely causes, ranked, each traced to the "
        "workflow step where it starts, with the earliest warning and what to do now."),
      table([["Cause", "How it happens", "Earliest warning", "What we do now"],
             ["<b>1. Never reached density</b>", "Four hubs, six sports and two campuses launch together, so every feed is thin. "
              "The first games do not fill, students go back to WhatsApp groups, no check-ins are recorded, sponsors see no "
              "proof, and the team loses heart by exam season.",
              "Slot fill under 70%, or under 40% of new users doing a real action in week 1, three weeks running",
              "One campus, two sports, two slots, house players (3.1). Close or merge any feed with under 10 items a week."],
             ["<b>2. Ran out of hours, then graduated</b>", "Manual work (moderation, hosting, sales, reports) needs about 93 "
              "hours a week and five students give 50-60. Tasks slip, exams stop everything twice a year, and the seniors who "
              "know how it works graduate in 2027-28 with nobody trained.",
              "Over 20% of weekly tasks slipping for 2 weeks; no junior owning a workflow by February 2027",
              "Sequence the hubs (3.2); juniors in every role; playbooks; automate the Monday card and reports first."],
             ["<b>3. Payers bought once</b>", "Sponsors paid for reach (RSVPs, views), saw few customers because RSVPs no-showed "
              "and coupon codes leaked, and did not renew. Revenue stayed at DTU levels, so there were no case studies to sell "
              "DU colleges or brands.",
              "Renewals under 30% across the first 5 clients; redemptions under 1% of local viewers",
              "Sell check-ins and redemptions with one-time codes; report within 7 days; ask for renewal on report day (4.5)."],
             ["<b>4. A safety or legal incident</b> (wildcard)", "Harassment at a matched game, or ragging in a UniWize group, "
              "goes viral. The college bars UniWize posters and societies pull out.",
              "Any report unanswered after 24 hours; no named grievance officer",
              "Back-office rules (4.7) live before the first public game."]],
            [27, 67, 38, 42]),
      Spacer(1, 6),
      ]

# ======== SECTION 6: gap register
G = [
    ("Join and verify", [
        ("G1", "Cold start: empty feeds on day one (v1 G1)", "Below about 50 weekly actives per sport even fixed slots fill under 90% of the time (3.1)", 25,
         "Team curates every DTU event for the Monday card; 2 fixed Game Nights with house players; launch with 5 societies on Society OS", "Any feed under 10 items a week"),
        ("G2", "Verification across colleges (v1 G14, revised)", "DU colleges issued college-domain email in 2026 [26]; SMS OTP costs Rs 0.10-0.45 [11]", 9,
         "College-email OTP first; ID-card photo checked within 12 hours as fallback; allowed-domain list per college", "Completion under 80%"),
        ("G3", "Under-18 users (new)", "DPDP: parental consent, no tracking or targeted ads for under-18s from 14 May 2027 [17]; up to Rs 200 crore [18]", 15,
         "Birth date at signup; junior mode; parental-consent flow built before May 2027", "Before the first signup"),
        ("G4", "Consent and sponsor data (v1 G16)", "DPDP notice and consent duties apply from May 2027 [17]", 12,
         "Plain consent notice; collect only what a hub uses; aggregates for sponsors; delete on request; breach plan", "Before the first sponsor report"),
    ]),
    ("Match and attend", [
        ("G5", "Density threshold (new)", "Ad-hoc games need about 145 weekly actives per sport for 90% fill; fixed slots about 49 (3.1)", 25,
         "2 sports x 2 slots; house players; mixed bands while small; any-time posting per sport only past about 150 weekly actives", "Slot fill under 80% for 2 weeks"),
        ("G6", "Self-reported skill is wrong (v1 G6)", "One wrong 'Pro' spoils a game for everyone", 12,
         "Rating per sport (Elo) after 5 recorded games; peer 'level about right?' check; games played shown", "2+ level complaints a week"),
        ("G7", "No-shows (v1 G7)", "Free events: 28% median no-show [13]", 15,
         "Overbook 25%; auto-waitlist; reliability score; 3 no-shows in 30 days pauses slot games for 2 weeks; reminder 2 hours before", "No-show rate over 15%"),
        ("G8", "Safety meeting strangers (v1 G3)", "Yik Yak declined amid bullying and threats; Fizz faced moderation and privacy criticism [7][8]", 15,
         "Same-college default; women-only option; public venues; report button on every game; 24-hour response; first-aid kit", "Any report unanswered after 24 hours"),
        ("G9", "Ragging through group features (new)", "UGC: harassing juniors in informal WhatsApp groups is ragging [20]", 10,
         "Anti-ragging policy in every group; 'report ragging' routes to the grievance officer and college committee; no senior-made fresher-only groups", "Before any group feature launches"),
        ("G10", "Overlap with Playo and Hudle (new)", "Playo claims 5M+ players with skill matching [1]; Hudle lists 2,000 venues in 60 cities [2]", 12,
         "Compete only on campus (free grounds, hostel courts, verified classmates, inter-hostel formats); partner for off-campus booking", "If the pitch drifts to 'Playo for students'"),
    ]),
    ("Events", [
        ("G11", "Fake or misleading events (v1 G4)", "Unmoderated campus platforms lost trust fast [7]", 12,
         "Three verification tiers; never hold ticket money for third-party events; 3 strikes; event ratings", "First complaint"),
        ("G12", "Moderator bottleneck (v1 G5)", "30 listings a week x 8 minutes is about 4 hours (ASSUMPTION)", 6,
         "Auto-publish trusted societies; twice-daily sweeps; 3 moderators on a rota", "Median approval over 12 hours"),
        ("G13", "RSVP inflation (new)", "28% median, often 50%, no-show for free events [13]", 15,
         "QR check-in at the door; RSVPs and check-ins reported side by side; sponsor deliverables priced on check-ins", "Check-ins under 0.65 of RSVPs"),
        ("G14", "Double posting for societies (new)", "Societies already post on Instagram and register on Forms, Unstop or Devfolio (team knowledge)", 12,
         "'Post once': listing, Instagram-size card, RSVP, QR check-in and attendee export from one form; link Unstop and Devfolio pages", "Under 70% of listings come from societies"),
        ("G15", "City events already owned (new)", "District (Rs 2,048 crore deal) and BookMyShow list city events [4]", 6,
         "Events Hub covers campus and society events; at most a short curated 'near campus' pick", "If anyone proposes scraping city listings"),
    ]),
    ("Keep them coming back", [
        ("G16", "WhatsApp leakage (v1 G2, reframed)", "Facebook Campus closed because students stayed in Groups [6]", 20,
         "Talk stays on WhatsApp; joins, results, rankings, passes and check-ins live on UniWize; every share card carries a join link", "Under 70% of games have a recorded result"),
        ("G17", "Messaging cost and fatigue (v1 G20, extended)", "Rs 0.8631 per marketing message; about Rs 1.3 lakh a month at 10K users and 3 a week [10]", 12,
         "Free broadcast; paid utility reminders only; at most 2 pushes a week; weekly digest", "Mutes or unsubscribes over 5% a week"),
        ("G18", "Exam and holiday seasonality (v1 G13)", "About 21 teaching weeks at DTU from now to June 2027 (3.4)", 12,
         "Exam mode; fest-season pushes; sponsor sales timed before fests", "Every phase planned on the calendar"),
        ("G19", "Wrong retention metric (new)", "Social apps keep 1.6% of Android installers at day 30 [12]", 9,
         "North star = verified real-world actions per week; 'active' means did something, not opened the app", "From week 1"),
    ]),
    ("Money", [
        ("G20", "Brands doubt results (v1 G9)", "A campus reel costs about 16x Meta per view, so it must win on conversion [32]", 16,
         "One-time per-student codes (Student Pass); metric and counting agreed before work; report within 7 days", "Any client asking 'did it work?' without an answer"),
        ("G21", "Small tickets at DTU (v1 G17)", "About Rs 40K in a good month across all hubs; about Rs 4 lakh a year (3.5)", 15,
         "Brokered deals and activations first; multi-college packages from January; fest-season inventory", "Any plan where a DTU-only line pays a salary"),
        ("G22", "Cash arrives late (new)", "Engifest is usually in February [29]; sponsors commit before fests (ASSUMPTION)", 12,
         "Sell February inventory in October-December; take advances; keep monthly costs near zero until Gate 2", "Under 20 qualified prospects by 15 November"),
        ("G23", "Selling impressions too early (new)", "Fizz sells native ads at a claimed ~95% campus penetration [9]; Meta reach is about Rs 115 per 1,000 [32]", 9,
         "Sell outcomes (check-ins, samples, redemptions) until a campus passes majority use", "If a deck leads with 'reach'"),
        ("G24", "Clients and creators go direct (v1 G11)", "Leakage studies range from almost none to about 24% of jobs [32]", 12,
         "Task 4 measures: protected payment, replacement creator, reports only we produce, rebook discount, non-circumvention clause", "Re-bookings through UniWize under 80%"),
        ("G25", "Money handling and tax (v1 G12, revised)", "RBI regulates aggregators holding others' money [21]; GST above Rs 20 lakh [25]; TDS under section 393 [24]", 12,
         "Company account before the first sponsor rupee; sell as principal until split payouts are set up; a CA sets up GST and TDS", "Before the first invoice"),
    ]),
    ("Run the team", [
        ("G26", "Not enough hours (v1 G18, quantified)", "About 93 person-hours a week needed vs 50-60 available (3.2, ASSUMPTION)", 20,
         "Sequence hubs; 8-10 juniors in defined roles; automate the Monday card and reports; written playbooks", "Over 20% of weekly tasks slip 2 weeks running"),
        ("G27", "Ownership and IP unclear (new)", "Several students write code and content; investors check entity and IP first", 12,
         "Entity; founders' agreement with vesting; IP assignment from every contributor; ambassador and creator agreements", "Before the next investor meeting"),
        ("G28", "Platform legal duties (new)", "IT Rules 2021: grievance officer, 24-hour acknowledgement, 15-day resolution, 180-day records [19]", 8,
         "Terms, privacy policy, named grievance officer, complaint log with timestamps", "Before any user-posted content goes public"),
        ("G29", "Undisclosed paid posts (Task 4 overlap)", "Disclosure needed in video and caption; Rs 10 lakh fines, Rs 50 lakh for repeats [23]", 8,
         "Paid-partnership label and #ad in every brief and contract; checked before posting", "Every campaign"),
        ("G30", "College permission and name use (v1 G15)", "Campus activity runs through societies and the welfare office; DTU-IIF backs 65 startups [30]", 9,
         "Work via societies; ask DTU-IIF about incubation; no college logos; factual 'Verified DTU student' badge", "Before posters or stalls"),
    ]),
    ("Grow", [
        ("G31", "DU is many colleges on its own calendar (v1 phase 3)", "DU autumn break 18-25 Oct, exams from 4 Dec, even semester from 1 Jan [27]", 9,
         "Start DU in January with one champion and 3 societies per college; reuse DTU templates; inter-college cups as the bridge", "January, after Gate 1"),
        ("G32", "Seniors graduate (v1 G18, part)", "Student teams turn over every year (ASSUMPTION)", 12,
         "A junior shadow for every role by February 2027; playbooks; handover checklists", "By February 2027"),
    ]),
]
s += [P("6. Gap register", H2),
      P("32 gaps grouped by workflow stage. Severity is likelihood (1-5) times impact (1-5): 20 or more is critical, 15-19 "
        "high, 10-14 medium. 'v1 Gx' marks a gap carried over from version 1. The ten most severe: G1, G5, G16, G26, G20, "
        "G3, G7, G8, G13, G21.")]
rows = [["ID", "Gap", "Evidence", "Severity", "Fix", "Act when"]]
for stage, items in G:
    rows.append([P(f"<b>{stage}</b>", THS), "", "", "", "", ""])
    for gid, gap, ev, sev, fix, when in items:
        rows.append([P(f"<b>{gid}</b>", TCS), P(gap, TCS), P(ev, TCS), sev_cell(sev), P(fix, TCS), P(when, TCS)])
gt = Table(rows, colWidths=[9 * mm, 30 * mm, 38 * mm, 15 * mm, 52 * mm, 30 * mm], repeatRows=1)
gstyle = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK),
          ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("TOPPADDING", (0, 0), (-1, -1), 2.4),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4), ("LEFTPADDING", (0, 0), (-1, -1), 2.6), ("RIGHTPADDING", (0, 0), (-1, -1), 2.6)]
for i, r in enumerate(rows):
    if i and r[1] == "":
        gstyle += [("SPAN", (0, i), (-1, i)), ("BACKGROUND", (0, i), (-1, i), HX("#f1f0ec"))]
gt.setStyle(TableStyle(gstyle))
gt.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, 0), "LS-B")]))
head = [Paragraph(h, THS) for h in rows[0]]
gt._cellvalues[0] = head
s += [gt]
s.append(CondPageBreak(95 * mm))

# ======== SECTION 7: metrics
s += [P("7. What we measure, and the targets", H2),
      P("One north star and a short list of inputs. Every target is a starting guess for the DTU pilot, anchored to a "
        "benchmark where one exists; replace them after Gate 1."),
      callout("<b>North star: verified real-world actions per week</b> = game check-ins + event check-ins + offer redemptions. "
              "It counts what actually happened, wherever the chat took place, and it is exactly what sponsors pay for."),
      Spacer(1, 4),
      table([["Stage", "Metric", "Pilot target", "Benchmark or reason"],
             ["Join", "Verified sign-ups per week, by channel", "About 45 a week (300+ by Gate 1)", "v1 target; Task 2's 1,000 in month one is the stretch"],
             ["Join", "Verification completion", "80%+", "Email OTP is near-instant"],
             ["Activate", "New users with a checked-in action within 7 days", "40%+", "v1 target kept"],
             ["Community", "Slot fill rate", "80%+", "Density model (3.1)"],
             ["Community", "No-show rate", "15% or less", "Free events median 28% [13]"],
             ["Community", "Games with a recorded result", "70%+", "The record layer (G16)"],
             ["Events", "Listings per week at DTU", "10 by week 3; 15 by Gate 1", "ASSUMPTION: 60-100 active societies"],
             ["Events", "Check-ins divided by RSVPs", "0.65+", "No-show benchmark [13]"],
             ["Events", "Median approval time", "12 hours or less", "v1 service level kept"],
             ["Retain", "Week-1 actives still active in week 4", "25%+", "Day-30 app retention is 1.6-3% [12]; real-world habits beat app opens"],
             ["Money", "Paying clients; renewals within 8 weeks", "3 clients; 40%+ renew", "Quant-study go/no-go [32]"],
             ["Money", "Redemptions as a share of local viewers", "2.6%+", "Quant-study break-even [32]"],
             ["Safety", "Reports acknowledged within 24 hours", "100%", "IT Rules [19]"],
             ["Team", "Planned weekly tasks done", "80%+", "Hours budget (3.2)"]],
            [20, 58, 38, 58]),
      Spacer(1, 4),
      P("<b>The weekly review</b> (Monday, 30 minutes): the north star against last week; the two worst inputs; one experiment "
        "for the week with a named owner; any tripwire from section 6 that fired."),
      ]

# ======== SECTION 8: plan
s.append(CondPageBreak(75 * mm))
s += [P("8. The next 20 weeks", H2),
      P("Dates follow the calendar in 3.4. Each gate is a real decision: pass and move on, or fix the loop before spending "
        "more effort."),
      table([["When", "Phase", "What happens"],
             ["13-18 Oct", "A. Prove density (week 1)", "Make the decisions in section 9. Start the entity and bank account. Build the "
              "Moments sheet. 48-hour sports poll. Recruit 6 house players and 3 moderators. Sign 5 societies to Society OS. "
              "Open the WhatsApp Channel. List 40 sponsor prospects for February."],
             ["19 Oct-15 Nov", "A. Prove density (weeks 2-5)", "Two Game Nights a week; Monday card every week; 10-15 listings a "
              "week; a 3-hostel Hostel Wars mini-season. Creator Hub founding cohort by 31 October and tracked campaigns from 1 "
              "November (Task 4). First brokered sponsorship or activation."],
             ["16-27 Nov", "A. Prove density (weeks 6-7)", "Measure everything, write two case studies, hold Gate 1 on 27 November."],
             ["<b>Gate 1, 27 Nov</b>", "", "<b>Pass if:</b> slot fill 80%+; 300+ verified students; 40%+ week-1 activation; 10+ "
              "listings a week; 1+ paying client. <b>If not:</b> fix the loop first; no app build."],
             ["28 Nov-18 Dec", "B. Exam mode", "One study-break game a week; content; playbooks; recruit juniors; write the app "
              "spec from the sheet."],
             ["19 Dec-11 Jan", "C. Build and sell", "Build the app (moments, check-in, ladder, Monday card, reports) as a web app; "
              "close February sponsors; recruit DU champions in 3 colleges; GST decision with a CA."],
             ["12 Jan-28 Feb", "D. Fest season and DU pilot", "Relaunch DTU on the app; Hostel Wars season 1 with a title sponsor; "
              "presence at Engifest; DU pilot in 3 colleges; Student Pass with 5 cafes."],
             ["<b>Gate 2, 28 Feb</b>", "", "<b>Pass if:</b> 1,500+ verified at DTU; 25%+ week-4 retention; 3+ paying clients and "
              "1+ renewal; each DU pilot college at Gate 1 numbers."]],
            [24, 36, 114]),
      ]
s.append(CondPageBreak(90 * mm))

# ======== SECTION 9: decisions
s += [P("9. Decisions for the team this week", H2),
      table([["Decision", "Recommendation", "Why"],
             ["What leads the launch?", "Community Game Nights plus the weekly Events card, at DTU only, until Gate 1",
              "Density (3.1) and hours (3.2)"],
             ["Which two sports and slots?", "Run a 48-hour poll. Default: badminton on Wednesday, football on Friday",
              "Small games fill fastest; one indoor, one outdoor (ASSUMPTION)"],
             ["What does Sponsors Hub sell first?", "Brokered society and fest sponsorships, and activations at our own moments. "
              "No ad placements yet", "Proof first; the Fizz evidence (2)"],
             ["Who registers the entity, by when?", "One named person; company account open by 15 November; no sponsor money "
              "into personal accounts", "G25"],
             ["Age rule", "18+ for sponsor targeting and offer tracking; junior mode below 18", "G3"],
             ["Owners", "One owner per hub, a named grievance officer, 8-10 juniors in defined roles", "G26, G28"],
             ["When to build the app?", "After Gate 1, during the winter break, from the sheet's structure", "3.2, 3.4"],
             ["When to start DU?", "January 2027", "DU calendar (3.4)"]],
            [40, 84, 50]),
      Spacer(1, 6),
      P("10. Sources", H2)]
SOURCES = [
    "Playo - Sports Community App, Apple App Store listing (developer claims), accessed Oct 2026. apps.apple.com/us/app/playo-sports-community-app/id1018786950",
    "Inc42, 'Sportstech startup Hudle bags $2.5 Mn', 21 Jul 2025. inc42.com/buzz/sportstech-startup-huddle-bags-2-5-mn",
    "exchange4media, 'Sports-tech platform Hudle acquires sports discovery platform Sportido', Mar 2023. exchange4media.com/digital-news/sports-tech-platform-hudle-acquires-sports-discovery-platform-sportido-125676.html",
    "MediaNama, 'Zomato acquires Paytm's ticketing business for Rs 2,048 crore', 22 Aug 2024. medianama.com/2024/08/223-zomato-acquires-paytms-ticketing-business-for-rs-2048-crore-to-expand-going-out-services/",
    "Inc42 company financials: Unstop (FY24, FY25). inc42.com/company/unstop/financials/",
    "TechCrunch, 'Facebook is shutting down its college student-only social network, Campus', 2 Mar 2022. techcrunch.com/2022/03/02/facebook-is-shutting-down-its-college-student-only-social-network-campus/",
    "Wikipedia, 'Yik Yak' (accessed Oct 2026); EdSurge, 'First came JuicyCampus, then Yik Yak...', 5 Feb 2021. edsurge.com/news/2021-02-05-first-came-juicycampus-then-yik-yak-now-new-anonymous-websites-are-growing-on-campuses",
    "TechCrunch, 'Insiders bet more on Fizz, a social network that has now bubbled up at 80+ college campuses', 10 Aug 2023. techcrunch.com/?p=2580587",
    "MediaPost, 'The Fizz Ad Biz: A Conversation With Teddy Solomon', 6 May 2025 (company claims). mediapost.com/publications/article/405653/",
    "Leminai, 'WhatsApp API new pricing 2026: Oct 1 changes and India rates' (citing Meta's rate card), accessed Oct 2026. leminai.com/whatsapp-api-new-pricing/",
    "Message Central, 'SMS OTP pricing in India 2026', 21 May 2026 (a provider's own comparison). messagecentral.com/blog/sms-otp-pricing-india",
    "Braze, 'Mobile app retention' (AppsFlyer data via Business of Apps, 2026). braze.com/resources/articles/mobile-app-retention",
    "PheedLoop, 'Event Data Lab Report #05: one in five registered attendees won't show up', 29 Apr 2026; Eventbrite UK, 'How to manage attendance at free events'. pheedloop.com/blog/event-data-lab-report-5",
    "Franchise India, 'Box cricket and turf business: setup cost, land and ROI', 24 Sep 2026. franchiseindia.com/insights/en/articles/box-cricket-turf-business-setup-cost-land-roi.59783",
    "The Media Ant, Red FM Delhi college activation rate card, accessed Oct 2026. themediaant.com/radio/red-fm-delhi-advertising/college-activation",
    "SIIB Pune, Ignisense 2025 official sponsorship proposal (organiser's claims), Jan 2025. siib.ac.in/wp-content/uploads/2025/01/Official-Sponsorship-Proposal-Ignisense-2025.pdf",
    "AMS Shardul, 'Enforcement of the DPDP Act and notification of the DPDP Rules', Nov 2025. amsshardul.com/insight/enforcement-of-the-dpdp-act-and-notification-of-the-dpdp-rules/",
    "Digital Personal Data Protection Act, 2023, Schedule (penalties). dpdpa.com/theschedule.html",
    "Trilegal, 'Information Technology Rules, 2021' (intermediary due diligence). trilegal.com/knowledge-repository/information-technology-rules-2021/",
    "Careers360 / PTI, 'Harassing juniors through informal WhatsApp groups to be treated as ragging: UGC', 9 Jul 2025. news.careers360.com/harassing-juniors-through-informal-whatsapp-groups-be-treated-ragging-ugc",
    "MediaNama, 'Explained: RBI Master Direction on payment aggregators', 16 Sep 2025. medianama.com/2025/09/223-explained-rbi-master-direction-payment-aggregators/",
    "Razorpay Docs, 'Route: transfers and related fees example'. razorpay.com/docs/payments/route/transfer-fees-example",
    "exchange4media, 'Influencers can be fined up to Rs 50 lakh for misleading consumers', Jan 2023 (Department of Consumer Affairs endorsement guidelines).",
    "Zoho Books Academy, 'Income Tax Act, 2025: complete guide to TDS and TCS changes (effective April 1, 2026)'. zoho.com/books/academy/in/taxes-and-compliance/income-tax-act-tds-tcs-updates-india.html",
    "The Munim, 'Voluntary GST registration in India' (threshold Rs 20 lakh for services). themunim.com",
    "SRCC notice, 'Creation of DU domain email IDs for first year students', 19 Apr 2026; Kalindi College notice on institutional email IDs (roll-number@kalindi.du.ac.in).",
    "Business Standard, 'DU releases academic calendar for 2026-27 session, classes from July 28', 2 Jul 2026.",
    "AcademicJobs, Delhi Technological University academic calendar 2026 (third-party, approximate); DTU examination date-sheet notices, exam.dtu.ac.in/DateSheet.htm",
    "Wikipedia, 'Engifest' (usually February; 1.5 lakh+ footfall in 2020), accessed Oct 2026.",
    "The Statesman, 'DTU-IIF creates around 1,000 jobs through start-ups', 21 Nov 2024.",
    "Lenny's Newsletter, 'The atomic network' (Andrew Chen, The Cold Start Problem). lennysnewsletter.com/p/atomic-network",
    "UniWize, 'Creators Hub: does the maths work?', quantitative feasibility study, Oct 2026 (uniwise/creators-hub/), which cites NIRF 2025 (DTU 12,247 students), Superads (Meta CPM) and the leakage studies.",
    "Kanal, 'WhatsApp Community vs Group: limits and how it works (2026)', citing the WhatsApp Help Center. getkanal.com/blog/community-guide-whatsapp",
]
for i, src in enumerate(SOURCES, 1):
    s.append(Paragraph(f"[{i}]&nbsp;&nbsp;{src}", SRC))
s += [Spacer(1, 6), P("Assumptions to replace first", H3),
      table([["Input", "Value used", "Where", "How to replace it"],
             ["Join odds per player: band, time, response", "60%; 15% ad-hoc or 45% slot; 30%", "3.1", "Log posts and joins for the first 20 games"],
             ["Share of DTU students playing a sport weekly", "About 8% (badminton example)", "3.1", "48-hour sports poll"],
             ["Team size and hours", "5 people x 10-12 hours a week", "3.2", "Ask the team; log hours for 2 weeks"],
             ["Hours per workflow", "Table in 3.2", "3.2", "Two-week time log"],
             ["Messaging pattern", "3 promos and 2 reminders a week", "3.3", "Actual send log"],
             ["Brokered-deal size and commission", "Rs 30K; 15%", "3.5", "First 3 deals"],
             ["Activation fee and cost", "Rs 20K; Rs 5K", "3.5", "First 2 activations"],
             ["Featured listing price; venue commission", "Rs 300; 10% of Rs 1,200", "3.5", "Test with 5 organisers and 3 turfs"],
             ["Sponsor pipeline rates", "20 prospects, 4 meetings, 1 proposal a week", "4.5", "Pipeline sheet"],
             ["Active societies at DTU", "60-100", "7", "Count from the welfare office list"]],
            [52, 50, 14, 58], small=True),
      Spacer(1, 4),
      P("Model and build scripts: uniwise/brainstorm/v2/workflow_src/ (workflow_model.py reproduces every modelled number in "
        "sections 3.1-3.5). Nothing here is legal or tax advice; confirm the entity, GST, TDS and DPDP steps with a CA or lawyer.",
        SMALL)]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm - 6, rightMargin=18 * mm - 6, topMargin=15 * mm, bottomMargin=18 * mm,
                        title="UniWize: the whole workflow, stress-tested (v2)", author="UniWize core team",
                        subject="Task 1 retry: overall workflow, gaps and fixes")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT)
