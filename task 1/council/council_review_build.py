"""Builds UniWize_Olympus_Council_Review.pdf (Olympus Founding Council review of UniWize, October 2026)."""
from math import cos, sin, radians, hypot
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, CondPageBreak
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = "/mnt/project-files/uniwise/council/UniWize_Olympus_Council_Review.pdf"

INK, INK2, ACC, RULE = colors.HexColor("#0b0b0b"), colors.HexColor("#52514e"), colors.HexColor("#2a78d6"), colors.HexColor("#d9d8d3")
TINT, SHADE = colors.HexColor("#eef4fc"), colors.HexColor("#f4f3ef")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=INK, spaceAfter=4)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=10, leading=13.5, textColor=INK2, spaceAfter=10)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=8, spaceAfter=5)
H3 = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
H3S = ParagraphStyle("h3s", parent=H3)  # source-list group headings; kept with their first entry instead
B = ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, leading=13.2, textColor=INK, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8, leading=10.5, textColor=INK2)
BUL = ParagraphStyle("bul", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2.5)
BOX = ParagraphStyle("box", parent=B, fontSize=9.5, leading=13.5, spaceAfter=0)
TC = ParagraphStyle("tc", parent=B, fontSize=8.3, leading=10.6, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold")
SRC = ParagraphStyle("src", parent=B, fontSize=7.5, leading=9.3, textColor=INK2, leftIndent=14, bulletIndent=0, spaceAfter=1.2,
                     bulletFontName="Helvetica", bulletFontSize=7.5)


def _chk(t):
    # Helvetica in reportlab only has the cp1252 character set; fail loudly instead of printing blanks.
    t = str(t)
    try:
        t.encode("cp1252")
    except UnicodeEncodeError as e:
        raise SystemExit(f"Unsupported character {t[e.start:e.end]!r} in: {t[:80]}")
    return t


def P(t, st=B): return Paragraph(_chk(t), st)
def bullets(items): return [Paragraph(_chk(i), BUL, bulletText="•") for i in items]
def numbered(items): return [Paragraph(_chk(i), BUL, bulletText=f"{n}.") for n, i in enumerate(items, 1)]


def table(rows, widths, head=True, bold_rows=(), bold_first=False, shade_rows=()):
    data = []
    for i, r in enumerate(rows):
        row = []
        for j, c in enumerate(r):
            bold = (head and i == 0) or i in bold_rows or (bold_first and j == 0)
            row.append(Paragraph(_chk(c), TH if bold else TC))
        data.append(row)
    t = Table(data, colWidths=[w*mm for w in widths], repeatRows=1 if head else 0)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 1 if head else 0), (-1, -1), 0.3, RULE),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 3)]
    if head:
        st.append(("LINEBELOW", (0, 0), (-1, 0), 0.8, INK))
    for r in shade_rows:
        st.append(("BACKGROUND", (0, r), (-1, r), SHADE))
    t.setStyle(TableStyle(st))
    return t


def callout(text):
    t = Table([[Paragraph(_chk(text), BOX)]], colWidths=[170*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TINT), ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(INK2)
    c.drawString(20*mm, 10*mm, "UniWize | Olympus Founding Council review | October 2026")
    c.drawRightString(190*mm, 10*mm, f"Page {d.page}"); c.restoreState()


def flywheel():
    W, H = 170*mm, 78*mm
    d = Drawing(W, H)
    cx, cy, rx, ry = 85*mm, 38*mm, 62*mm, 31*mm
    bw, bh = 50*mm, 15*mm
    nodes = [("Ladder Nights and fixtures", "students play, get rated, check in"),
             ("Verified check-ins", "consented record of who really came"),
             ("Sponsors pay per verified student", "cafes, gyms, brands, fest sponsors"),
             ("Prizes, free courts, perks", "funded by sponsors and venues"),
             ("More players, societies, colleges", "challenge links and rivalry")]
    angles = [90, 18, -54, -126, 162]
    centers = [(cx + rx*cos(radians(a)), cy + ry*sin(radians(a))) for a in angles]
    for (x, y), (t1, t2) in zip(centers, nodes):
        d.add(Rect(x - bw/2, y - bh/2, bw, bh, rx=2*mm, ry=2*mm, fillColor=TINT, strokeColor=ACC, strokeWidth=0.8))
        for txt, font, size, dy, col in ((t1, "Helvetica-Bold", 7.8, 1.2*mm, INK), (t2, "Helvetica", 7.0, -3.6*mm, INK2)):
            while stringWidth(_chk(txt), font, size) > bw - 4*mm:
                size -= 0.2
            d.add(String(x, y + dy, txt, fontName=font, fontSize=size, fillColor=col, textAnchor="middle"))
    for i in range(5):
        (x1, y1), (x2, y2) = centers[i], centers[(i + 1) % 5]
        dx, dy = x2 - x1, y2 - y1
        L = hypot(dx, dy); ux, uy = dx/L, dy/L
        t = min((bw/2)/abs(dx) if dx else 1e9, (bh/2)/abs(dy) if dy else 1e9)
        sx, sy = x1 + dx*t + ux*1.5*mm, y1 + dy*t + uy*1.5*mm
        ex, ey = x2 - dx*t - ux*1.5*mm, y2 - dy*t - uy*1.5*mm
        d.add(Line(sx, sy, ex, ey, strokeColor=INK2, strokeWidth=1))
        ah, aw = 2.4*mm, 1.3*mm
        bx, by = ex - ux*ah, ey - uy*ah
        px, py = -uy, ux
        d.add(Polygon([ex, ey, bx + px*aw, by + py*aw, bx - px*aw, by - py*aw], fillColor=INK2, strokeColor=INK2, strokeWidth=0.5))
    d.add(String(cx, cy + 1*mm, "Delhi Campus Ledger", fontName="Helvetica-Bold", fontSize=10, fillColor=ACC, textAnchor="middle"))
    d.add(String(cx, cy - 3.6*mm, "verified, consented student attendance", fontName="Helvetica", fontSize=7.2, fillColor=INK2, textAnchor="middle"))
    return d


s = []

# ======================================================================= page 1: verdict
s += [P("UniWize: Olympus Founding Council review", H1),
      P("A ruthless, solution-oriented stress test of the four-hub plan for DTU and DU, with a 30-day validation protocol. "
        "Research done on 12 October 2026. Prepared for Riyo and the UniWize team.", SUB)]
s += [callout("<b>Verdict: PIVOT.</b> As pitched, UniWize scores <b>4.6 out of 10</b>. The four-hub app is four cold-start marketplaces "
              "at once, run by a part-time team, against free defaults (WhatsApp, Instagram) and funded incumbents (Playo, District, "
              "Unstop, campus marketing agencies). <b>The pivot is one league and one ledger:</b> run a ranked inter-college ladder that "
              "produces verified, consented student check-ins, and sell that verified attendance to sponsors, local businesses and fests. "
              "Done well, that scores <b>about 6 out of 10</b>. Prove it in 30 days (19 October to 17 November 2026) with three "
              "falsifiable tests before writing any app code."), Spacer(1, 8)]
s += [P("The council's case in six points", H3)]
s += numbered([
    "<b>The student pain is warm, not on fire.</b> Students already find games and events through WhatsApp groups and Instagram, which "
    "are free and where their friends already are. Products that tried to pull people out of their existing groups (Facebook Campus, "
    "Playmaker) lost.",
    "<b>The money is thin.</b> At DTU steady state the current plan earns about Rs 13,500 a month. Paying four people Rs 25,000 each "
    "would need about 21,000 monthly users, which is more than DTU's 12,247 students.",
    "<b>One spot in this market is hot, opaque and overpriced: campus sponsorship.</b> Sponsors pay on claimed footfall that nobody "
    "verifies, and fest teams are turned down by about 90% of the companies they approach.",
    "<b>Verified attendance is the wedge.</b> A ladder gives students a reason to check in every week. Each check-in is a verified, "
    "consented record, and sponsors pay for verified students rather than claimed crowds.",
    "<b>The four hubs survive as parts of the league.</b> Community Hub becomes the league, Events Hub becomes fixtures and a curated "
    "weekly list, Creators Hub becomes the league's media team, and Sponsors Hub sells verified reach.",
    "<b>The kill line is explicit.</b> If nobody pays for verified reach within 30 days, stop before writing code.",
])
s += [Spacer(1, 4), P("Scorecard (1 to 10; full reasoning in Section 7)", H3)]
s += [table([["Dimension", "As pitched", "After the pivot"],
             ["Problem severity", "4", "6"],
             ["Market size", "4", "5"],
             ["Defensibility and moat", "2", "6"],
             ["Physical and technical feasibility", "7", "7"],
             ["Distribution ease", "6 inside DTU, 3 beyond", "6"],
             ["Average", "4.6", "6.0"]], [80, 45, 45], bold_rows=(6,), shade_rows=(6,))]

# ======================================================================= 0. assumptions
s += [Spacer(1, 6), P("0. What we assumed you are pitching (correct us)", H2)]
s += [P("The brief left the pitch and business model blank (\"answer it for me\"). We derived them from Riyo's description of the four "
        "hubs, the team proposal (UniWize.pdf), Aditya's answers, the 25-video roadmap and the earlier UniWize PDFs. If a line below is "
        "wrong, the scores move, so tell us.")]
s += [table([
    ["One-line pitch", "UniWize is the verified-student network for Delhi campuses. Students use it free to find a game at their level and "
                       "see what's on. Societies, local businesses and youth brands pay to reach those students through sponsorship deals "
                       "and student-creator campaigns."],
    ["Users", "College students, starting with DTU (12,247 students, NIRF 2025), then Delhi University (about 2.6 lakh, our estimate) and "
              "other Delhi colleges."],
    ["Payers", "Local businesses near campus (cafes, gyms, PGs, coaching), youth brands, fest and society sponsorship teams, event organisers."],
    ["The four hubs", "<b>Community Hub:</b> find nearby players by sport and level (Beginner, Intermediate, Pro); host tournaments and "
                      "charity events. <b>Events Hub:</b> featured and local events, submitted by anyone and checked by a moderator. "
                      "<b>Creators Hub:</b> student creators run low-cost, targeted promotion. <b>Sponsors Hub:</b> brings sponsors to "
                      "students, societies and fests."],
    ["How it makes money", "1. A 20% take on creator campaigns. 2. 10 to 15% of fest and society sponsorships brokered. 3. Featured event "
                           "listings at Rs 300 to 1,000. 4. Tournament entry fees and sponsor slots. 5. Later: a Student Pass and "
                           "sampling boxes."],
    ["Stage", "Pre-product and pre-revenue. A manual pilot on Google Forms, Sheets, WhatsApp and Instagram is planned. Part-time student "
              "team. Pitched to investors several times; we assume no money is committed."],
    ["Geography", "DTU first, then DU."],
], [32, 138], head=False, bold_first=True)]
s += [Spacer(1, 4), P("<b>What would change our verdict:</b> sponsors who have already paid, societies already using a UniWize tool, or any "
                      "retention number from a real pilot. Send them and we will rescore.", S)]
s += [P("How to read this report", H3)]
s += bullets([
    "<b>Lenses.</b> Each section applies one lens from the brief: first principles (strip the idea to physical inputs and costs), "
    "monopoly (own a small market completely instead of competing), pragmatism (do things that don't scale, talk to users, ship), "
    "and inversion plus flywheel (ask how it dies, then design the loop that compounds). The lenses paraphrase well-known public "
    "frameworks; no quotes are attributed to real people.",
    "<b>Evidence tags.</b> SOURCED means from a cited source (Appendix B). COMPUTED means arithmetic on sourced or assumed inputs. "
    "ASSUMPTION means our estimate; replace it with your own data.",
    "<b>Gaps.</b> Reddit could not be read from our research environment, so customer pain comes from app-store reviews, press reports, "
    "organisers' write-ups and launch posts. Company scale numbers are the companies' own claims.",
])

# ======================================================================= 1. prior art
s += [CondPageBreak(80*mm), P("1. Prior art and market reality check", H2)]
s += [P("Every hub in the plan already exists as somebody's business. That alone isn't fatal. It is fatal when the newcomer has no wedge. "
        "Here is who is already there, what they charge, and what it means for UniWize.")]
W4 = [26, 50, 44, 50]
s += [P("1.1 Community Hub: who already matches players", H3)]
s += [table([
    ["Player", "What it does and charges", "Scale (their claim, date)", "What it means for UniWize"],
    ["Playo", "App to find, join or host games by sport and skill level, rate players, earn karma points, chat, and book venues for 50+ "
              "sports. Free for players; earns on bookings.",
     "\"5M+ players\" (App Store, 2026). 1M sign-ups and a 55% repeat rate, with Delhi-NCR one of six Indian cities (YourStory, Jan 2019).",
     "Already does \"find players by sport and level\" in Delhi. A review sample scores NPS -16 (Kimola), so users are unhappy, but "
     "they are there."],
    ["Hudle", "Sports venue booking that expanded into organising events.",
     "FY24 revenue Rs 8.6 crore, net loss Rs 2.9 crore; $4.34M+ raised (Inc42).",
     "Venue booking is a funded, loss-making fight. Don't enter it."],
    ["Unrest", "DU student-built campus network: college-gated feed, sports hub (turf games, leagues, pickup, live scores), DU email "
               "verification.",
     "Launch planned for 20 June 2026; waitlist shows 247 students from 32 colleges (its site).",
     "The idea is obvious enough that a DU student built it. A 247-person waitlist shows how hard the pull is."],
    ["Footy Addicts (UK)", "Pickup football in 140+ local communities.",
     "265K+ registered players, 6K+ games a month; founded 2013 (its site).",
     "What pickup sport looks like after 13 years: one sport and deep density."],
    ["Volo (US)", "Adult social sports leagues that grow by buying other leagues.",
     "Denver leagues grew to 60,000+ players; bought Zog Sports (2025) and Fray (2026) (its site).",
     "The money in social sport sits in organised leagues for working adults, not in matching."],
    ["IMLeagues (US)", "Intramural league software for colleges, with the REC*IT app.",
     "Over 1,000 colleges downloaded the app (Campus Rec, 2015).",
     "US colleges run leagues on software. We found no Indian equivalent at scale."],
], W4)]
s += [P("1.2 Events Hub: who already lists and tickets events", H3)]
s += [table([
    ["Player", "What it does and charges", "Scale (their claim, date)", "What it means for UniWize"],
    ["District (Eternal)", "Going-out app for events, movies and dining.",
     "Q1 FY27 revenue Rs 318 crore, up 53.6% (Lapaas Voice).",
     "Owns big ticketed nights in Delhi. Don't compete for big events."],
    ["Unstop", "Competitions, hackathons, fests and hiring for students.",
     "20M users, 6M monthly actives, 800+ brands (Feb 2025). FY25 revenue Rs 33.1 crore, loss Rs 12.8 crore (Inc42).",
     "Owns brand-sponsored competitions for students nationally."],
    ["Yano", "Ticketing for small organisers, college fests included: QR tickets and phone gate scanning.",
     "Rs 7 to 10 per paid ticket, free events free; says rivals charge 8 to 10% (Product Hunt, 2026).",
     "Ticketing is racing to near zero. There is no margin in listings or tickets."],
    ["Eventopia, Boni and others", "Delhi college event listings; fest ticketing that replaces UPI screenshots and paper lists.",
     "No traction numbers published.",
     "Many small builders, none dominant. Listings are a commodity."],
    ["Instagram", "Where every society already posts.",
     "532.5M Indian users, 36.7% aged 18 to 24 (NapoleonCat, Sep 2026).",
     "The real Events Hub incumbent: free, and in every student's pocket."],
], W4)]
s += [P("1.3 Sponsors and Creators Hubs: who already sells students to brands", H3)]
s += [table([
    ["Player", "What it does and charges", "Scale (their claim, date)", "What it means for UniWize"],
    ["Coll-Edge Connect", "Campus activations, sampling, ambassadors and micro-influencers. Sampling from Rs 50,000; multi-city "
                          "ambassador programmes Rs 2 lakh+; flat fee plus commission.",
     "5M+ students reachable, 1,000+ events, 20+ cities (its site).",
     "The agency model already exists and is priced. UniWize must beat it on proof, not reach."],
    ["Student Tribe (formerly StuMagz)", "Ambassadors, gigs, influencer marketing and ticketing.",
     "1M students and 500+ colleges reached, 176 staff (Built In). StuMagz had 400+ colleges in 2018 (The News Minute).",
     "A decade-old national player in the same space."],
    ["Hindustan Fresh on Campus (HT Media)", "On-ground brand activations on campuses.",
     "40+ campuses, 20,000+ student touchpoints (exchange4media, 2026).",
     "Media houses already sell campus reach as a side business."],
    ["UNiDAYS, Student Beans", "Verified student discounts, paid by brands as affiliate commission.",
     "UNiDAYS launched in India in Sep 2021; FY2021 revenue GBP 53.6M, operating profit GBP 25.8M (ProductMint).",
     "The Student Pass idea has a global incumbent with brand deals in place."],
    ["Fizz (US)", "Campus social app paid by native ads from brands such as DoorDash and Spotify.",
     "3.5M monthly users on 300+ campuses, valued around $450M; bullying concerns (WebProNews, Jul 2026).",
     "Campus social can be big, but it ran on anonymity, which brings bullying and bans."],
    ["SKOAR!, Krafton, Red Bull", "Brand-funded inter-college tournaments.",
     "SKOAR! Delhi: 200+ colleges, 2,000+ teams, Rs 30 lakh pool, Oppo and SanDisk (Digit, Dec 2025). Krafton: Rs 2 crore+ pool, "
     "Rs 2 lakh per college (BW, 2024). Red Bull Campus Cricket: 300+ colleges in 30 cities (2019).",
     "<b>Brands already pay real money for inter-college competition.</b> This is the strongest signal in the whole study."],
], W4)]
s += [P("1.4 The graveyard", H3)]
s += [table([
    ["Company", "What it tried", "Money", "What killed it", "Lesson for UniWize"],
    ["Facebook Campus (2020 to 2022)", "A students-only section of Facebook with groups, events and chat.", "Facebook's own budget",
     "Reached 204 schools, then shut on 10 March 2022. Facebook said students were better served by the ordinary Groups they already used (TechCrunch).",
     "Students stick with the groups they already have. A separate campus layer with the same features adds nothing."],
    ["Yik Yak (2013 to 2017)", "Anonymous local feed for campuses.", "$70M+, valued at $350M+",
     "Bullying, school bans and a 76% fall in usage in 2016; sold for about $1M in 2017 (Wikipedia).",
     "Drop anonymous profiles from the retention ideas. Anonymity drives engagement, then kills trust."],
    ["Homejoy (2010 to 2015)", "Home-cleaning marketplace.", "$64M",
     "Discount-bought customers didn't return; happy customers took cleaners off-platform (Harvard D3).",
     "Creators and venues will go direct after the first introduction unless UniWize owns something they need."],
    ["Playmaker (YC)", "Group chat and live updates for fantasy football players.", "Not disclosed",
     "Users would not leave their WhatsApp groups; a thin layer on someone else's platform (Dealroom).",
     "This is the Community Hub's exact risk."],
    ["Odyssey (2014 to 2017)", "Student-written content network.", "$25 to 33M",
     "Laid off 53 people, about a third, in Feb 2017; criticised as clickbait (Wikipedia).",
     "Student content is cheap to make and hard to sell."],
    ["Secret (2014 to 2015)", "Anonymous sharing app.", "Not in our sources",
     "Shut in 2015 after failing to attract college students (IBTimes).",
     "Campus taste is fickle; novelty is not retention."],
], [26, 32, 22, 46, 44])]
s += [P("We could not verify the status of older Delhi event-discovery startups (EventsHigh, Buzzintown) because the database that tracks "
        "them blocked our reader, so they are not listed as dead.", S)]
s += [P("1.5 Why now? The verdict", H3)]
s += [table([
    ["Tailwinds (real)", "Headwinds (also real)"],
    ["UPI makes small payments frictionless: 24.07 billion transactions worth Rs 29.37 lakh crore in September 2026 alone. A Rs 149 "
     "entry fee is one scan.",
     "WhatsApp and Instagram are free and already where students coordinate."],
    ["AI makes the boring work cheap: turning an event poster into a listing costs about 2 paise with a small model (COMPUTED).",
     "Funded incumbents own each hub's core: Playo (players and venues), District (big events), Unstop (competitions), agencies "
     "(brand reach)."],
    ["The DPDP Act pushes brands toward consented, first-party data. A ledger of consented, verified student check-ins is exactly that.",
     "Delhi's air: outdoor sports were ordered suspended across Delhi-NCR in December 2025 (CAQM)."],
    ["Brands already fund inter-college competition (SKOAR!, Krafton, Red Bull), so the buyer exists.",
     "DPDP becomes enforceable from 13 May 2027, with penalties of up to Rs 250 crore."],
], [85, 85])]
s += [Spacer(1, 4), callout("<b>Why-now verdict:</b> weak for a generic campus super-app; that has been tried and lost to Groups, WhatsApp and "
                            "Instagram. Real for one narrow thing: <b>verified, consented student attendance that sponsors can trust.</b> "
                            "We found no one in Delhi selling that as a product.")]

# ======================================================================= 2. first principles
s += [CondPageBreak(80*mm), P("2. First-principles and physical reality audit", H2)]
s += [P("<b>First-principles lens.</b> Strip UniWize to atoms. It moves four physical things: court-hours, phones in pockets, student "
        "evenings and rupees. It owns none of them. Software helps only where it removes a cost or a doubt in moving them.")]
s += [P("2.1 The real bottlenecks", H3)]
s += [table([
    ["Bottleneck", "The physical fact", "Why software can't wish it away"],
    ["Liquidity", "At one college, a given sport, level and evening slot has about 2 available players (calculation in 2.2).",
     "An app can show who is free. It can't create more players."],
    ["Courts", "DDA Sports Complex rates incl. GST: outdoor badminton Rs 1,300 an hour, indoor badminton Rs 3,360, table tennis Rs 1,300, "
               "a football ground Rs 3,600 to 6,630 per 2 hours (DDA DSC-17).",
     "Matching without a court is a group chat. The money sits with venues and booking apps."],
    ["Air", "CAQM ordered the immediate suspension of outdoor sports across Delhi-NCR in December 2025, after a 19 November letter "
            "asking for November and December competitions to be postponed (Tribune).",
     "November to January is not a reliable outdoor season, and that is most of the odd semester."],
    ["Commute", "DTU has 2,710 hostel seats (Careers360, 2022), about 22% of its 12,247 students. Most students are day scholars "
                "who leave campus in the evening.",
     "Evening games compete with the ride home. Play right after classes and on weekends."],
    ["Calendar", "Exams, Diwali, fest season (DU fests run mostly in February and March; Engifest is in February) and the summer break.",
     "Expect about 24 to 28 active weeks a year (ASSUMPTION). Plan in seasons, not in monthly active users."],
    ["Trust", "Verifying a student is cheap (college email). Verifying a crowd needs a check-in at the door.",
     "Footfall is verifiable only if someone scans people in. That is labour, and it is also the product."],
    ["Team time", "A part-time student team with exams and placements. DTU's 2025 B.Tech median package was Rs 15 LPA, with 1,790 "
                  "placed (NIRF via Careers360).",
     "From third year on, every founder hour has a high opportunity cost."],
], [24, 80, 66])]
s += [P("2.2 The liquidity calculation", H3)]
s += [table([
    ["Step", "Number", "Basis"],
    ["DTU students", "12,247", "SOURCED (NIRF 2025)"],
    ["Play a sport regularly (25%)", "about 3,060", "ASSUMPTION"],
    ["Spread over 8 sports", "about 380 per sport", "ASSUMPTION"],
    ["Spread over 3 levels", "about 128 per sport and level", "Riyo's three levels"],
    ["Adopt UniWize in year 1 (10%)", "about 13", "ASSUMPTION"],
    ["Free in a given 2-hour evening slot (15%)", "<b>about 2 players</b>", "ASSUMPTION"],
], [80, 45, 45])]
s += [Spacer(1, 3), P("A doubles game needs 4 players and football needs 10 or more. Even at 30% adoption, a slot has about 6 people. Open-ended "
                      "matching at one college shows an empty room. The fix in Section 5 collapses the dimensions: two or three sports, a "
                      "rating instead of fixed levels, and two scheduled nights a week. Then the same 380 badminton players at 10% adoption "
                      "give about 38 ladder players, and if half turn up on a given night, that is about 19 players, enough to keep four "
                      "courts busy all evening (COMPUTED).")]
s += [P("2.3 The Idiot Index", H3)]
s += [P("The Idiot Index is the price of a finished thing divided by the cost of its raw inputs. A high index means waste you can remove "
        "and margin you can take. An index near 1 means there is nothing to capture.")]
s += [table([
    ["What UniWize would sell", "Raw input cost", "Price today", "Index", "What it means"],
    ["An event listing", "About 2 paise to turn a poster into a listing with a small AI model (COMPUTED)",
     "Free on Instagram; Rs 7 to 10 per paid ticket (Yano)", "about 1x",
     "Nothing to capture in listings. Charge for verification and check-in, not for listing."],
    ["A matched game", "A WhatsApp message: free", "Free", "about 1x", "Matching alone can't be sold."],
    ["A court-hour", "An empty off-peak court costs the venue little more than lights and staff (ASSUMPTION)",
     "Rs 1,300 to 3,360 an hour (DDA)", "High, but the venue keeps it",
     "Don't fight Playo and Hudle on bookings. Trade empty off-peak hours for guaranteed traffic."],
    ["1,000 views of a campus creator reel", "Meta ads: about Rs 115 per 1,000 impressions", "About Rs 1,875",
     "16x, and the buyer overpays",
     "High in the wrong direction. The client notices (median cafe ROI 0.48x, from the Creators Hub study) and leaves."],
    ["One fest attendee, bought as a title sponsor", "Unknown, because footfall is unverified",
     "Rs 23.5 per claimed attendee (Ignisense: Rs 4 lakh title for a claimed 17,000)", "Unknown, opaque",
     "<b>The hot spot.</b> Sponsors pay on trust and doubt the numbers (Deccan Chronicle). A verified count is worth more than a "
     "claimed one."],
    ["A year of a student's attention, sold as ads", "Not applicable",
     "Meta earns roughly Rs 430 per Indian Instagram user a year (rough, COMPUTED)", "Not applicable",
     "Even Meta earns a few hundred rupees a year per user. Ads at one college won't pay a salary."],
], [28, 36, 36, 20, 50])]
s += [Spacer(1, 2), P("Rs 430 is Meta India's FY24 gross ad revenue (Rs 22,730 crore, across all its apps) divided by 53.25 crore Indian "
                      "Instagram users in 2026. It mixes years and apps, so treat it as an order of magnitude.", S)]
s += [P("2.4 Where physics breaks the software fantasy", H3)]
s += bullets([
    "<b>\"Find nearby players\"</b> assumes density that one college doesn't have: about 2 people per sport, level and slot.",
    "<b>\"Find a game tonight\"</b> assumes you can play outside tonight. From November, in Delhi, you often can't.",
    "<b>\"Book through UniWize\"</b> assumes UniWize controls courts. Playo and Hudle already sell bookings, and DDA sets public prices.",
    "<b>\"Scrape events\"</b> assumes access. Scraping Instagram breaks Meta's terms, and checking open submissions is unpaid work that "
    "decays. Curate one weekly list instead.",
    "<b>\"Creators go viral\"</b> assumes luck. Only about 1 in 290 campus reels passes 10,000 views, and most viral views are not "
    "local (Creators Hub study).",
])

# ======================================================================= 3. fallacies and death spirals
s += [CondPageBreak(80*mm), P("3. Logical fallacies and economic death spirals", H2)]
s += [P("3.1 Four chicken-and-egg problems at once", H3)]
s += bullets([
    "<b>Community Hub:</b> players need other players at their level in the same slot.",
    "<b>Events Hub:</b> students come for listings, but organisers post where students already are.",
    "<b>Creators Hub:</b> clients want proof of ROI before paying, and creators want paid work before committing.",
    "<b>Sponsors Hub:</b> sponsors pay for an audience, and the audience comes for the perks and prizes that sponsors pay for.",
])
s += [P("Each one is hard. Four at once with a part-time team means solving none. <b>Monopoly lens:</b> start with one small market you can "
        "own completely, then expand from strength. The team proposal already warns \"don't build all revenue streams at once\"; the "
        "council agrees and goes further: pick one.")]
s += [P("3.2 Logical fallacies in the current plan", H3)]
s += [table([
    ["The belief", "Why it's a fallacy", "Evidence"],
    ["\"Better features will keep users off WhatsApp.\"", "People don't switch messaging for features. The group is where their friends "
                                                         "are.", "Playmaker died on this; Facebook Campus shut down."],
    ["\"Four hubs make a stronger product.\"", "Four weak products don't add up to one strong one. Each hub faces a focused, funded "
                                              "incumbent.", "Section 1."],
    ["\"Sign-ups mean traction.\"", "Social apps keep 3.9% of users at day 30. Sign-ups measure your stall, not your product.",
     "Plotline benchmark."],
    ["\"Investors liked the pitch, so it works.\"", "A good pitch is not a paying customer.", "No paid pilot yet."],
    ["\"Community Hub will generate most income.\"", "Matching is free (index about 1x). The money in sport sits with venues, sponsors "
                                                    "and organised leagues.", "DDA rates; Volo; SKOAR!."],
    ["\"Anonymous profiles will help engagement.\"", "Anonymity creates engagement, then bullying, bans and collapse.",
     "Yik Yak; Fizz's bullying concerns."],
    ["\"An AI FAQ bot on WhatsApp.\"", "Fine if it only answers questions about UniWize. General-purpose AI bots are banned on the "
                                      "WhatsApp Business API from 15 January 2026.", "respond.io."],
], [48, 82, 40])]
s += [P("3.3 Incentive misalignment", H3)]
s += bullets([
    "<b>Creators and cafes.</b> UniWize earns its 20% whether or not the reel brings customers. With median client ROI at 0.48x, UniWize "
    "is paid to sell something that usually loses the client money. Clients churn and tell other owners.",
    "<b>Players and venues.</b> After one good match, players swap numbers and book directly. The platform pays to create the match and "
    "never sees the repeat business.",
    "<b>Fest teams and sponsors.</b> The fest wants the biggest cheque; the sponsor wants proof. A broker paid on closing is paid to "
    "exaggerate footfall, which is how this market lost trust.",
    "<b>Moderators.</b> Unpaid student moderators checking open event submissions get bored, and quality decays.",
    "<b>Founders.</b> From third year on, internships and placements pay more than UniWize can. Without vesting, people who leave keep "
    "their equity.",
])
s += [P("3.4 Unit economics stress test: the current plan at DTU steady state", H3)]
s += [table([
    ["Revenue line", "Per month", "Basis"],
    ["Creator campaigns", "Rs 4,320", "16 campaigns x Rs 270 net to UniWize (Creators Hub study; volume ASSUMPTION)"],
    ["Featured event listings", "Rs 4,000", "8 x Rs 500 (ASSUMPTION within the proposal's Rs 300 to 1,000)"],
    ["Fest sponsorship brokering", "Rs 3,000", "Rs 3 lakh brokered a year x 12%, spread over 12 months (ASSUMPTION)"],
    ["Tournaments, net", "Rs 2,200", "Entry fees minus prizes and courts (ASSUMPTION)"],
    ["Total", "Rs 13,520", "About Rs 1.62 lakh a year, or about Rs 81 per monthly user a year at 2,000 monthly users"],
], [46, 26, 98], bold_rows=(5,), shade_rows=(5,))]
s += [Spacer(1, 4), table([
    ["Metric", "Value", "Basis and verdict"],
    ["Lifetime value (LTV)", "about Rs 114", "Rs 81 a year x 70% gross margin x 2 years (generous, given graduation and app churn)"],
    ["Acquisition cost, founder time", "Rs 56 to 167", "One Rs 25,000-a-month person bringing 150 to 450 retained users a month (ASSUMPTION)"],
    ["LTV / CAC, organic", "0.7 to 2.0", "Healthy is 3 or more. Organic growth barely pays for itself."],
    ["Acquisition cost, paid installs", "Rs 1,670 to 2,500 per retained user", "Meta install cost about Rs 100 ($1.18, Superads) "
                                                                             "divided by 4 to 6% kept at day 30"],
    ["LTV / CAC, paid", "0.05 to 0.07", "Paid acquisition is off the table."],
    ["WhatsApp marketing messages", "Rs 13,800 a month", "2,000 users x 8 messages x Rs 0.8631. <b>More than total revenue.</b>"],
    ["WhatsApp utility messages", "Rs 1,840 a month", "Same volume at Rs 0.115. Use utility templates and a free WhatsApp Community."],
    ["Monthly users needed for four Rs 25,000 salaries", "about 21,000", "Rs 12 lakh / (Rs 81 x 70%). <b>That is 1.7 times DTU's "
                                                                       "entire enrolment.</b>"],
], [50, 34, 86])]
s += [Spacer(1, 4), callout("<b>Verdict on the P&amp;L:</b> the current plan is a hobby-scale business. It cannot pay one salary at DTU, and "
                            "it needs more monthly users than DTU has students to pay four. Growth by paid ads destroys money at about "
                            "20 rupees spent per rupee earned.")]
s += [P("3.5 Platform and dependency risk", H3)]
s += [table([
    ["Dependency", "What could happen", "Severity", "Mitigation"],
    ["WhatsApp (Meta)", "Users leave the app for groups. Business API marketing messages cost Rs 0.8631 each, and service messages "
                        "became chargeable from 1 October 2026 beyond 1,000 free a month. General-purpose AI bots are banned.",
     "High", "Use a WhatsApp Community as the free notification layer. Keep ratings, results and the ledger off WhatsApp."],
    ["Instagram (Meta)", "Reach falls (reel engagement slipped from 0.52% to 0.48%, Socialinsider via the Creators Hub study), or a "
                         "page gets restricted.", "High", "Own a contact list and the WhatsApp Community. Run more than one page."],
    ["College administration", "Campus events need permission. DU's own rules require police permission, entry by college ID and "
                               "volunteers (2022).", "High", "Co-host with the sports council and registered societies; never run "
                                                                 "unofficial events on campus."],
    ["Venues", "Price and availability change; booking apps own the inventory.", "Medium",
     "Use college courts first. Trade off-peak hours for traffic."],
    ["Regulators", "DPDP: verifiable parental consent for under-18s, breach reports within 72 hours, penalties up to Rs 250 crore from "
                   "13 May 2027. CCPA influencer rules: fines up to Rs 10 lakh, Rs 50 lakh for repeat offences. GST: platforms that "
                   "collect money for others must register and collect 0.5% TCS. Online Gaming Act 2025: online money games banned.",
     "Medium to high", "Compliance by design (Section 5.1). It costs almost nothing at this size."],
    ["Air quality", "Outdoor sport suspended in winter.", "Medium, seasonal", "Indoor and online winter ladder."],
    ["Founders' time", "Exams, internships, placements.", "High", "Vesting, a season director per college, written playbooks."],
], [26, 70, 18, 56])]

# ======================================================================= 4. pre-mortem
s += [CondPageBreak(80*mm), P("4. Pre-mortem: it is October 2029 and UniWize is dead", H2)]
s += [P("<b>Inversion lens:</b> assume it failed and work backwards. The percentages are the council's judgement of how likely each cause "
        "is, not statistics.")]
s += [P("Cause 1 (about 45%): four hubs, zero density", H3)]
s += numbered([
    "October 2026 to January 2027: the team builds a four-hub app part-time, around exams.",
    "February 2027 launch in fest season: a stall and free cold drinks bring 800 sign-ups.",
    "The Community Hub shows one or two people per sport, level and slot. Early users see empty rooms.",
    "Players who do meet swap numbers and move to WhatsApp. Day-30 retention lands near the 4% social-app benchmark.",
    "The Events Hub becomes a stale copy of Instagram, and unpaid moderators stop checking submissions.",
    "Sponsors ask for active users; the team shows sign-ups. Nobody renews.",
    "May 2027: exams, then the summer break, and DPDP becomes enforceable for an app holding student data with no revenue.",
    "August 2027: placement season for the founders. The app is quietly abandoned during 2028.",
])
s += [P("<b>Early warnings:</b> week-4 return under 20%; more WhatsApp groups formed than games logged; event listings older than a week.", S)]
s += [P("Cause 2 (about 30%): the agency trap", H3)]
s += numbered([
    "The Creators Hub gets the first paying clients, because it is the only hub with a buyer.",
    "Founders spend their weeks pitching cafes, briefing creators and chasing payments, netting Rs 270 a campaign.",
    "Median client ROI is 0.48x and only about 29% of cafe reels break even, so most clients don't come back.",
    "Clients who liked a creator go direct (the Homejoy pattern).",
    "Paying one Rs 25,000 salary needs 93 local campaigns a month. DTU's market can't supply that.",
    "There is no product time and no audience growth. UniWize becomes a small agency competing with Coll-Edge Connect, Student Tribe "
    "and HT, which already claim national reach.",
    "Investors see a low-margin service business, so there is no round. The team splits after graduation.",
])
s += [P("<b>Early warnings:</b> more than half of founder hours on client service; repeat clients under 30%; a client asks for a creator's "
        "number.", S)]
s += [P("Cause 3 (about 15%): one bad night", H3)]
s += numbered([
    "Something goes wrong at a UniWize game or listed event: an injury on an unsupervised court, harassment by a matched stranger with "
    "an anonymous profile, a fake fest-pass listing that takes UPI money, or a leaked sheet of students' names and phone numbers.",
    "Under DPDP, a breach must be reported to the Data Protection Board within 72 hours, and weak safeguards can cost up to Rs 250 crore "
    "from May 2027. Freshers under 18 needed parental consent.",
    "The college distances itself. DU's event rules were written after the 2022 Miranda House incident; administrations act fast.",
    "A social media pile-on ends the one thing UniWize had, which was trust.",
])
s += [P("<b>Early warnings:</b> no incident process; listings that collect money; profiles without verified identity.", S)]
s += [P("Other causes (about 10%)", H3)]
s += [P("An incumbent moves first (Playo launches college leagues, or Unstop or District go campus-local); a legal misstep, such as an "
        "online tournament whose entry fees fund cash prizes and look like stakes under the Online Gaming Act 2025; or the team simply "
        "graduates.")]

# ======================================================================= 5. solutions
s += [CondPageBreak(80*mm), P("5. God-tier problem solving", H2)]
s += [P("5.1 A fix for every flaw", H3)]
s += [table([
    ["Flaw", "Fix", "Proof it worked"],
    ["Four cold starts at once", "One wedge: a ranked ladder. The other hubs become features of the league (5.3).", "Weekly active players"],
    ["Empty slots", "Two or three sports plus online chess; a rating instead of three fixed levels; two fixed Ladder Nights a week.",
     "At least 16 players per night"],
    ["Leakage to WhatsApp", "Stop fighting WhatsApp. Use a WhatsApp Community for announcements, and keep what WhatsApp can't do: ratings, "
                            "the ladder, verified results, history and sponsor prizes.", "Share of games with results logged"],
    ["Winter smog", "Indoor badminton and table tennis plus an online chess club from November to January; outdoor in February to April "
                    "and September to October.", "No dead month"],
    ["Cafe reels lose money", "Sell outcomes: Rs 5,000 a month plus Rs 20 per verified redemption, instead of a flat Rs 1,500 reel.",
     "Sponsor renewals"],
    ["The agency trap", "Fixed packages and a public rate card, no custom briefs. Creators make league content on pages UniWize owns.",
     "Under 30% of founder hours on service"],
    ["Creators and clients go direct", "UniWize owns the audience (league pages) and the proof (verified redemptions), so going direct "
                                       "loses both.", "Share of deals that renew through UniWize"],
    ["Sponsors pay late", "Once UniWize is a registered business, register it on Udyam (free). Under Section 43B(h), buyers who pay a "
                          "micro or small enterprise later than 45 days lose that year's tax deduction.", "Days to get paid"],
    ["Students under 18", "Ladder is 18+ for the pilot, or uses a parent-consent form. Collect only name, college email, phone and "
                          "results, with a plain consent line and a way to delete.", "No under-18 data without consent"],
    ["Collecting money for others", "Sell your own package as the seller and pay creators and venues as your suppliers. Don't collect "
                                    "on others' behalf, which triggers compulsory GST registration and TCS. Ask a CA before you scale.",
     "Clean books"],
    ["Influencer disclosure", "Every paid post carries a clear ad or sponsored label, written into the creator agreement.",
     "100% of paid posts labelled"],
    ["Online tournaments", "Free entry with sponsor-funded prizes, or legal advice first. No bets and no stakes.", "No money-game exposure"],
    ["Safety", "No anonymous profiles. Games only on college courts or staffed venues. A women-only ladder option, a code of conduct and "
               "a ban list. A named incident contact and a first-aid kit at every Ladder Night.", "Zero incidents"],
    ["Event moderation", "A curated \"This Week at DTU\" list made from society pages in an hour a week. No open submissions until "
                         "there is revenue.", "Weekly list shipped on time"],
    ["Team churn", "Four-year vesting with a one-year cliff, a season director per college handed to juniors, written playbooks.",
     "Roles filled each semester"],
    ["Vanity metrics", "Track weekly active players, week-3 return, check-ins per society and rupees from sponsors. Stop counting "
                       "sign-ups.", "One dashboard"],
], [34, 96, 40])]
s += [KeepTogether([P("5.2 Invert the model", H3),
                    P("Today's plan pays to attract students and then hopes to sell their attention. Invert who pays whom:"),
                    table([
    ["Who", "Today", "Inverted"],
    ["Sponsors", "Pay for reels and stalls on trust", "Fund prizes, and pay per verified student check-in or redemption"],
    ["Players", "Use it free", "Pay a small season entry (Rs 149) that covers courts and referees"],
    ["Venues", "Sell slots through Playo and Hudle", "Give empty off-peak hours in exchange for guaranteed traffic"],
    ["Societies", "Are asked to promote UniWize", "Get free check-in and verified attendance reports, and promote UniWize because it helps "
                                                 "them raise sponsorship"],
    ["Creators", "Sell one-off reels to cafes", "Are the league's paid media team, building pages UniWize owns"],
], [24, 56, 90])])]
s += [Spacer(1, 3), P("And invert the goal: to guarantee failure, fight WhatsApp, count sign-ups, let anonymous strangers meet at night, and "
                      "spend founder time on custom client work. Do the opposite of each.")]
s += [CondPageBreak(95*mm), P("5.3 The pivot: one league, one ledger", H3)]
s += [callout("<b>The new one-line pitch:</b> UniWize runs Delhi's inter-college sports ladder and turns every check-in into verified, "
              "consented attendance that sponsors pay for.")]
s += [Spacer(1, 4), table([
    ["Hub today", "Becomes", "Why"],
    ["Community Hub", "<b>The UniWize League:</b> ranked ladders inside each college and inter-college fixtures. Indoor and online first "
                      "(badminton, table tennis, chess); outdoor in February to April and September to October.",
     "Scheduled nights solve liquidity. Ratings and rivalry give a reason to come back that WhatsApp can't."],
    ["Events Hub", "Fixtures plus a curated \"This Week at DTU\" list.", "No open submissions, no scraping, no moderation backlog."],
    ["Creators Hub", "The league's media team: match reels, a weekly top 10, rivalry stories on UniWize pages.",
     "Content UniWize owns, with a built-in story every week."],
    ["Sponsors Hub", "Sells verified reach: pay per verified check-in or redemption, plus fest sponsorship brokered with an attendance "
                     "report as proof.", "Sells the one thing nobody in this market can prove today."],
], [26, 84, 60])]
s += [P("This builds on ideas already in the team's brainstorm PDFs: the weekly Game Night, a ranked ladder with WhatsApp as notifications, "
        "Society OS and online tournaments.", S)]
s += [KeepTogether([P("The flywheel", H3), flywheel(),
                    P("Each turn makes the next one cheaper. Sponsors fund the reasons to show up, and showing up creates the proof "
                      "sponsors pay for.", S)])]
s += [P("5.4 Re-architected P&amp;L: one season across 6 colleges", H3)]
s += [table([
    ["Line", "Amount", "Basis (all ASSUMPTION unless stated)"],
    ["Entry fees", "Rs 59,600", "400 players x Rs 149"],
    ["Title sponsor", "Rs 75,000", "Below a mid-size fest's Rs 90,000 associate tier (Ignisense, SOURCED)"],
    ["Local sponsors", "Rs 40,000", "4 cafes, gyms or coaching centres x Rs 10,000"],
    ["Sampling at the finals", "Rs 50,000", "Campus sampling deals start from Rs 50,000 (Coll-Edge Connect, SOURCED)"],
    ["Revenue", "Rs 2,24,600", ""],
    ["Venues", "Rs 52,000", "40 hours x Rs 1,300 for neutral venues and finals (DDA rate, SOURCED); home games on college courts"],
    ["Prizes", "Rs 35,000", "Partly in kind from sponsors"],
    ["Creator content", "Rs 16,000", "8 match reels x Rs 2,000"],
    ["Referees and volunteers", "Rs 20,000", "Stipends"],
    ["Tools", "Rs 8,000", "Forms, hosting, printing QR codes, utility messages"],
    ["Costs", "Rs 1,31,000", ""],
    ["Contribution per season", "Rs 93,600", "About 42% margin (COMPUTED)"],
], [50, 30, 90], bold_rows=(5, 11, 12), shade_rows=(5, 11, 12))]
s += [Spacer(1, 4), table([
    ["Year view", "6 colleges (year 1)", "15 colleges (year 2 target)"],
    ["Two seasons, contribution", "Rs 1,87,200", "Rs 6,78,000 (1,000 players, Rs 3 lakh title sponsor)"],
    ["Winter indoor and online ladder", "Rs 20,000", "Rs 50,000"],
    ["Fest sponsorship brokered with proof, at 12%", "Rs 1,80,000 (on Rs 15 lakh)", "Rs 3,00,000 (on Rs 25 lakh)"],
    ["League media and creator campaigns, net", "Rs 1,00,000", "Rs 2,00,000"],
    ["Total a year", "about Rs 4.9 lakh", "about Rs 12.3 lakh"],
    ["Share of four Rs 25,000 salaries (Rs 12 lakh)", "about 40%", "about 100%"],
], [62, 46, 62], bold_rows=(5,), shade_rows=(5,))]
s += [Spacer(1, 4), P("Ruthless note: even the better model is a lifestyle-scale business at 6 colleges. It pays a team of four only at 12 to 15 "
                      "colleges with a title sponsor around Rs 3 lakh a season. It becomes venture-scale only if the ledger itself, "
                      "verified attendance data, becomes the product sold across Delhi and then other cities.")]
s += [P("5.5 The 10x counter-move: the Delhi Campus Ledger", H3)]
s += bullets([
    "<b>What it is.</b> Every check-in at a Ladder Night, a society event or a fest gate becomes a consented, verified attendance record. "
    "Over a year that is a ledger of who really shows up, per society, per event and per college.",
    "<b>The contrarian truth (monopoly lens).</b> Most college footfall numbers are guesses, and the first organisation that can prove "
    "attendance will set the price of campus sponsorship in Delhi. Fests claim figures like 1.5 lakh (Engifest, 2020) and 17,000 "
    "(Ignisense), and sponsors \"are always skeptical\". A verified ledger turns sponsorship from a favour into a purchase.",
    "<b>Why it is 10x.</b> Today a sponsor gets a logo and a claimed number. UniWize gives a verified count, a redemption rate and a "
    "repeat audience every week.",
    "<b>Network effects.</b> Each society that uses the check-in adds records. Each college that joins the league makes the rankings "
    "more meaningful for every other college; rivalry is the network effect.",
    "<b>Graduation becomes a pipeline, not churn.</b> Graduates earning Rs 15 LPA in Gurugram and Noida want the same league as working "
    "adults. Volo built a US business on adult social leagues; alumni and corporate leagues are where consumer revenue is.",
])
s += [P("5.6 Stop list", H3)]
s += bullets([
    "Stop building the four-hub app. Don't write app code until H2 in Section 7 passes.",
    "Stop planning in-app chat. WhatsApp wins; use it as the notification layer.",
    "Drop anonymous profiles.",
    "Drop open event submissions with moderator checks. Curate instead.",
    "Stop selling flat Rs 1,500 cafe reels. Sell per verified redemption.",
    "Stop counting sign-ups. Count weekly active players, check-ins and paid sponsors.",
])

# ======================================================================= 6. trojan horse
s += [CondPageBreak(80*mm), P("6. Trojan horse and unfair wedge", H2)]
s += [P("6.1 The atomic customer", H3)]
s += [table([
    ["The atomic user: the stranded intermediate player", "The atomic payer: the fest sponsorship lead, November to January"],
    ["A second- or third-year DTU student who plays badminton, table tennis or chess at a decent level, whose old group graduated or "
     "has clashing timings, and who wants an evenly matched game twice a week and a reason to improve. <b>Pain: warm, not on fire.</b> "
     "WhatsApp sort of works for them, so UniWize must offer what WhatsApp can't: a rating, a ladder, rivals and prizes.",
     "The student who must raise lakhs before February, is turned down by about 90% of the companies approached, and faces sponsors who "
     "doubt the footfall. <b>Pain: hair on fire.</b> Verified numbers help them close. Second payer: the owner of a cafe, gym or PG "
     "within 2 km who wants student footfall in off-peak hours and will pay per verified visit."],
], [85, 85])]
s += [P("6.2 The Trojan horse: the UniWize Ladder (build in 3 to 5 days, run for 4 weeks)", H3)]
s += [P("What it looks like: a small sports ladder. What it really is: the verified-attendance ledger and the sponsor-redemption rails. "
        "<b>Pragmatism lens:</b> run it by hand on free tools; no app code.")]
s += [table([
    ["Part", "How to build it with free tools"],
    ["Sign-up", "Google Form: DTU email, name, phone, sport, self-rated level, an 18+ confirmation and one plain-language consent line."],
    ["Ratings", "Google Sheet that updates an Elo rating after each result."],
    ["Check-in", "A QR code at the court that opens a pre-filled form. The timestamp is the verified attendance record."],
    ["Leaderboard", "A free static page fed from the sheet, plus a weekly top-10 Instagram story."],
    ["Notifications", "A WhatsApp Community with an announcement channel. Free; no Business API needed."],
    ["Format", "Two Ladder Nights a week on campus courts (badminton, table tennis) straight after classes, plus a weekly online chess "
               "arena on a free chess site."],
    ["Sponsor hooks", "A cafe funds the weekly prize. Every check-in gets a cafe redemption code, and the cafe pays per redemption."],
], [30, 140], bold_first=True)]
s += [Spacer(1, 3), P("Why it is a Trojan horse: to students it is a game, to societies it is a free check-in tool, and to sponsors it is "
                      "proof. Competitors see a college club and ignore it.")]
s += [P("6.3 Three unconventional distribution loops", H3)]
s += numbered([
    "<b>Challenge links and college boards.</b> Any player can challenge anyone ranked above them with a link. Results go on a public "
    "board, and a college-versus-college board makes the losing side recruit stronger players. Rivalry spreads the league without ads.",
    "<b>Society-in-a-box.</b> Give any society free QR check-in and a verified attendance report after its event. Societies use the "
    "report to raise sponsorship and push their members to check in. Society heads become distributors because the tool helps them, "
    "not because of a discount.",
    "<b>Sponsor-funded acquisition.</b> Merchants pay per verified check-in or redemption, and turfs give empty off-peak hours for "
    "traffic. Each new sponsor funds prizes that attract more players, and more players mean more redemptions, which makes sponsors "
    "renew.",
])
s += [P("6.4 Your unfair advantages, honestly", H3)]
s += bullets([
    "You are inside DTU. You can book courts, talk to the sports council and society heads, and run a Ladder Night this week. An "
    "incumbent can't do that from outside the campus.",
    "DTU already runs Aahvaan (100 colleges, 2,000+ athletes and 40,000 footfall in 2020) and Engifest. The inter-college contacts "
    "exist.",
    "Your costs are near zero for the next 30 days. Use that to do things that don't scale.",
    "What you don't have: capital, a brand or a product. Don't pretend otherwise in investor meetings.",
])

# ======================================================================= 7. verdict and protocol
s += [PageBreak(), P("7. Final verdict and 30-day validation protocol", H2)]
s += [P("7.1 Scorecard", H3)]
s += [table([
    ["Dimension", "As pitched", "After pivot", "Why"],
    ["Problem severity", "4", "6", "Students' pain is warm: WhatsApp works badly but works. The sponsorship lead's pain is on fire."],
    ["Market size", "4", "5", "DTU alone caps the current plan at hobby scale. Brand budgets for inter-college competition and campus "
                              "activation are real (SKOAR! Rs 30 lakh pool; Krafton Rs 2 crore+; Mood Indigo titles Rs 1 to 3 crore)."],
    ["Defensibility and moat", "2", "6", "As pitched, anyone can copy it and WhatsApp is the incumbent. After the pivot: rating history, "
                                         "rivalries, society relationships and a verified-attendance ledger."],
    ["Physical and technical feasibility", "7", "7", "Easy to build. Smog, courts and safety are manageable with indoor and online formats."],
    ["Distribution ease", "6 inside DTU, 3 beyond", "6", "Inside DTU you have access. Beyond it, a four-hub app has no loop; rivalry and "
                                                        "the society tool give the league one."],
    ["Average", "4.6", "6.0", "As pitched uses 6 for distribution, since launch is at DTU."],
], [38, 22, 18, 92], bold_rows=(6,), shade_rows=(6,))]
s += [Spacer(1, 4), callout("<b>The raw call: PIVOT.</b> Not Fund: there is no evidence yet that anyone pays, and the four-hub plan has no "
                            "moat. Not Kill: there is a real, opaque, overpriced spot in this market, verified student attendance for "
                            "sponsors, and this team is unusually well placed to test it cheaply from inside DTU. Pivot to one league "
                            "and one ledger, and let three experiments decide.")]
s += [P("7.2 Three falsifiable hypotheses", H3)]
HW = [26, 144]
s += [KeepTogether([P("H1. Retention beats WhatsApp", H3), table([
    ["Hypothesis", "If DTU's intermediate players get two scheduled Ladder Nights a week with ratings and a public leaderboard, they will "
                   "keep coming back instead of drifting into private WhatsApp games."],
    ["Experiment", "Run the UniWize Ladder for 4 weeks (19 October to 15 November): badminton and table tennis on campus courts, plus a "
                   "weekly online chess arena. Count unique verified players, week-by-week return and no-shows."],
    ["Pass", "At least 120 unique verified players; at least 40% of week-1 players play again in week 3 or 4; no-shows at most 15% of "
             "confirmed slots."],
    ["Fail", "Fewer than 50 unique players, or under 20% of week-1 players come back in week 3 or 4."],
], HW, head=False, bold_first=True)])]
s += [KeepTogether([P("H2. Someone pays for verified reach", H3), table([
    ["Hypothesis", "Local businesses and fest or society sponsorship leads will pay in advance for verified student attendance and "
                   "redemptions."],
    ["Experiment", "Pitch 25 businesses within 2 km of DTU and 10 fest or society sponsorship leads. Offer businesses Rs 5,000 a month "
                   "plus Rs 20 per verified redemption, and fests 12% of sponsorship closed with a verified attendance report. Run the "
                   "Task 4 November creator pilot inside this test, as the content part of the sponsor package."],
    ["Pass", "At least 3 paying sponsors, at least Rs 15,000 collected upfront in total, and at least 1 renewal or second payment by day 30."],
    ["Fail", "Zero paid after 25 pitches."],
], HW, head=False, bold_first=True)])]
s += [KeepTogether([P("H3. Societies and other colleges supply the network", H3), table([
    ["Hypothesis", "Societies and other colleges will adopt UniWize's check-in because verified numbers help them win sponsors."],
    ["Experiment", "Offer free QR check-in and a verified attendance report to 15 DTU societies. Host one four-college fixture day on "
                   "Saturday 14 November."],
    ["Pass", "At least 6 societies use it at a real event; at least 1,000 consented check-ins in total; at least 2 other colleges send "
             "players to the fixture day."],
    ["Fail", "2 societies or fewer, and no other college."],
], HW, head=False, bold_first=True)])]
s += [P("Results in between pass and fail mean: change one thing (time slot, sport, prize or offer) and rerun for two weeks.", S)]
s += [P("7.3 Decision rules", H3)]
s += [table([
    ["Result", "Do this"],
    ["All three pass", "Build the minimum ladder and ledger web app. Pitch a spring 2027 season title sponsor. Expand to 6 colleges from "
                       "January to March 2027."],
    ["H2 passes, H1 fails", "Drop the consumer league. Sell verified check-in and attendance reports to societies and brands: the ledger "
                            "without the league."],
    ["H1 passes, H2 fails", "For now it is a club, not a company. Write no app code. Test a different payer for 30 more days (venues' "
                            "off-peak hours, brand-funded tournaments), and kill it if that fails too."],
    ["H1 and H2 both fail", "Kill UniWize as a company and keep the learnings."],
    ["Only H3 fails", "Stay at one college for another season. Don't pitch an inter-college season sponsor yet."],
], [40, 130], bold_first=True)]
s += [P("7.4 The 30 days, week by week", H3)]
s += [table([
    ["Week", "Dates", "Do"],
    ["0", "12 to 18 Oct", "Build the kit in 3 to 5 days: form, Elo sheet, QR codes, leaderboard, WhatsApp Community. Book campus courts "
                          "through the sports council. Recruit 6 to 10 ladder captains. Write a one-page sponsor offer and the consent "
                          "text. List 25 businesses within 2 km and 10 fest or society sponsorship leads. Start the interviews below."],
    ["1", "19 to 25 Oct", "Ladder Nights 1 and 2, chess arena 1. Pitch 10 businesses. Offer free check-in to 5 societies."],
    ["2", "26 Oct to 1 Nov", "Ladder Nights 3 and 4. First weekly top-10 story. Pitch 10 more businesses and 5 fest leads. 5 more "
                             "societies."],
    ["3", "2 to 8 Nov", "Diwali is on Sunday 8 November: keep one Ladder Night and run the online chess arena. Follow up on pitches "
                        "and collect first payments. 5 more societies."],
    ["4", "9 to 15 Nov", "Ladder Nights 5 and 6, indoors if the air is bad. Four-college fixture day on Saturday 14 November. Ask "
                         "sponsors to renew."],
    ["Decision", "16 to 17 Nov", "Score each hypothesis against its pass and fail lines, and decide in one meeting."],
], [18, 28, 124])]
s += [P("7.5 Interview script for week 0 and week 1 (pragmatism lens: talk to users)", H3)]
s += bullets([
    "<b>15 players:</b> When did you last play with someone new, and how did you find them? What stopped you playing more this month? "
    "Would a rating and a weekly ladder bring you back?",
    "<b>5 fest or society sponsorship leads:</b> How many companies did you approach last season, and how many paid? What did sponsors "
    "ask you to prove? Would a verified attendance report have turned a refusal into a yes?",
    "<b>10 business owners near campus:</b> What did your last student promotion cost, and how many students came? Would you pay per "
    "verified visit instead?",
])
s += [P("7.6 What to tell investors now", H3)]
s += [P("Stop pitching four hubs. Go back in 30 days with three numbers: weekly active ladder players and their week-3 return rate, rupees "
        "collected from sponsors, and consented check-ins from societies. A small team with 120 retained players and Rs 15,000 of sponsor "
        "cash is more fundable than a big deck.")]
s += [P("The council in five lines", H3)]
s += [table([
    ["Lens", "Line"],
    ["First principles", "The atoms are court-hours, phones and evenings, and UniWize owns none of them. Own the verified record of "
                         "who showed up."],
    ["Monopoly", "Own one ladder at one college completely before touching a second hub or a second city."],
    ["Pragmatism", "Run Ladder Nights by hand with a Google Sheet. Write no code until someone pays."],
    ["Inversion", "It dies by fighting WhatsApp, counting sign-ups and letting strangers meet anonymously. Do the opposite."],
    ["Flywheel", "Players create check-ins, check-ins earn sponsor money, sponsor money buys prizes and courts, and prizes bring more "
                 "players."],
], [32, 138], bold_first=True)]

# ======================================================================= appendices
s += [PageBreak(), P("Appendix A. Key numbers and their status", H2)]
s += [table([
    ["Number", "Value", "Status", "Replace with"],
    ["DTU enrolment", "12,247", "SOURCED (NIRF 2025)", "No change needed"],
    ["DU enrolment", "about 2.6 lakh", "Estimate (Creators Hub study, from Careers360 admissions)", "DU's official figure"],
    ["Share of students who play regularly", "25%", "ASSUMPTION", "Week-0 interviews and sign-up counts"],
    ["Year-1 adoption among players", "10%", "ASSUMPTION", "H1 result"],
    ["Players free in a given slot", "15%", "ASSUMPTION", "Ladder Night turnout"],
    ["Creator campaign net to UniWize", "Rs 270", "COMPUTED (Creators Hub study)", "Pilot invoices"],
    ["Campaigns a month at DTU", "16", "ASSUMPTION", "H2 result"],
    ["Featured listings a month", "8 x Rs 500", "ASSUMPTION", "Organiser interviews"],
    ["Fest sponsorship brokered", "Rs 3 lakh (current plan); Rs 15 lakh (pivot)", "ASSUMPTION", "H2 result"],
    ["Gross margin", "70%", "ASSUMPTION", "Actual costs"],
    ["User lifetime", "2 years", "ASSUMPTION (generous)", "Cohort data"],
    ["Meta install cost, India", "$1.18 (about Rs 100)", "SOURCED (Superads)", "Your own test campaign, if ever"],
    ["Day-30 retention, social apps", "3.9%", "SOURCED (Plotline)", "Your cohorts"],
    ["WhatsApp marketing message", "Rs 0.8631", "SOURCED (MyOperator)", "Meta's current rate card"],
    ["Season entry fee", "Rs 149", "ASSUMPTION", "Price test in H1"],
    ["Title sponsor, 6-college season", "Rs 75,000", "ASSUMPTION, below Ignisense's Rs 90,000 associate tier", "H2 and spring pitches"],
    ["Exchange rate", "Rs 85 per $", "ASSUMPTION", "Current rate"],
    ["AI cost per poster", "about 2 paise", "COMPUTED: about 1,500 input and 200 output tokens at Claude Haiku 5.5 rates ($0.10 and "
                                            "$0.50 per million)", "Actual usage"],
], [44, 34, 52, 40])]

s += [P("Appendix B. Sources and method", H2)]
s += [P("<b>Method.</b> Research was done on 12 October 2026 with web search and page reads across the five dimensions in the brief: "
        "incumbents and funded competitors, the startup graveyard, real customer pain, physical and regulatory reality, and industry "
        "benchmarks. Reddit could not be read from our research environment, and a startup database (Tracxn) blocked our reader. Scale "
        "figures are the companies' own claims unless stated. Legal points are summaries from secondary sources; check the primary text "
        "or a lawyer before relying on them. The pre-mortem percentages are judgement, not statistics.", S)]
groups = [
    ("Competitors and market", [
        ("Playo on the App Store", "https://apps.apple.com/app/id1018786950"),
        ("YourStory, Meet Playo (Jan 2019)", "https://yourstory.com/2019/01/meet-playo-new-player-going-global"),
        ("Kimola, Playo review analysis", "https://kimola.com/reports/unlock-insights-into-playo-sports-app-customer-feedback-google-play-158174"),
        ("Inc42, Hudle financials", "https://inc42.com/company/hudle/financials/"),
        ("Inc42, Unstop financials", "https://inc42.com/company/unstop/financials/"),
        ("Entrepreneur India, Unstop passes 20M users (4 Feb 2025)", "https://india.entrepreneur.com/news-and-trends/youth-engagement-and-hiring-platform-unstop-hits-user/486547"),
        ("Lapaas Voice, District revenue Q1 FY27", "https://lapaasvoice.com/district-q2-revenue-jumps-53-6-as-going-out-business-gains-momentum/"),
        ("Unrest (DU campus network)", "https://unrest-du-verse.vercel.app/"),
        ("Yano on Product Hunt", "https://www.producthunt.com/p/yano-ticketing-for-indian-organizers/yano"),
        ("Eventopia on Peerlist", "https://peerlist.io/harjot/project/eventopia"),
        ("dev.to, a fest replaces Google Forms and UPI screenshots", "https://dev.to/animesh_gupta_705a19fc6f8/how-a-college-cultural-fest-replaced-google-forms-upi-screenshots-and-a-name-check-queue-2825"),
        ("NapoleonCat, Instagram users in India", "https://napoleoncat.com/stats/instagram-users-in-india/"),
        ("Coll-Edge Connect, for brands", "https://www.colledgeconnect.in/for-brands"),
        ("Built In Hyderabad, Student Tribe", "https://builtinhyderabad.in/company/student-tribe"),
        ("The News Minute, StuMagz (28 Nov 2018)", "https://www.thenewsminute.com/article/t-hub-turns-3-meet-stumagz-which-created-india-s-first-digital-campus-ecosystem-92359"),
        ("exchange4media, Hindustan Fresh on Campus", "https://www.exchange4media.com/marketing-initiative-news/hindustan-fresh-on-campus-is-back-155865.html"),
        ("Mediainfoline, UNiDAYS launches in India (28 Sep 2021)", "https://www.mediainfoline.com/brand/unidays-launches-in-india"),
        ("ProductMint, UNiDAYS business model", "https://productmint.com/unidays-business-model-how-does-unidays-make-money/"),
        ("Buddy4Study, student discounts in India", "https://www.buddy4study.com/article/student-discounts-india"),
        ("WebProNews, Fizz (1 Jul 2026)", "https://www.webpronews.com/fizz-surges-to-3-5m-monthly-users-on-300-north-american-campuses/"),
        ("Digit, SKOAR! College Cup Delhi (Dec 2025)", "https://www.digit.in/news/gaming/digit-times-network-announces-skoar-college-cup-delhi-edition-with-massive-rs-30-lakh-prize-pool.html"),
        ("BW Businessworld, Krafton campus tour 2024", "https://businessworld.in/article/krafton-india-launches-esports-college-campus-tour-2024-across-india-537295"),
        ("Daily Excelsior, Red Bull Campus Cricket (May 2019)", "https://www.dailyexcelsior.com/news/archive/over-300-colleges-across-30-cities-compete-for-red-bull-campus-cricket"),
        ("The Bridge, Aahvaan 2020 at DTU", "https://thebridge.in/news/dtu-to-host-north-indias-largest-inter-college-sports-fest-aahvaan-2020/"),
        ("Footy Addicts, about", "https://footyaddicts.com/about"),
        ("Volo Sports, about", "https://volosports.com/about-us"),
        ("Campus Rec Magazine, IMLeagues (2015)", "https://campusrecmag.com/2477-2/"),
    ]),
    ("Graveyard", [
        ("TechCrunch, Facebook shuts down Campus (2 Mar 2022)", "https://techcrunch.com/2022/03/02/facebook-is-shutting-down-its-college-student-only-social-network-campus/"),
        ("Wikipedia, Yik Yak", "https://en.wikipedia.org/wiki/Yik_Yak"),
        ("Harvard D3, Homejoy's demise", "https://d3.harvard.edu/platform-digit/submission/homejoys-not-so-joyous-demise/index.html"),
        ("Dealroom, Playmaker lacked a moat", "https://app.dealroom.co/news/note/playmaker-social-layer-lacks-moat"),
        ("Wikipedia, Odyssey (website)", "https://en.wikipedia.org/wiki/Odyssey_(website)"),
        ("IBTimes, Secret shuts down", "https://www.ibtimes.com/secret-anonymous-app-shut-down-after-failing-attract-college-students-way-rival-yik-1902385"),
    ]),
    ("Customer pain and sponsorship", [
        ("Deccan Chronicle, the pain of college fests (22 Jul 2015)", "https://www.deccanchronicle.com/150722/lifestyle-offbeat/article/only-pain-college-fests"),
        ("Ignisense 2025 sponsorship proposal (SIIB)", "https://siib.ac.in/wp-content/uploads/2025/01/Official-Sponsorship-Proposal-Ignisense-2025.pdf"),
        ("KSVerse, IIT fest budgets (16 Jul 2026)", "https://ksverse.in/blogs/culture/iit-fest-budgets-mood-indigo-shaastra"),
        ("Wikipedia, Engifest", "https://en.wikipedia.org/wiki/Engifest"),
        ("CollegeDekho, DU college fests", "https://www.collegedekho.com/amp/articles/delhi-university-college-fests/"),
        ("Careers360, DU guidelines for events (28 Oct 2022)", "https://news.careers360.com/delhi-university-issues-guidelines-for-all-colleges-departments-for-events-fests/amp"),
    ]),
    ("Physical, legal and regulatory", [
        ("Tribune, CAQM orders suspension of outdoor sports", "https://www.tribuneindia.com/news/delhi/caqm-warns-of-health-risks-orders-suspension-of-outdoor-sports-in-delhi-ncr"),
        ("DDA, DSC-17 booking charges", "https://dda.gov.in/sites/default/files/sports/ground_table_court_booking_charges_at_dda_dsc-17.pdf"),
        ("Careers360, DTU's new hostels (20 Jul 2022)", "https://news.careers360.com/dtu-gets-2-new-hostels-accommodate-1000-more-students"),
        ("Careers360, DTU placements (NIRF)", "https://www.careers360.com/university/delhi-technological-university-delhi/placement"),
        ("Sansa Legal, DPDP compliance before May 2027", "https://www.sansalegal.com/post/how-to-comply-with-the-dpdp-act-2023-before-the-may-2027-enforcement-deadline"),
        ("exchange4media, influencer fines under CCPA guidelines", "https://www.exchange4media.com/digital-news/influencers-can-be-fined-upto-rs-50-lakh-for-misleading-consumers-as-per-new-guidelines-124905.html"),
        ("MyOperator, WhatsApp Business API pricing India 2026", "https://myoperator.com/blog/whatsapp-business-api-pricing-india-2026"),
        ("respond.io, WhatsApp general-purpose chatbot ban", "https://respond.io/blog/whatsapp-general-purpose-chatbots-ban"),
        ("ClearTax, TCS under GST", "https://cleartax.in/s/tcs-under-goods-and-services-tax"),
        ("PRS India, Online Gaming Bill 2025", "https://prsindia.org/billtrack/the-promotion-and-regulation-of-online-gaming-bill-2025"),
        ("TaxGuru, Section 43B(h) and MSME payments", "https://www.taxguru.in/income-tax/section-43bh-msme-payment.html"),
        ("Outlook Money, UPI in September 2026", "https://www.outlookmoney.com/banking/upi-processes-2407-billion-transactions-worth-rs-2937-lakh-crore-in-september"),
        ("SmartPuja, Diwali 2026 date", "https://www.smartpuja.com/blog/diwali-2026-date-lakshmi-puja-muhurat-vidhi/"),
    ]),
    ("Benchmarks", [
        ("Plotline, retention rates by industry (Nov 2025)", "https://www.plotline.so/blog/retention-rates-mobile-apps-by-industry"),
        ("Superads, Meta cost per install in India", "https://www.superads.ai/facebook-ads-costs/cost-per-app-install/india"),
        ("exchange4media, Meta India FY24 gross ad revenue Rs 22,730 crore", "https://www.exchange4media.com/advertising-news/facebook-india-reports-robust-profit-growth-as-digital-advertising-expands-138398.html"),
    ]),
    ("UniWize's own files", [
        ("Team proposal (UniWize.pdf), Aditya Kumar's answers (9 Oct 2026) and the 25-video roadmap photos", "uploaded to this project"),
        ("Creators Hub quantitative feasibility (Oct 2026), which cites Kofluence, Socialinsider, NIRF and Careers360", "/mnt/project-files/uniwise/creators-hub/"),
        ("Brainstorm PDFs (workflow, zero-budget marketing, Creator Hub launch plan, new ideas)", "/mnt/project-files/uniwise/brainstorm/"),
    ]),
]
n = 0
for g, items in groups:
    entries = []
    for title, url in items:
        n += 1
        entries.append(Paragraph(_chk(f"{title}. <font color='#2a78d6'>{url}</font>"), SRC, bulletText=f"{n}."))
    s += [KeepTogether([P(g, H3S)] + entries[:2])] + entries[2:]

# Keep headings off the bottom of a page: a sub-heading needs room for a few lines of what follows it.
_flow = []
for f in s:
    if isinstance(f, Paragraph) and f.style.name == "h3":
        _flow.append(CondPageBreak(30*mm))
    _flow.append(f)
s = _flow

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm,
                        title="UniWize Olympus Founding Council review", author="UniWize core team",
                        subject="Pivot verdict, one league and one ledger, and a 30-day validation protocol")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("ok", OUT)
