"""Build UniWize Task 5 v2 (new ideas & opportunities) as a PDF with reportlab.

Usage: python3 build.py OUTPUT.pdf
Citations are written as [[key]] or [[key1,key2]] and numbered by first appearance.
"""
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, ListFlowable, ListItem, PageBreak,
                                Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle, CondPageBreak)

OUT = sys.argv[1] if len(sys.argv) > 1 else "UniWize_Task5_New_Ideas_v2.pdf"

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/crosextra/"
pdfmetrics.registerFont(TTFont("Carlito", FD + "Carlito-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Carlito-Bold", FD + "Carlito-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Carlito-Italic", FD + "Carlito-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Carlito-BoldItalic", FD + "Carlito-BoldItalic.ttf"))
pdfmetrics.registerFontFamily("Carlito", normal="Carlito", bold="Carlito-Bold",
                              italic="Carlito-Italic", boldItalic="Carlito-BoldItalic")

# ---------------------------------------------------------------- colours
NAVY = colors.HexColor("#1F3A5F")
TEAL = colors.HexColor("#1C6E6F")
INK = colors.HexColor("#1E2329")
GREY = colors.HexColor("#5B6573")
RULE = colors.HexColor("#C9D3DE")
FILL = colors.HexColor("#EEF3F8")
FILL2 = colors.HexColor("#F7F9FB")
BOX = colors.HexColor("#E8F2F1")
WARN = colors.HexColor("#FFF6E8")

# ---------------------------------------------------------------- styles
def S(name, **kw):
    base = dict(fontName="Carlito", fontSize=10, leading=13.2, textColor=INK,
                alignment=TA_LEFT, spaceAfter=0, spaceBefore=0)
    base.update(kw)
    return ParagraphStyle(name, **base)

TITLE = S("title", fontName="Carlito-Bold", fontSize=22, leading=26, textColor=NAVY)
SUB = S("sub", fontSize=10, leading=13, textColor=GREY)
H1 = S("h1", fontName="Carlito-Bold", fontSize=15, leading=19, textColor=NAVY,
       spaceBefore=10, spaceAfter=4)
H2 = S("h2", fontName="Carlito-Bold", fontSize=12, leading=15, textColor=NAVY,
       spaceBefore=8, spaceAfter=3)
BODY = S("body", spaceAfter=4)
SMALL = S("small", fontSize=8.6, leading=11, textColor=GREY)
CELL = S("cell", fontSize=9, leading=11.4)
CELLB = S("cellb", fontName="Carlito-Bold", fontSize=9, leading=11.4)
HEAD = S("head", fontName="Carlito-Bold", fontSize=9, leading=11.4, textColor=colors.white)
LABEL = S("label", fontName="Carlito-Bold", fontSize=9, leading=11.4, textColor=NAVY)
IDEA = S("idea", fontName="Carlito-Bold", fontSize=12.5, leading=15.5, textColor=NAVY)
TAGS = S("tags", fontSize=8.8, leading=11.2, textColor=TEAL)
SRC = S("src", fontSize=8.0, leading=10.0)
BUL = S("bul", spaceAfter=2)

# ---------------------------------------------------------------- sources
SOURCES = {
    "bluelearn": ("Entrackr, 'Edtech startup Bluelearn shuts operations, to return 70% of capital', 21 Jul 2024",
                  ["https://entrackr.com/2024/07/edtech-startup-bluelearn-shuts-operations-to-return-70-of-capital"]),
    "gas": ("TechCrunch, 'Discord kills Gas, the anonymous compliments app it bought nine months ago', 19 Oct 2023",
            ["https://techcrunch.com/2023/10/19/discord-kills-gas-anonymous-compliments-app-bought-nine-months-ago"]),
    "bereal": ("Contrary Research, 'BeReal' company report",
               ["https://research.contrary.com/report/bereal"]),
    "bereal_wiki": ("Wikipedia, 'BeReal' (accessed Oct 2026)", ["https://en.wikipedia.org/wiki/BeReal"]),
    "hike": ("Storyboard18, 'Kavin Bharti Mittal reflects on Hike's shutdown: network effect too strong'",
             ["https://www.storyboard18.com/brand-makers/kavin-bharti-mittal-reflects-on-hikes-shutdown-network-effect-too-strong-india-tough-market-for-messaging-apps-79227.htm"]),
    "du_advisory": ("Careers360, 'DU makes it mandatory for colleges to get police permission to hold fests', 17 Apr 2023",
                    ["https://news.careers360.com/du-makes-it-mandatory-colleges-get-police-permission-hold-fests-ipcw-fest-ruckus"]),
    "moodi": ("Careers360, 'IIT Bombay cancels Mood Indigo pre-registrations, stops entry of outsiders amid crowd chaos', 17 Dec 2025",
              ["https://news.careers360.com/iit-bombay-cancels-mood-indigo-pre-registrations-stops-entry-outsiders-crowd-chaos-seedhe-maut-concert-sonu-nigam-vicky-kaushal"]),
    "satya": ("Newsgram, 'Satya Niketan building collapse', 7 Sep 2026; Wikipedia, '2026 Satya Niketan building collapse'",
              ["https://www.newsgram.com/delhi/2026/09/07/satya-niketan-building-collapse-delhi-du-students-dead",
               "https://en.wikipedia.org/wiki/2026_Satya_Niketan_building_collapse"]),
    "lg_audit": ("The Tribune, 'Delhi Govt orders safety audit of PG hubs within a week', 8 Sep 2026",
                 ["https://www.tribuneindia.com/news/delhi/delhi-govt-orders-safety-audit-of-pg-hubs-within-a-week/"]),
    "pg_bill": ("NewsBytes, 'New bill, structural audits: actions Delhi is taking post-PG collapse', 8 Sep 2026",
                ["https://www.newsbytesapp.com/news/india/proposed-bill-seeks-to-regulate-200-000-pgs-in-delhi/story"]),
    "parkrun": ("Wikipedia, 'Parkrun' (accessed Oct 2026)", ["https://en.wikipedia.org/wiki/Parkrun"]),
    "strava24": ("Athletech News, 'Strava 2024 fitness report highlights trends', Dec 2024",
                 ["https://athletechnews.com/strava-2024-fitness-report-highlights-trends"]),
    "unidays": ("BusinessCloud, 'UNiDAYS plots India growth with acquisition', 16 Feb 2022; FoneArena, 'Xiaomi and UNiDAYS lead student discount offerings in India'",
                ["https://businesscloud.co.uk/news/nottinghams-unidays-plots-india-growth-with-acquisition/",
                 "https://www.fonearena.com/blog/391432/xiaomi-unidays-student-discount-offerings-india.html"]),
    "snackpass": ("Business of Business, 'Kevin Tan on how Snackpass went from munchies fix for Yale students to $400 million valuation', 2021",
                  ["https://www.businessofbusiness.com/articles/exclusive-kevin-tan-on-how-snackpass-went-from-munchies-fix-for-yale-students-to-400-million-valuation/"]),
    "ch_study": ("UniWize internal: Creators Hub quantitative feasibility study, Oct 2026 (uniwise/creators-hub/ in the project files)", []),
    "wf_v2": ("UniWize internal: Task 1 v2 workflow model, section 3.1, Oct 2026 (uniwise/brainstorm/v2/UniWize_Workflow_v2.pdf in the project files)", []),
    "delhi325": ("TechStory, 'Student entrepreneurs to get Rs 325 crore support under new Delhi govt policy', 24 Feb 2026",
                 ["https://techstory.in/student-entrepreneurs-to-get-%e2%82%b9325-crore-support-under-new-delhi-govt-policy/"]),
    "dtu_iif": ("StartupGrants India, 'Delhi Technological University (DTU-IIF)' programme listing",
                ["https://www.startupgrantsindia.com/providers/delhi-technological-university"]),
    "sisfs": ("ClearTax, 'Startup India Seed Fund Scheme'", ["https://cleartax.in/s/startup-india-seed-fund-scheme"]),
    "playo": ("Indian Retailer, 'Decathlon India ties up with Playo to strengthen play-and-shop sports ecosystem', 16 Dec 2025",
              ["https://indianretailer.com/brandlicense/archives/news/licensing-news-decathlon-india-ties-playo-strengthen-play-and-shop-sports-ecosystem"]),
    "chegg": ("Fortune, 'Chegg layoffs: CEO Dan Rosensweig, poster child of AI, slashing staff', 28 Oct 2025",
              ["https://fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares"]),
    "aqi": ("Careers360, 'Delhi pollution: government orders schools, colleges to postpone sports events amid poor air quality', 21 Nov 2025",
            ["https://news.careers360.com/delhi-pollution-government-orders-schools-colleges-to-postpone-sports-events-amid-poor-air-quality"]),
    "fb_campus": ("TechCrunch, 'Facebook is shutting down its college student-only social network, Campus', 2 Mar 2022",
                  ["https://techcrunch.com/2022/03/02/facebook-is-shutting-down-its-college-student-only-social-network-campus/"]),
    "yikyak": ("Wikipedia, 'Yik Yak' (accessed Oct 2026)", ["https://en.wikipedia.org/wiki/Yik_Yak"]),
    "tinder": ("Entrepreneur, '1 billion matches later, Tinder can trace its growth to signing up sorority girls', 2015",
               ["https://www.entrepreneur.com/article/253165"]),
    "fizz": ("TechCrunch, 'Fizz, the anonymous Gen Z social app, adds a marketplace for college students', 3 Jul 2024",
             ["https://techcrunch.com/2024/07/03/fizz-the-anonymous-gen-z-social-app-adds-a-marketplace-for-college-students/"]),
    "handshake": ("Sacra, 'Handshake' company profile (revenue and valuation estimates)", ["https://sacra.com/c/handshake/"]),
    "handshake_ai": ("Sacra, 'Handshake: $1.1B/year Indeed for data labelers', 2026",
                     ["https://sacra.com/research/handshake-indeed-for-data-labelers/"]),
    "hercampus": ("Wikipedia, 'Her Campus' (accessed Oct 2026)", ["https://en.wikipedia.org/wiki/Her_Campus"]),
    "morningbrew": ("The Founder, 'Morning Brew: launching, scaling and selling a $75M media business'",
                    ["https://thefounder.substack.com/p/morningbrew"]),
    "hudle": ("BW Disrupt, 'Sports technology platform Hudle aims to bring people closer to their sport of choice'",
              ["https://bwdisrupt.com/article/sports-technology-platform-hudle-aims-to-bring-people-closer-to-their-sport-of-choice-175245"]),
    "unstop": ("Inc42, 'Unstop raises $5 Mn from Japan's Mynavi', 2 Aug 2023",
               ["https://inc42.com/buzz/unstop-raises-5-mn-japans-mynavi-students-freshers-jobs"]),
    "internshala": ("StartupFeed, 'upGrad acquires Internshala for ~Rs 100 crore', Feb 2026",
                    ["https://startupfeed.in/upgrad-acquires-internshala-for-%E2%82%B9100-crore-ronnie-screwvala-builds-indias-career-super-platform/"]),
    "smytten": ("YourStory, 'Smytten raises Rs 100 Cr led by Fireside, Roots Ventures', May 2022",
                ["https://yourstory.com/2022/05/funding-alert-smytten-raises-rs-100-cr-pre-series-b-fireside-ventures-root-ventures-startup"]),
    "partiful": ("CNBC via NBC DFW, 'Meet Partiful, the Gen Z party-planning staple', 19 Apr 2025",
                 ["https://www.nbcdfw.com/news/business/money-report/meet-partiful-the-gen-z-party-planning-staple-thats-taking-on-apple/3820670/"]),
    "dixon": ("Chris Dixon, 'Come for the tool, stay for the network', 31 Jan 2015",
              ["https://cdixon.org/2015/01/31/come-for-the-tool-stay-for-the-network"]),
    "chen": ("Lenny's Newsletter, 'The atomic network' (Andrew Chen, The Cold Start Problem)",
             ["https://lennysnewsletter.com/p/atomic-network"]),
    "gargi": ("The Wire (Livewire), 'Drunk men molested us: Gargi students recount mass assault during fest', 10 Feb 2020",
              ["https://livewire.thewire.in/livewire/drunk-men-molested-us-gargi-students-recount-mass-assault-during-fest/"]),
    "engifest": ("Wikipedia, 'Engifest' (accessed Oct 2026)", ["https://en.wikipedia.org/wiki/Engifest"]),
    "pg_rents": ("The Hitavada, 'Box-like rooms, steep rents: Satya Niketan's cramped PG maze', 8 Sep 2026",
                 ["https://www.thehitavada.com/Encyc/2026/9/8/box-like-rooms-steep-rents-satya-niketans-cramped-pg-maze.html"]),
    "miranda": ("Miranda House, 'Paying Guest Accommodation safety guide'",
                ["https://mirandahouse.ac.in/files/studentlife/Paying%20Guest%20Accommodation%20safety%20guide-2.pdf"]),
    "du_admissions": ("Careers360, 'DU UG admissions exceed 72,000 seats', 28 Nov 2025",
                      ["https://news.careers360.com/du-university-court-elects-seven-members-unopposed-ug-pg-admissions-exceed-72000-seats-rankings-recruitment-vc-yogesh-singh"]),
    "dpdp": ("Press Information Bureau, 'Digital Personal Data Protection Rules, 2025' explainer, Nov 2025",
             ["https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf"]),
    "naac553": ("SRM University AQAR page for NAAC metric 5.3.3 (example of what colleges submit)",
                ["https://srmuniversity.ac.in/aqar/criteria5_3_3.php"]),
    "naac_binary": ("Careers360, 'NAAC grades to be replaced by binary system, One Nation One Data', 8 Sep 2025",
                    ["https://news.careers360.com/naac-grade-binary-accreditation-anil-sahasrabudhe-university-one-nation-one-data-netf-nba-nirf-2025-ranking-klef-apaar-nep-iit-nit"]),
    "strava25": ("Fitt Insider, 'Run clubs reach record highs (Strava)', 2 Sep 2025",
                 ["https://insider.fitt.co/run-clubs-reach-record-highs-strava/"]),
    "decathlon_play": ("Retail4Growth, 'Decathlon lines up 175 events across 61 stores to support its new initiative Play', 13 Feb 2023",
                       ["https://www.retail4growth.com/news/decathlon-lines-up-175-events-across-61-stores-to-support-its-new-initiative-play-6186"]),
    "pickleball": ("The Week, 'How pickleball has become a social movement in India', 9 Aug 2025",
                   ["https://www.theweek.in/theweek/leisure/2025/08/09/pickleball-india-rise-social-movement.html"]),
    "wrapped": ("IBTimes, 'Record-breaking Spotify Wrapped 2025 sees 200M engage and 500M shares in a day', 5 Dec 2025",
                ["https://www.ibtimes.com/record-breaking-spotify-wrapped-2025-sees-200m-engage-500m-shares-day-3792059"]),
    "redbull": ("Esports.net, 'Red Bull Campus Clutch India sets new benchmark for LAN events in India', Oct 2023",
                ["https://www.esports.net/news/valorant/redbull-campus-clutch-sets-benchmark-for-lan-events-in-india"]),
    "gaming_prs": ("PRS Legislative Research, 'Bill summary: Promotion and Regulation of Online Gaming Bill, 2025', 21 Aug 2025",
                   ["https://prsindia.org/files/bills_acts/bills_parliament/2025/Bill_Summary-Online_Gaming_Bill_2025.pdf"]),
    "gaming_scc": ("SCC Online, 'Promotion and Regulation of Online Gaming Act 2025: scope, rules and penalties', 24 Aug 2025",
                   ["https://www.scconline.com/blog/post/2025/08/24/promotion-regulation-online-gaming-act-2025-legal-reform/"]),
    "gaming_rules": ("Khaitan & Co, 'ERGO: Online Gaming Rules', 17 Oct 2025",
                     ["https://www.khaitanco.com/sites/default/files/2025-10/ERGO%20-%20Online%20Gaming%20Rules%20-%20%2017%20October%202025.pdf"]),
    "mlh": ("MLH Guide, 'What is MLH?'", ["https://guide.mlh.com/overview/what-is-mlh"]),
    "amity": ("Amity University, 'Unifest'25 sponsorship details'", ["https://www.amity.edu/unifest/sponsorship.asp"]),
    "rbi_ppi": ("Indian Economic Service, Arthapedia, 'Pre-paid Payment Instruments (PPIs)'",
                ["https://ies.gov.in/arthapedia/concept/pre-paid-payment-instruments-ppis"]),
    "wa_meta": ("Meta for Developers, 'Pricing on the WhatsApp Business Platform'",
                ["https://developers.facebook.com/docs/whatsapp/pricing"]),
    "wa_india": ("MyOperator, 'WhatsApp per-message pricing effective July 1, 2025 (India rates)'",
                 ["https://support.myoperator.com/portal/en/kb/articles/whatsapp-has-shifted-to-per-message-pricing-effective-july-1-2025-based-on-message-categories-and-your-recipient-s-country-in-india-there-are-three-paid-categories"]),
    "qikink": ("PODVector, 'Qikink hoodie pricing for print on demand', Aug 2026",
               ["https://podvector.ai/articles/print-on-demand/costs-and-suppliers/qikink-hoodie-pricing-print-on-demand"]),
    "sscbs": ("Wikipedia, 'Shaheed Sukhdev College of Business Studies'",
              ["https://en.wikipedia.org/wiki/Shaheed_Sukhdev_College_of_Business_Studies"]),
    "bpit": ("Spoken Tutorial, BPIT academic centre listing (address)",
             ["https://spoken-tutorial.org/software-training/academic-center/509"]),
    "mait": ("District Magistrate (North West), Delhi, 'Colleges / Universities'",
             ["https://dmnorthwest.delhi.gov.in/public-utility-category/colleges/"]),
    "aditi": ("Wikipedia, 'Aditi Mahavidyalaya'", ["https://en.wikipedia.org/wiki/Aditi_Mahavidyalaya"]),
    "dtu": ("Wikipedia, 'Delhi Technological University' (2018-19 student count, hostel capacity)",
            ["https://en.wikipedia.org/wiki/Delhi_Technological_University"]),
    "delhi400": ("News On AIR, 'Delhi Govt approves Rs 400 crore start-up and incubation policy', 17 Jul 2026",
                 ["https://newsonair.gov.in/delhi-govt-approves-rs-400-crore-start-up-and-incubation-policy-to-promote-innovation-self-employment/"]),
    "it_rules": ("Stanford WILMap, 'Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021'",
                 ["https://wilmap.stanford.edu/entries/information-technology-intermediary-guidelines-and-digital-media-ethics-code-rules-2021"]),
    "gst_tcs": ("GST Council, 'FAQs on TCS under GST'", ["https://www.gstcouncil.gov.in/sites/default/files/2024-02/faqs_tcs.pdf"]),
}

ORDER = []  # keys in order of first citation


def num(key):
    if key not in SOURCES:
        raise KeyError("unknown source key: " + key)
    if key not in ORDER:
        ORDER.append(key)
    return ORDER.index(key) + 1


def cite(text):
    """Replace [[a,b]] with [n, m] (numbered by first appearance)."""
    def rep(m):
        keys = [k.strip() for k in m.group(1).split(",")]
        return "[" + ", ".join(str(n) for n in sorted(num(k) for k in keys)) + "]"
    # adjacent citations like [[a]][[b]] -> [[a,b]]
    text = text.replace("]][[", ",")
    text = re.sub(r"\[\[([^\]]+)\]\]", rep, text)
    return text


def P(text, style=BODY):
    return Paragraph(cite(text), style)


# ---------------------------------------------------------------- table helpers
def table(header, rows, widths, zebra=True, first_bold=False, font=CELL):
    data = []
    if header:
        data.append([Paragraph(h, HEAD) for h in header])
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            st = CELLB if (first_bold and i == 0) else font
            cells.append(Paragraph(cite(c), st))
        data.append(cells)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
    if zebra:
        start = 1 if header else 0
        for i in range(start, len(data)):
            if (i - start) % 2 == 1:
                style.append(("BACKGROUND", (0, i), (-1, i), FILL2))
    t.setStyle(TableStyle(style))
    return t


def box(flowables, bg=BOX, border=TEAL, width=None):
    width = width or CONTENT_W
    t = Table([[flowables]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 2.2, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def bullets(items, style=BUL):
    return ListFlowable(
        [ListItem(P(i, style), leftIndent=11) for i in items],
        bulletType="bullet", start="•", leftIndent=11, bulletFontName="Carlito",
        bulletFontSize=9, bulletOffsetY=0)


def numbered(items, style=BUL):
    return ListFlowable(
        [ListItem(P(i, style), leftIndent=14) for i in items],
        bulletType="1", leftIndent=14, bulletFontName="Carlito-Bold", bulletFontSize=9.5)


LEAD = []  # group heading + intro, kept on the same page as the group's first card


def idea(code, name, tags, rows):
    """rows: list of (label, text). Returns a KeepTogether card."""
    global LEAD
    head = LEAD + [P(f"{code}. {name}", IDEA), Spacer(1, 1), P(tags, TAGS), Spacer(1, 3)]
    LEAD = []
    data = [[Paragraph(lbl, LABEL), Paragraph(cite(txt), CELL)] for lbl, txt in rows]
    t = Table(data, colWidths=[27 * mm, CONTENT_W - 27 * mm])
    st = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BACKGROUND", (0, 0), (0, -1), FILL),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
        ("LINEABOVE", (0, 0), (-1, 0), 0.8, NAVY),
    ]
    for i, (lbl, _) in enumerate(rows):
        if lbl == "Watch out":
            st.append(("BACKGROUND", (1, i), (1, i), WARN))
    t.setStyle(TableStyle(st))
    return KeepTogether(head + [t, Spacer(1, 9)])


def h1(text):
    return [CondPageBreak(30 * mm), P(text, H1)]


# ---------------------------------------------------------------- page decoration
PAGE_W, PAGE_H = A4
LM = RM = 16 * mm
CONTENT_W = PAGE_W - LM - RM


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(LM, 12 * mm, PAGE_W - RM, 12 * mm)
    canvas.setFont("Carlito", 8)
    canvas.setFillColor(GREY)
    canvas.drawString(LM, 8 * mm, "UniWize  |  Task 5 v2: New ideas & opportunities  |  October 2026")
    canvas.drawRightString(PAGE_W - RM, 8 * mm, f"Page {doc.page}")
    canvas.restoreState()


# ================================================================ CONTENT
story = []

story += [
    P("UniWize: New Ideas &amp; Opportunities (v2)", TITLE),
    Spacer(1, 3),
    P("Task 5, deeper retry  |  UniWize core team  |  12 October 2026  |  DTU first, then the colleges next door, then the rest of DU", SUB),
    Spacer(1, 8),
    P("v1 gave 23 ideas. This version tests them against what really happened to campus startups in India and "
      "abroad, adds 10 new ideas, and picks five to try before the end of November. Numbers in brackets point to "
      "the sources at the end. Anything marked <b>assumption</b> has not been checked yet."),
]

story += h1("1. The short version")
story += [
    P("Campus apps usually die in one of three ways:"),
    bullets([
        "<b>Nobody pays.</b> Bluelearn grew to 250,000 members, mostly students, and raised about $4M, then shut "
        "down in July 2024, saying that building a venture-scale business with it was 'tough' [[bluelearn]].",
        "<b>The novelty fades.</b> Gas reached 1 million daily users within two months of launch; by September 2023 "
        "it was down to 2,900 downloads a month and was shut down [[gas]]. BeReal paid students per referral and fell "
        "from about 15 million daily users to 6 million within months [[bereal,bereal_wiki]].",
        "<b>WhatsApp wins.</b> Hike had 100 million users at its peak and closed in 2021; its founder said the "
        "network effect was 'too strong' [[hike]].",
    ]),
    Spacer(1, 3),
    box([P("So each idea here answers three questions: <b>who pays</b>, if not students; <b>what brings people "
           "back</b> every week or season; and <b>what it does that WhatsApp can't</b> (verify people, keep records, "
           "control entry, handle money). Section 2 shows which of the three each idea answers.",
           S("boxp", spaceAfter=0))]),
    Spacer(1, 4),
    P("Five bets to test in the next 30 days", H2),
]

story.append(table(
    ["Bet", "Why now", "Test (near-zero cost)", "Pass if"],
    [
        ["<b>Fest Gate</b>: verified passes and check-in for society events and fests (A1)",
         "DU has required pre-registration with college ID scans for events that admit outside students since April "
         "2023 [[du_advisory]]. IIT Bombay cancelled Mood Indigo pre-registrations after crowd chaos in Dec 2025 [[moodi]].",
         "Run sign-up and QR check-in for one DTU society event and one event at a nearby college.",
         "2 organisers ask to use it again; 300+ verified attendees."],
        ["<b>PG Report Card</b> (A2)",
         "A five-storey PG in Satya Niketan collapsed on 6 Sep 2026, killing seven people including DU students. The "
         "LG ordered a safety audit and a PG regulation bill is being drafted [[satya]][[lg_audit]][[pg_bill]].",
         "Publish a PG safety checklist; collect verified reviews of PGs around DTU and Rohini for two weeks.",
         "100 reviews covering 30+ PGs; 500 sign-ups from the page."],
        ["<b>UniWize Saturday</b>: a free weekly run or game, with your record kept in UniWize (B1)",
         "parkrun grew from 13 runners to 2,000+ weekly events, and every finish is saved to the runner's profile "
         "[[parkrun]]. Running clubs on Strava grew 59% in 2024 [[strava24]].",
         "Four Saturdays, same time and place, QR check-in, results posted in UniWize.",
         "Week-4 turnout at least week 1's; 40% come twice or more."],
        ["<b>Student Pass with 'gift a friend'</b> (C2)",
         "UNiDAYS covers national brands in India [[unidays]] but not the shops outside the gate. Snackpass reached 80% "
         "of Yale after letting users send rewards to friends [[snackpass]].",
         "5 cafes for two weeks; each pass holder can gift one friend an offer the cafe pays for.",
         "Redemption above the 2.6% go line from our Creators Hub study [[ch_study]]; 2 cafes willing to pay."],
        ["<b>Grant money before investor money</b> (D2)",
         "Delhi has committed Rs 325 crore to 5,000 student-led startups [[delhi325]]. DTU's incubator lists the "
         "Startup India Seed Fund, which grants up to Rs 20 lakh [[dtu_iif]][[sisfs]].",
         "Email DTU-IIF this week; check UniWize's incorporation and DPIIT status (the founder's call).",
         "One application submitted by 30 Nov 2026."],
    ],
    [36 * mm, 64 * mm, 44 * mm, CONTENT_W - 144 * mm],
))

story += [
    P("What changed since v1", H2),
    bullets([
        "Of v1's 23 ideas, 7 are upgraded into this version, 10 stay with small fixes, 2 are re-scoped, 2 are parked, "
        "1 is merged and 1 is dropped (section 6).",
        "Two v1 favourites are weaker than they looked. A skill ladder won't hold players on its own, because Playo "
        "(5M+ users) already offers player ratings [[playo]]. A notes and PYQ vault is a sign-up hook, not a business: "
        "Chegg cut 45% of its staff in October 2025, blaming AI and falling search traffic [[chegg]].",
        "The biggest new opening is safety. Delhi's fests must verify outside entrants [[du_advisory]] and the city is "
        "moving to regulate PGs [[pg_bill]]. Verified student identity, which UniWize needs anyway, is what both "
        "problems lack.",
        "Delhi's air shuts outdoor sport in winter: in Nov-Dec 2025 colleges were told to postpone physical sports "
        "competitions [[aqi]]. Every outdoor idea here has an indoor or online version for those months.",
    ]),
]

# ---------------------------------------------------------------- 2. at a glance
story += h1("2. All 18 ideas at a glance")
story.append(P("<b>Status</b>: Upgraded = taken from v1 and changed; New = not in v1. <b>Guards against</b> the three "
               "ways campus apps die: Pay = someone other than students pays; Habit = a weekly or seasonal reason to "
               "return; WhatsApp = does something WhatsApp can't. <b>Evidence</b>: Strong = direct evidence of the "
               "need; Medium = a close precedent elsewhere; Assumption = untested.",
               SMALL))
story.append(Spacer(1, 4))
GLANCE = [
    ["A1", "Fest Gate", "Upgraded (v1 #2)", "Sponsors; later large fests", "Pay, Habit, WhatsApp", "Strong"],
    ["A2", "PG Report Card", "Upgraded (v1 #14)", "Later, PGs that pass (verified listings)", "Pay, WhatsApp", "Strong (need)"],
    ["A3", "Fresher Guide 2.0", "Upgraded (v1 #1)", "Local businesses, clearly labelled", "Pay, Habit (yearly)", "Medium"],
    ["A4", "College office reports", "New", "Nobody at first; the prize is official backing", "WhatsApp", "Assumption"],
    ["B1", "UniWize Saturday", "New", "A monthly sponsor", "Pay, Habit, WhatsApp", "Strong (precedents)"],
    ["B2", "Campus Wrapped", "New", "Sponsor of the card frame", "Pay, Habit, WhatsApp", "Medium"],
    ["B3", "Derby Day before a league", "Upgraded (v1 #6)", "Title and category sponsors", "Pay, Habit (yearly)", "Medium"],
    ["B4", "Online cup, legal by design", "Upgraded (v1 #6)", "Sponsors", "Pay, Habit, WhatsApp", "Strong (legal)"],
    ["C1", "Fest League desk", "Upgraded (v1 #13)", "Brands (10-15% commission)", "Pay", "Medium"],
    ["C2", "Student Pass with 'gift a friend'", "Upgraded (v1 #9)", "Shops", "Pay, Habit, WhatsApp", "Medium"],
    ["C3", "Sampling at rituals", "Upgraded (v1 #11)", "D2C brands, per verified hand-out", "Pay, WhatsApp", "Medium"],
    ["C4", "Company Days", "New", "Employers", "Pay", "Medium"],
    ["C5", "Weekly campus digest", "New", "One sponsor slot per issue", "Pay, Habit", "Medium"],
    ["C6", "Merch drops, pre-order only", "New", "Students, for merch they already buy", "Pay", "Medium"],
    ["D1", "Rohini cluster as campus #2", "New", "Local businesses across 5 campuses", "Pay", "Medium"],
    ["D2", "Grant engine plus Campus Shark Tank", "New (absorbs v1 #21)", "Government schemes", "Pay", "Strong"],
    ["D3", "WhatsApp concierge", "New", "Nobody directly; drives sign-ups and returns", "Habit", "Medium"],
    ["D4", "Campus AI-data talent pool", "New", "AI-data companies", "Pay", "Strong trend, untested for us"],
]
story.append(table(["#", "Idea", "Status", "Who pays", "Guards against", "Evidence"], GLANCE,
                   [8 * mm, 45 * mm, 27 * mm, 47 * mm, 25 * mm, CONTENT_W - 152 * mm], first_bold=True))

# ---------------------------------------------------------------- 3. lessons
story += h1("3. What campus startups teach us")
story.append(P("How they died", H2))
story.append(table(
    ["Startup", "What happened", "Lesson for UniWize"],
    [
        ["Facebook Campus (2020-22)",
         "A college-only space inside Facebook that needed a college email. Its pilot reached 204 schools; Facebook "
         "closed it in March 2022, saying students were best served by Groups [[fb_campus]].",
         "'For college students' is not a product. Each UniWize feature must do one job better than a group chat."],
        ["Yik Yak (2013-17)",
         "Anonymous, location-based posts. Valued at over $350M within a year, then harassment, threats and school "
         "bans; downloads fell 76% in 2016 and it shut in 2017 [[yikyak]].",
         "No anonymous feeds. Verified identity is our safety feature."],
        ["Gas and tbh",
         "Gas reached 1M daily users in two months (2022); monthly downloads fell from 3.1M to 2,900 within a year and "
         "Discord shut it down. Facebook closed tbh in 2018, citing low usage [[gas]].",
         "A viral spike is not a habit. Plan the weekly reason to return before the launch stunt."],
        ["BeReal",
         "Paid students $30 per referral and $50 per download and review, and threw parties where entry meant "
         "installing and adding five friends. Daily users fell from about 15M (Oct 2022) to 6M (Mar 2023); it later "
         "partly recovered and sold for a reported EUR 500M [[bereal,bereal_wiki]].",
         "Paying per install buys a spike. Pay ambassadors for active users or revenue."],
        ["Hike (India)",
         "100M users at peak and a $1B+ valuation; closed in 2021. The founder: 'Network effect too strong' and "
         "'India is difficult to build a business model around messaging' [[hike]].",
         "Don't compete with WhatsApp on chat. Keep what WhatsApp can't do."],
        ["Bluelearn (India)",
         "A student community that began as a Telegram channel: 250,000 members and about $4M from Elevation and "
         "Lightspeed. Shut in July 2024, returning 70% of the money [[bluelearn]].",
         "Engagement is not revenue. Students are the audience; someone else must pay."],
    ],
    [30 * mm, 92 * mm, CONTENT_W - 122 * mm], first_bold=True))

story.append(P("What the survivors did", H2))
story.append(table(
    ["Startup", "What happened", "Lesson for UniWize"],
    [
        ["Tinder",
         "Seeded at USC; a co-founder then toured campuses pitching sorority chapters, then fraternities. Almost "
         "15,000 users by the end of the tour [[tinder]].",
         "Win the hard-to-get side through people who already gather it: society heads and team captains."],
        ["Snackpass",
         "Began with student deals at one pizza place; points you could send to friends made it social. 80% of Yale "
         "used it, and restaurants paid about a tenth of DoorDash's 30% [[snackpass]].",
         "Make rewards something you give a friend. Charge merchants a little, often."],
        ["Fizz",
         "Verified college emails; paid student moderators, then 4,000 volunteer moderators plus a safety team; "
         "240 colleges; a marketplace with 50,000 listings [[fizz]].",
         "Open feeds need moderation a small team can't afford. Avoid them."],
        ["Handshake",
         "Free for students; universities and employers pay; 1,600+ universities. It recently turned its student "
         "network into an AI-data business [[handshake,handshake_ai]].",
         "The verified student network is the asset that institutions and companies pay for."],
        ["Her Campus",
         "Student chapters at 380+ campuses; the company earns as a marketing and PR firm for brands [[hercampus]].",
         "A campus network sells as a youth marketing agency: Sponsors Hub plus Creators Hub, already proven."],
        ["Morning Brew",
         "A University of Michigan student newsletter (2015) that grew through ambassadors and referrals; a majority "
         "stake sold for a reported $75M in 2020 [[morningbrew]].",
         "A weekly campus digest is a media product sponsors pay for."],
        ["parkrun",
         "13 runners in 2004; now free weekly events at 2,000+ locations, paid for by sponsors and grants; every "
         "finish is saved to your barcode [[parkrun]].",
         "A fixed weekly ritual plus a personal record brings people back without ads."],
    ],
    [30 * mm, 92 * mm, CONTENT_W - 122 * mm], first_bold=True))

story.append(Spacer(1, 6))
story.append(KeepTogether([box([
    P("<b>Five rules behind these ideas</b>", S("bh", fontName="Carlito-Bold", textColor=NAVY, spaceAfter=3)),
    numbered([
        "<b>Students never pay to use UniWize.</b> Money comes from brands, shops, employers, organisers, "
        "institutions, grants, or products students already buy.",
        "<b>Rituals beat launches.</b> Same time, same place, every week or every season.",
        "<b>Own what WhatsApp can't:</b> verified identity, records and streaks, scarce slots, entry passes, money.",
        "<b>Density before reach.</b> Fill DTU, then the colleges next door (D1), then the rest of DU.",
        "<b>Safety is the product.</b> Verified students only, no anonymous feeds, consent for data, and nothing that "
        "looks like gambling or money-like points.",
    ]),
])]))

# ---------------------------------------------------------------- 4. incumbents
story += h1("4. Where others already are")
story.append(P("Most of what UniWize wants to do already has a funded player nearby. The ideas in section 5 go "
               "around them, not through them."))
story.append(table(
    ["Area", "Already there", "So UniWize should"],
    [
        ["Sports partners and venue booking",
         "Playo has 5M+ users and, since December 2025, Decathlon's playgrounds with community features including "
         "player ratings [[playo]]. Hudle covers Delhi NCR venues and sells software to venue owners [[hudle]].",
         "Not build booking or ratings as the hook. Partner for venues; win on college identity, rivalry and organised play."],
        ["Competitions, internships, jobs",
         "Unstop: about 6M students from 20,000+ colleges (2023) [[unstop]]. Internshala: 34M users but Rs 44.1 crore "
         "revenue in FY25, after 15 years [[internshala]].",
         "Not build a jobs board. Run company-sponsored activities instead (C4)."],
        ["Student discounts",
         "UNiDAYS: in India since 2021 with 1M+ members; bought India's student-verification startup [[unidays]].",
         "Leave national brands to them; own the 2 km around each campus (C2)."],
        ["Product sampling",
         "Smytten: 900+ brands and 10M users by 2022 [[smytten]].",
         "Offer what they can't: physical, verified, on-campus hand-outs (C3)."],
        ["Event invites",
         "Partiful (US) grew to about 500,000 monthly app users in early 2025 (Sensor Tower estimate) with invites "
         "sent by text message, and is still free [[partiful]].",
         "Make every game and event travel as a link that works without the app."],
    ],
    [34 * mm, 88 * mm, CONTENT_W - 122 * mm], first_bold=True))

# ---------------------------------------------------------------- 5. ideas
story += h1("5. The ideas")
story.append(P("Each card says what the idea is, the evidence behind it, a test the team can run this month, the "
               "number that counts as a pass, and what could go wrong."))

LEAD = [P("A. Door-openers: problems colleges and students must solve now", H2),
        P("These win distribution through institutions and gatekeepers, because each solves a problem someone "
          "is already being blamed for.")]

story.append(idea("A1", "Fest Gate",
    "Upgraded from v1 #2 (Society OS)  |  Who pays: sponsors, later large fests  |  Test cost: ~Rs 0  |  Evidence: Strong",
    [
        ("What", "Free sign-up pages, verified-student QR passes and gate check-in for society events and fests. "
                 "Organisers get what DU's rules ask for (a pre-registration list with college IDs and a headcount "
                 "against venue capacity) plus a short post-event report. Every pass doubles as a UniWize sign-up."),
        ("Evidence", "Since April 2023 DU has required police permission, pre-registration and scanned college ID "
                     "cards for events that admit outside students, with outside registrations kept below venue "
                     "capacity [[du_advisory]]. Weak entry control has caused real harm: in 2020, men got into Gargi "
                     "College's fest without passes and harassed students [[gargi]]. In December 2025 IIT Bombay "
                     "cancelled Mood Indigo pre-registrations and stopped outsider entry after crowds jammed the gate "
                     "[[moodi]]. Engifest alone drew 1.5 lakh+ people in 2020 [[engifest]]. This is the 'come for the "
                     "tool, stay for the network' pattern [[dixon]]."),
        ("Test this month", "Google Form, a QR generator and a phone scanner at one DTU society event and one event "
                            "at a nearby college. Time each entry."),
        ("Pass if", "2 organisers ask to use it again; 300+ verified attendees; under 20 seconds per entry "
                    "(assumption-level target)."),
        ("Stretch", "One shared verified pass for outside students across several DU fests in the Feb-Mar season."),
        ("Watch out", "UniWize runs lists and check-in, never security. Keep only 'verified', college and year; "
                      "delete ID images after the event [[dpdp]]."),
    ]))

story.append(idea("A2", "PG Report Card",
    "Upgraded from v1 #14 (PG finder)  |  Who pays: later, PGs that pass  |  Test cost: Rs 0  |  Evidence: Strong for the need",
    [
        ("What", "Students who live in a PG answer a fixed checklist: second exit, fire extinguishers, number of "
                 "floors, deposit returned on time, water, food, owner behaviour, curfew. Each PG gets a simple report "
                 "card, owners can reply, and once the government's PG register exists its registration status sits "
                 "next to the card."),
        ("Evidence", "On 6 September 2026 a five-storey boys' PG in Satya Niketan collapsed, killing seven people "
                     "including DU students [[satya]]. The LG ordered a structural audit of buildings in PG hubs within "
                     "a week and a committee to hear PG students' grievances [[lg_audit]]. A draft bill would require "
                     "PG registration, safety clearances and a government listing portal, and cap deposits at three "
                     "months' rent [[pg_bill]]. Students there pay Rs 10,000-25,000 a month [[pg_rents]], and colleges "
                     "already hand out PG safety advice [[miranda]]."),
        ("Test this month", "Week 1: publish a 'check before you rent' list and a verified review form. Weeks 2-3: "
                            "collect reviews around DTU, Rohini and Bawana. Publish per-PG cards only after someone "
                            "with legal training has looked at the format."),
        ("Pass if", "100 verified reviews covering 30+ PGs; 500 sign-ups from the checklist page."),
        ("Stretch", "Offer the district committee a ready channel for PG students' complaints [[lg_audit]]."),
        ("Watch out", "Never call a building safe: we can't certify structures. Publish facts students can see, "
                      "moderate before publishing, give owners a right to reply, and show reviews without the "
                      "reviewer's name (verified to us, hidden from owners). Keep the tone respectful: this exists "
                      "because people died."),
    ]))

story.append(idea("A3", "Fresher Guide 2.0",
    "Upgraded from v1 #1  |  Who pays: local businesses, clearly labelled  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "v1's Fresher Survival Guide, now with the PG checklist, Fest Gate passes and 'find your first game' "
                 "built in. Main launch in the 2027 admissions season; a small version now for second-years and "
                 "lateral entrants."),
        ("Evidence", "DU alone admitted 72,230 undergraduates across 69 colleges in 2025-26 [[du_admissions]]: a new "
                     "cohort every year that needs housing, food, friends and games at once."),
        ("Test this month", "DTU version, with one share link per channel so sign-ups can be counted."),
        ("Pass if", "1 in 5 readers sign up (assumption)."),
        ("Watch out", "Some freshers are 17. Under the DPDP Rules (notified 14 November 2025 and phased in over 18 "
                      "months), processing a child's data (under 18) needs verifiable parental consent [[dpdp]]. Ask "
                      "date of birth and keep under-18s read-only until that is solved."),
    ]))

story.append(idea("A4", "College office reports",
    "New  |  Who pays: nobody at first; the prize is official backing  |  Test cost: Rs 0  |  Evidence: Assumption",
    [
        ("What", "Turn verified check-ins into ready-made activity reports (event, date, attendees, photos) for a "
                 "college's IQAC or student-welfare office. In return, ask for official circulars and noticeboard space."),
        ("Evidence", "NAAC metric 5.3.3 counts the sports and cultural events an institution organises each year, "
                     "with supporting documents [[naac553]]. NAAC is moving to a binary system with one national data "
                     "portal [[naac_binary]], so what colleges must submit may change."),
        ("Test this month", "One 15-minute meeting with DTU's IQAC or Dean of Student Welfare office, with a sample "
                            "report from a Fest Gate event."),
        ("Pass if", "One office agrees to circulate UniWize or co-run a pilot."),
        ("Watch out", "The pain is our guess until an IQAC coordinator confirms it."),
    ]))

LEAD = [P("B. Rituals: reasons to come back every week", H2),
        P("Chat will always drift to WhatsApp. Records, streaks and scarce slots don't. Each ritual creates "
          "something only UniWize holds.")]

story.append(idea("B1", "UniWize Saturday",
    "New (builds on Task 2's Game Night)  |  Who pays: a monthly sponsor  |  Test cost: Rs 500-2,000 (water, cones, first aid)  |  Evidence: Strong",
    [
        ("What", "Every Saturday morning, same place: a free 5 km run or walk, or an open game, with QR check-in. "
                 "Every finish lands on your UniWize record: times, streaks, a '25 Saturdays' badge. People chat on "
                 "WhatsApp; their record lives in UniWize."),
        ("Evidence", "parkrun started with 13 runners in 2004 and now runs free weekly events at 2,000+ locations, "
                     "funded by sponsors and grants; each finish is linked to the runner's barcode [[parkrun]]. On "
                     "Strava, running clubs grew 59% in 2024; 66% of Gen Z made friends through fitness groups and 1 "
                     "in 5 met dates through group activities [[strava24]]. Club creation kept rising in 2025 (4x year "
                     "on year in the US) [[strava25]]. Decathlon runs community sports events and now partners with "
                     "Playo, which makes it a natural sponsor [[decathlon_play,playo]]. Our own Task 1 v2 model agrees: "
                     "a game that needs two more players fills 9 times in 10 with about 49 weekly-active players when "
                     "it runs in a fixed weekly slot, against about 145 when games can be posted for any time [[wf_v2]]."),
        ("Test this month", "Four Saturdays at DTU's ground (with permission), starting 17 or 24 October."),
        ("Pass if", "Week-4 turnout at least week 1's; 40% come twice or more; one sponsor pays by week 6."),
        ("Winter plan", "In Nov-Dec 2025 Delhi told colleges to postpone physical sports competitions because of the "
                        "air [[aqi]]. Check AQI every Friday; above 300, move indoors (badminton, table tennis, chess) "
                        "or to the online cup (B4). A 'learn pickleball' morning on an indoor court is a good variant: its "
                        "national association claims 5 lakh+ active players [[pickleball]]."),
        ("Watch out", "Water, first aid and route marshals; timings and routes that women feel safe with."),
    ]))

story.append(idea("B2", "Campus Wrapped",
    "New  |  Who pays: a sponsor for the card frame  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "At semester end everyone gets a shareable story card: games played, events attended, top teammate, "
                 "favourite sport, branch rank."),
        ("Evidence", "Spotify Wrapped 2025 drew 200 million engaged users and 500 million shares in about 24 hours "
                     "[[wrapped]]. People share stories about themselves."),
        ("Test this month", "Build the template now; send cards to pilot users in December from the tracking sheet."),
        ("Pass if", "30% of recipients share; every 3 shares bring 1 sign-up (assumption)."),
        ("Watch out", "Opt-in only; no rankings that shame anyone."),
    ]))

story.append(idea("B3", "Derby Day before a league",
    "Upgraded from v1 #6  |  Who pays: title and category sponsors  |  Test cost: Rs 0 to pitch  |  Evidence: Medium",
    [
        ("What", "Instead of a full inter-college league, one annual rivalry day (DTU vs NSUT, or DTU vs the Rohini "
                 "colleges) across five sports and one esports match, sold as a single sponsor property."),
        ("Evidence", "Brands already pay for college competition directly: Red Bull ran Campus Clutch India from "
                     "college qualifiers to a national LAN final in 2023 [[redbull]]. One date is easier to sell than "
                     "a season (assumption)."),
        ("Test this month", "Pitch both colleges' sports secretaries and student councils for a date in February or "
                            "March, outside the smog months [[aqi]]."),
        ("Pass if", "Both colleges agree and one sponsor commits before the date is announced."),
        ("Watch out", "Crowd control (use Fest Gate), venue permissions and injury cover."),
    ]))

story.append(idea("B4", "Online cup, legal by design",
    "Upgraded from v1 #6  |  Who pays: sponsors  |  Test cost: Rs 0  |  Evidence: Strong (legal)",
    [
        ("What", "v1's online chess or BGMI cup, with free entry and sponsor-funded prizes. It is also the winter "
                 "version of the Saturday ritual."),
        ("Evidence", "The Online Gaming Act 2025 (assent 22 August 2025) bans online money games, meaning games where "
                     "users pay money expecting to win money, whatever the skill involved. Offering one can mean up to "
                     "3 years in prison or a Rs 1 crore fine [[gaming_prs,gaming_scc]]. Registered e-sports may charge "
                     "registration fees and award prizes, but registration needs recognition under the National Sports "
                     "Governance Act [[gaming_scc,gaming_rules]]."),
        ("Test this month", "A free 16-team cup."),
        ("Pass if", "16 teams sign up within 7 days; one sponsor funds the prize."),
        ("Watch out", "No 'entry fee for a cash prize' format, and no in-app coins that turn into money, without a "
                      "lawyer's sign-off."),
    ]))

LEAD = [P("C. Money that doesn't depend on students paying for UniWize", H2),
        P("Students are the audience. These lines charge brands, shops, employers and organisers, or sell students "
          "things they already buy.")]

story.append(idea("C1", "Fest League desk",
    "Upgraded from v1 #13  |  Who pays: brands (10-15% commission)  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "UniWize becomes the sponsorship desk for 5-10 small and mid-size Delhi fests and hackathons that "
                 "can't land sponsors alone: one deck, one contract and one report for the brand."),
        ("Evidence", "Major League Hacking runs 200+ student hackathons a year, reaching 65,000+ students, under one "
                     "league brand [[mlh]]. NCR fests publish asking prices of Rs 20-50 lakh per sponsor tier (Amity "
                     "Unifest 2025) [[amity]], so even slices of smaller fests are worth selling."),
        ("Timing", "Engifest runs in February [[engifest]] and many DU fests fall in February-March; brand budgets "
                   "for them are likely set between November and January (both assumptions), so outreach starts now."),
        ("Test this month", "Sign 3 fest teams to a shared deck by 15 November; pitch 10 brands by 15 December."),
        ("Pass if", "One paid deal by 31 January 2027."),
        ("Watch out", "Put deliverables in writing; never sell a fest that lacks confirmed dates and permissions."),
    ]))

story.append(idea("C2", "Student Pass with 'gift a friend'",
    "Upgraded from v1 #9  |  Who pays: shops  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "Verified students get offers at shops within 2 km of campus. The twist: once a week a pass holder "
                 "can send one friend a free chai or a discount, paid for by the shop as the cost of a new customer. "
                 "Every redemption is logged."),
        ("Evidence", "Snackpass began as student deals at one pizza place; adding points users could send to friends "
                     "turned it into a social product used by 80% of Yale students, and restaurants paid about a tenth "
                     "of DoorDash's 30% [[snackpass]]. UNiDAYS has run verified student discounts in India since 2021 "
                     "and has over 1 million members here, but works with national brands [[unidays]]."),
        ("Test this month", "5 cafes near DTU for two weeks."),
        ("Pass if", "More than 2.6% of local students who see an offer redeem it (the go line from our Creators Hub "
                    "study) [[ch_study]]; 30% of redemptions come from gifts; 2 cafes willing to pay."),
        ("Watch out", "Keep points as status and perks. If points become money-like (bought with cash, or spendable "
                      "as value across partner shops), they may fall under RBI's prepaid payment rules [[rbi_ppi]]."),
    ]))

story.append(idea("C3", "Sampling at rituals",
    "Upgraded from v1 #11  |  Who pays: D2C brands, per verified hand-out  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "Brands pay per verified hand-out at UniWize Saturday, Fest Gate entry and Derby Day. Each hand-out is "
                 "a QR scan, so the brand gets proof of who (college, year), where and when."),
        ("Evidence", "Smytten built a business on brands paying for product trials: 900+ brands and 10 million users "
                     "by 2022 [[smytten]]."),
        ("Test this month", "One brand, 300 samples at one event, priced per scan."),
        ("Pass if", "The brand books again."),
        ("Watch out", "Share totals with brands, not personal details, unless a student opts in [[dpdp]]."),
    ]))

story.append(idea("C4", "Company Days",
    "New  |  Who pays: employers  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "Startups and companies sponsor a hackathon, a sports day or a 'play with our engineers' match to "
                 "meet students for hiring. UniWize runs it and hands over a list of students who opted in."),
        ("Evidence", "Handshake is free for students; universities pay about $8,000 a year, and employers can use a free "
                     "tier but pay $15,000 or more for premium packages [[handshake]]. In India, Internshala's employers pay for listings and premium packages "
                     "[[internshala]], and companies sponsor competitions on Unstop [[unstop]]. The ceiling is real, "
                     "though: Internshala made Rs 44.1 crore in FY25 after 15 years [[internshala]]."),
        ("Test this month", "Ask 5 Delhi NCR startups whether they would pay Rs 10,000-25,000 for a hiring-focused "
                            "event at DTU (the price is an assumption)."),
        ("Pass if", "One paid event this semester."),
        ("Watch out", "Check DTU's training and placement rules before approaching companies."),
    ]))

story.append(idea("C5", "Weekly campus digest",
    "New  |  Who pays: one sponsor slot per issue  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "Grow Task 2's weekly 'DTU This Week' card into a newsletter and WhatsApp Channel: events, open "
                 "games, PG alerts, deals and one sponsor slot. Later, one edition per campus."),
        ("Evidence", "Morning Brew began in 2015 as a student newsletter at the University of Michigan, grew through "
                     "ambassador and referral programmes, and sold a majority stake for a reported $75M in 2020 "
                     "[[morningbrew]]. Her Campus turned 380+ student chapters into a marketing and PR business for "
                     "brands [[hercampus]]."),
        ("Test this month", "Start 8 weekly issues."),
        ("Pass if", "1,000 subscribers and one paid slot by issue 8 (assumption targets)."),
        ("Watch out", "Marketing messages through the WhatsApp Business API cost about Rs 0.86 each in India, while "
                      "replies to students who message first are free for 24 hours [[wa_meta,wa_india]]. Broadcast "
                      "through the Channel; use the API only for replies."),
    ]))

story.append(idea("C6", "Merch drops, pre-order only",
    "New  |  Who pays: students, for merch they already buy  |  Test cost: Rs 0 (pre-orders fund printing)  |  Evidence: Medium",
    [
        ("What", "Limited hoodies and tees for societies, fests and branches, designed by Creators Hub designers and "
                 "sold on pre-order, so there is no stock risk."),
        ("Evidence", "Print-on-demand supplier Qikink has no minimum order; an oversized hoodie with an A4 print costs "
                     "about Rs 980 delivered at August 2026 prices [[qikink]]. At Rs 1,299-1,499 that leaves roughly "
                     "Rs 300-500 a piece before payment fees (our calculation)."),
        ("Test this month", "One drop with one society, with a 7-day pre-order window."),
        ("Pass if", "50 pre-orders."),
        ("Watch out", "Order one sample before selling; sort out GST and invoices once volumes grow."),
    ]))

LEAD = [P("D. Bigger bets", H2), P("Cheap to test, bigger upside, more uncertainty.")]

story.append(idea("D1", "The Rohini cluster as campus #2",
    "New  |  Who pays: local businesses, now reaching several campuses  |  Test cost: Rs 0  |  Evidence: Medium",
    [
        ("What", "Make the second campus the colleges around DTU instead of North Campus: SSCBS and Aditi "
                 "Mahavidyalaya (DU), and BPIT and MAIT (IP University) [[sscbs,aditi,bpit,mait]]. Shared turfs, PGs, "
                 "cafes and metro lines mean one set of partners serves five campuses."),
        ("Evidence", "Andrew Chen's 'atomic network' is the smallest network that can stand on its own: build a few, "
                     "then copy them [[chen]]. Tinder grew campus by campus through the groups that already gathered "
                     "students [[tinder]]. DTU's hostels hold about 2,700 places against roughly 15,000 students "
                     "(2018-19 count), so most DTU students already live and spend around Rohini and Bawana [[dtu]]."),
        ("Test this month", "Find one champion and one society in each of the four colleges; invite them to Fest Gate "
                            "and UniWize Saturday."),
        ("Pass if", "2 of the 4 colleges run at least one activity on UniWize by January."),
        ("Watch out", "Travel times are our assumption; check them on a map. A cluster also makes the multi-campus "
                      "package from the Creators Hub study sellable sooner [[ch_study]]."),
    ]))

story.append(idea("D2", "Grant engine plus Campus Shark Tank",
    "New (absorbs v1 #21)  |  Who pays: government schemes  |  Test cost: Rs 0  |  Evidence: Strong",
    [
        ("What", "Fund growth with non-dilutive money, and run v1's Campus Shark Tank as the front door for other "
                 "student founders applying to the same schemes. That makes UniWize the hub for student founders "
                 "across Delhi."),
        ("Evidence", "Delhi has committed Rs 325 crore to 5,000 student-led startups over five years, an average of Rs "
                     "6.5 lakh each (our calculation) [[delhi325]]. The wider Delhi Start-up and Incubation Policy (Rs "
                     "400 crore over five years) starts with 11 state universities [[delhi400]]; DTU is a Delhi state "
                     "university, so it should be in the first group (to check). DTU-IIF lists the Startup India Seed "
                     "Fund Scheme [[dtu_iif]], which grants up to Rs 20 lakh for proof of concept to DPIIT-recognised "
                     "startups incorporated in the last two years [[sisfs]]."),
        ("Test this month", "Email dtuiif@dtu.ac.in this week; confirm incorporation and DPIIT status."),
        ("Pass if", "One application submitted by 30 November 2026."),
        ("Watch out", "Per-startup amounts and deadlines aren't in the news reports, so confirm them with the "
                      "incubator. Applying is the founder's decision."),
    ]))

story.append(idea("D3", "WhatsApp concierge",
    "New (builds on Aditya's AI FAQ bot and v1 #4)  |  Who pays: nobody directly; it drives sign-ups and returns  |  Test cost: Rs 0 (manual first)  |  Evidence: Medium",
    [
        ("What", "One WhatsApp number that answers 'who needs a fourth for badminton tonight?', 'what's on this "
                 "weekend?' or 'PGs near DTU with good reviews?' from UniWize's own data, always with a link "
                 "back into UniWize."),
        ("Evidence", "Meta has charged per message since 1 July 2025, but replies to chats that a user starts are free "
                     "within a 24-hour window [[wa_meta]]. Hike's lesson is not to build a rival chat app [[hike]]; "
                     "this uses WhatsApp as the front door instead."),
        ("Test this month", "Two weeks of a team member answering by hand before any AI is built."),
        ("Pass if", "30+ questions a day, half from people who asked before (assumption)."),
        ("Watch out", "No unprompted broadcasts; store only what's needed to answer."),
    ]))

story.append(idea("D4", "Campus AI-data talent pool",
    "New  |  Who pays: AI-data companies  |  Test cost: Rs 0  |  Evidence: Strong trend, untested for us",
    [
        ("What", "AI labs pay for expert human data such as coding evaluations, reasoning tasks and Indian-language "
                 "work. UniWize recruits and vets DTU's engineering students as a pool for AI-data companies, for a "
                 "referral or management fee."),
        ("Evidence", "Handshake turned its student network into a data-labelling business worth about $950M in "
                     "annualised gross revenue by April 2026, 86% of its revenue (Sacra estimates) [[handshake_ai]]."),
        ("Test this month", "Contact 3 AI-data companies hiring in India and ask for referral or managed-team terms."),
        ("Pass if", "One signed referral agreement."),
        ("Watch out", "This is B2B sales: try it only if someone on the team has contacts. Be open about pay; no "
                      "unpaid trial work."),
    ]))

# ---------------------------------------------------------------- 6. v1 re-score
story += h1("6. What happened to v1's 23 ideas")
V1 = [
    ["1", "Fresher Survival Guide", "Upgraded (A3)", "Adds the PG checklist and Fest Gate; handles under-18 consent [[dpdp]]."],
    ["2", "Society OS", "Upgraded (A1)", "Reframed around DU's entry rules, which makes it a must-have for organisers [[du_advisory]]."],
    ["3", "College franchise teams", "Keep, change pay", "Pay on active users or revenue, not sign-ups; BeReal shows per-install pay buys spikes [[bereal]]."],
    ["4", "Meet them on WhatsApp first", "Keep", "Becomes the concierge (D3); broadcast via Channels, API only for replies [[wa_meta]]."],
    ["5", "Campus ranked ladder (ELO)", "Re-scoped", "An ingredient, not the hook: Playo already has ratings [[playo]]; a personal record matters more [[parkrun]]."],
    ["6", "Inter-college weekend league", "Upgraded (B3, B4)", "Start with one Derby Day; the online part becomes the legal-by-design cup."],
    ["7", "Midnight League", "Keep", "Run as the exam-week edition of UniWize Saturday; indoors in the smog months [[aqi]]."],
    ["8", "Hostel Wars", "Re-scoped", "DTU's hostels hold about 2,700 of ~15,000 students [[dtu]]; make teams by branch-year or PG area so day scholars count."],
    ["9", "UniWize Student Pass", "Upgraded (C2)", "Adds friend gifting; points stay as perks [[rbi_ppi]]."],
    ["10", "Turf and court booking", "Dropped as a build", "Playo and Hudle already do it [[playo,hudle]]; negotiate group off-peak rates and refer instead."],
    ["11", "Sampling drops (Brand Box)", "Upgraded (C3)", "Tied to rituals, with scan-based proof for brands."],
    ["12", "Campus insights panel", "Keep, later", "Needs 1,000+ verified active users first; pay students and get consent [[dpdp]]."],
    ["13", "Fest sponsorship bundles", "Upgraded (C1)", "League framing (MLH) and the Nov-Jan sales window [[mlh]]."],
    ["14", "PG and roommate finder", "Upgraded (A2)", "Now urgent and safety-first [[satya]]."],
    ["15", "Gig board", "Keep", "Grows into the AI-data pool (D4) and Creators Hub work."],
    ["16", "Seniors' answer desk", "Keep", "Feeds the digest (C5) and the Fresher Guide."],
    ["17", "Notes and PYQ vault", "Keep as a hook only", "Not a business: Chegg cut 45% of staff in 2025 as students moved to AI [[chegg]]. Credit uploaders; respect copyright."],
    ["18", "Semester-end exit sale", "Keep", "Fizz's campus marketplace reached 50,000 listings [[fizz]]; run ours as a one-week event, not a permanent market."],
    ["19", "UniWize points economy", "Keep as perks", "No buying points and no cash value [[rbi_ppi]]."],
    ["20", "Campus takeover day", "Parked", "Wait for 1,000+ weekly active users; reuse Fest Gate when it happens."],
    ["21", "Campus Shark Tank", "Merged (D2)", "Becomes the front door for Delhi's student-startup schemes [[delhi325]]."],
    ["22", "Metro commute buddies", "Parked", "Needs a safety design first: verified users, a women-only option, no live location by default."],
    ["23", "Alumni sponsor-a-team", "Keep", "Pitch it alongside Derby Day."],
]
story.append(table(["#", "v1 idea", "Verdict", "Why"], V1,
                   [9 * mm, 46 * mm, 30 * mm, CONTENT_W - 85 * mm]))

# ---------------------------------------------------------------- 7. guardrails
story += h1("7. Guardrails we can't skip")
story.append(table(
    ["Area", "The rule", "What we do"],
    [
        ["Personal data",
         "DPDP Act 2023 and Rules notified 14 Nov 2025, phased in over 18 months; verifiable parental consent for "
         "under-18s; penalties up to Rs 250 crore [[dpdp]].",
         "Consent screens, collect the minimum, delete ID images after events, handle under-18 freshers separately."],
        ["Online games",
         "Online Gaming Act 2025 bans online money games; e-sports need recognition and registration "
         "[[gaming_prs,gaming_scc,gaming_rules]].",
         "Free entry and sponsor prizes only, unless a lawyer approves."],
        ["Reviews and user posts",
         "IT Rules 2021: a grievance officer who acknowledges complaints within 24 hours and resolves them within 15 "
         "days; intimate images removed within 24 hours of a complaint [[it_rules]].",
         "Name a grievance contact from day one; moderate PG reviews before publishing."],
        ["Points and rewards",
         "Prepaid instruments usable at a group of contracted merchants are 'semi-closed' and need RBI authorisation; "
         "closed ones (the issuer's own goods only) don't [[rbi_ppi]].",
         "Points are status and perks; shops give their own discounts."],
        ["Collecting money for others",
         "Under GST, an e-commerce operator that collects payment on behalf of sellers must register whatever its "
         "turnover, and collect tax at source [[gst_tcs]].",
         "Until a CA has advised, let turfs, creators and partners collect their own payments."],
        ["WhatsApp",
         "Per-message pricing since 1 July 2025; chats a user starts are free for 24 hours; marketing messages cost "
         "about Rs 0.86 each in India [[wa_meta,wa_india]].",
         "Channels for broadcast; the API only for replies."],
        ["Air quality",
         "In Nov-Dec 2025 Delhi told schools, colleges and universities to postpone physical sports competitions [[aqi]].",
         "Outdoor events in October and February-March; indoor or online in November-December."],
    ],
    [32 * mm, 86 * mm, CONTENT_W - 118 * mm], first_bold=True))
story.append(Spacer(1, 3))
story.append(P("A planning summary, not legal advice. Check with a lawyer or CA before collecting money for others, "
               "running paid tournaments or publishing reviews.", SMALL))

# ---------------------------------------------------------------- 8. next 30 days
story.append(CondPageBreak(95 * mm))
story += h1("8. The next 30 days")
story.append(table(
    ["When", "Do"],
    [
        ["Mon 12 to Wed 14 Oct", "Agree the five bets and one owner each; send the DTU-IIF email (founder); draft the "
                                 "PG checklist and the Fest Gate form."],
        ["Week of 19 Oct", "PG checklist and review form live; ask DTU's sports office for a Saturday slot; sign 5 cafes "
                           "for the Pass; list 10 small fests for the League desk."],
        ["Sat 24 Oct", "First UniWize Saturday."],
        ["Week of 26 Oct", "First Fest Gate event; Pass goes live; first digest issue; Saturday 2 on 31 Oct; find "
                           "champions at SSCBS, Aditi, BPIT and MAIT."],
        ["Weeks of 2 and 9 Nov", "Saturdays 3 and 4 on 7 and 14 Nov (indoors if AQI is above 300; 7 Nov is Diwali "
                                 "weekend, so move it if needed); free online cup; League deck to 3 fests; PG card "
                                 "format reviewed before publishing."],
        ["Mon 16 Nov", "Review: keep what passed its mark, drop the rest, and share the numbers with the team."],
        ["By 30 Nov", "Grant application submitted."],
        ["December", "Campus Wrapped for everyone who used UniWize this semester."],
    ],
    [36 * mm, CONTENT_W - 36 * mm], first_bold=True))
story.append(Spacer(1, 6))
story.append(KeepTogether([box([
    P("<b>What to tell the team lead on Wednesday</b>", S("bh2", fontName="Carlito-Bold", textColor=NAVY, spaceAfter=3)),
    bullets([
        "Campus apps die when nobody pays, the novelty fades or WhatsApp takes over. Every idea here is judged on who "
        "pays (not students), what brings people back, and what it does that WhatsApp can't.",
        "Five bets for the next month: Fest Gate, PG Report Card, UniWize Saturday, Student Pass with gifting, and "
        "grant applications.",
        "What we need: one owner per bet, a Saturday ground slot, and the founder's go-ahead on grants.",
    ]),
])]))

# ---------------------------------------------------------------- 9. assumptions
story += h1("9. Assumptions to test")
story.append(numbered([
    "Organisers will run entry through a new tool if it saves them work with DU's paperwork (A1).",
    "Students will review their PG if their names stay hidden from owners (A2).",
    "1 in 5 Fresher Guide readers sign up (A3).",
    "IQAC offices want ready-made activity reports (A4).",
    "A weekly Saturday keeps 40% of first-timers coming back (B1).",
    "Cafes will pay for gifted new customers after a free trial (C2).",
    "Fest sponsorship budgets are decided between November and January (C1).",
    "Startups will pay Rs 10,000-25,000 for a hiring-focused event (C4).",
    "The Rohini colleges are close enough to share partners (D1).",
    "AI-data companies pay referral fees for vetted student pools (D4).",
    "DTU's figures (about 15,000 students and about 2,700 hostel places) date from 2018-19; today's numbers are "
    "probably higher [[dtu]].",
    "Every target marked 'assumption' is a planning guess, not a forecast.",
]))

# ---------------------------------------------------------------- 10. sources
story += h1("10. Sources")
story.append(P("Web sources were read in October 2026. Company figures are usually the company's own claims, as "
               "reported; Sacra figures are estimates.", SMALL))
story.append(Spacer(1, 4))

unused = [k for k in SOURCES if k not in ORDER]
if unused:
    print("WARNING: uncited sources:", unused)

src_rows = []
for i, key in enumerate(ORDER, 1):
    title, urls = SOURCES[key]
    links = " ".join(f'<link href="{u}" color="#1C6E6F">{u}</link>' for u in urls)
    txt = title.replace("&", "&amp;") + (". " + links if links else ".")
    src_rows.append([Paragraph(f"[{i}]", SRC), Paragraph(txt, SRC)])
st = Table(src_rows, colWidths=[10 * mm, CONTENT_W - 10 * mm])
st.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 2),
    ("RIGHTPADDING", (0, 0), (-1, -1), 2),
    ("TOPPADDING", (0, 0), (-1, -1), 1.1),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.1),
]))
story.append(st)

# ---------------------------------------------------------------- build
doc = SimpleDocTemplate(
    OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=14 * mm, bottomMargin=17 * mm,
    title="UniWize: New Ideas & Opportunities (v2)", author="UniWize core team (drafted with Claude)",
    subject="Task 5 deeper retry: research-backed growth ideas beyond the four hubs",
)
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("built", OUT, "sources cited:", len(ORDER))
