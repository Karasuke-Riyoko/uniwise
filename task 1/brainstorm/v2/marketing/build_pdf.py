"""Builds UniWize_Zero_Budget_Marketing_v2.pdf. Run model.py and charts.py first (same UW_BUILD dir)."""
import json, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Image,
                                CondPageBreak)

D = os.environ.get("UW_BUILD", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
OUT = os.environ.get("UW_OUT", "/mnt/project-files/uniwise/brainstorm/v2/UniWize_Zero_Budget_Marketing_v2.pdf")
o = json.load(open(os.path.join(D, "model_out.json")))
mc, base, bc, greedy, tor = o["mc"], o["base"], o["base_chan"], o["greedy"], o["tornado"]

INK, INK2, ACC, RULE = colors.HexColor("#0b0b0b"), colors.HexColor("#52514e"), colors.HexColor("#2a78d6"), colors.HexColor("#d9d8d3")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=INK, spaceAfter=4)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=9.5, leading=13, textColor=INK2, spaceAfter=8)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=8, spaceAfter=5)
H3 = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=9.4, leading=13, textColor=INK, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=7.8, leading=10.2, textColor=INK2)
BUL = ParagraphStyle("bul", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2.5)
BOX = ParagraphStyle("box", parent=B, fontSize=9.4, leading=13.2, spaceAfter=0)
TC = ParagraphStyle("tc", parent=B, fontSize=8, leading=10.2, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold")
TCB = ParagraphStyle("tcb", parent=TC, leftIndent=8, bulletIndent=0, spaceAfter=1.5)
SRC = ParagraphStyle("src", parent=B, fontSize=7.6, leading=9.8, leftIndent=16, firstLineIndent=-16, spaceAfter=2)


def P(t, st=B): return Paragraph(t, st)
def bullets(items): return [Paragraph(i, BUL, bulletText="•") for i in items]
def cell_bullets(items): return [Paragraph(i, TCB, bulletText="•") for i in items]
def numbered(items): return [Paragraph(i, BUL, bulletText=f"{n}.") for n, i in enumerate(items, 1)]
def r10(x): return f"{int(round(x / 10.0) * 10):,}"
def n0(x): return f"{x:,.0f}"


def table(rows, widths, head=True, zebra=False):
    data = [[c if isinstance(c, list) else Paragraph(str(c), TH if (head and i == 0) else TC) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if head else 0)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK),
          ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("TOPPADDING", (0, 0), (-1, -1), 2.6),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    t.setStyle(TableStyle(st))
    return t


def callout(text):
    t = Table([[Paragraph(text, BOX)]], colWidths=[170 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef4fc")), ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def img(name, w=170):
    path = os.path.join(D, name)
    iw, ih = ImageReader(path).getSize()
    return Image(path, w * mm, w * mm * ih / iw)


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(INK2)
    c.drawString(20 * mm, 10 * mm, "UniWize | Zero-budget marketing, version 2 (Task 2) | October 2026")
    c.drawRightString(190 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()


s = []
# =====================================================================================================  1. one page
s += [P("Reaching All of DTU for Rs 0: Version 2", H1),
      P("Task 2 of the team brainstorm, redone with research: what campus startups in India and abroad actually did, what it "
        "means for UniWize at DTU, a channel model and a dated plan. For the UniWize core team, 12 October 2026. Numbers in "
        "[brackets] point to the sources at the end.", SUB),
      P("1. The answer on one page", H2),
      callout("<b>Money is not what we are short of. Density is.</b> Most of the campus and community apps we studied that "
              "failed had plenty of money. They died because people had nothing to come back for, used the product too rarely, "
              "stopped trusting it, or the numbers were fake. What wins a campus is enough DTU students doing something on "
              "UniWize at the same time that the next student finds a game or an event waiting. With zero budget we buy that "
              "with time: about 230 team-hours over 30 days, spent on the roughly 250 students who control attention on campus, "
              "on product loops that turn every use into an invite, and on judging every channel by who is still active in week 4."),
      Spacer(1, 3), P("Six moves", H3)]
s += numbered([
    "<b>Win DTU's main campus first, one slice at a time.</b> Lead with Community Hub (a game tonight) plus a weekly Events feed. "
    "Keep Creators Hub and Sponsors Hub out of student-facing marketing until there is an audience to sell. Facebook reached "
    "about two-thirds of Harvard in two weeks before opening college by college [1][3]; Fizz had 10% of Stanford in its first "
    "week and about 95% within a year [6].",
    "<b>Market to the hard side first.</b> Captains, society heads, hostel reps and class reps, about 250 people, decide where "
    "everyone else's attention goes. Tinder grew by presenting at sorority meetings and then their brother fraternities [4]; "
    "Unstop grows because organisers bring their own audiences [24].",
    "<b>Make every use an invite.</b> Game and event links that open without an app, as Partiful's invites do [13]; WhatsApp "
    "share cards that carry our mark, as ShareChat's shares did [17]; a perk for both the inviter and the friend, which lifted "
    "Dropbox's sign-ups by 60% [16].",
    "<b>Launch in an hour, not over a month.</b> A private teaser account that opens on Friday 23 October at 5 pm, then Game "
    "Night at 6, so the spike lands on something live. This is the method tbh used on its way to #1 on the US App Store [9][10].",
    "<b>Count students active in week 4, not sign-ups.</b> tbh closed within nine months of reaching #1, Gas within a year of "
    "its peak, and Clubhouse lost 99.8% of its downloads [10][11][21]. The median app keeps 7% of its users at day 30 [45]; "
    "we aim for 25%.",
    "<b>Use the calendar.</b> About four usable weeks remain before DTU's end-terms, with Diwali in the middle; then comes "
    "February's fest season (Invictus alone drew 15,000+ students [35]); DU follows in January, when its even semester opens [38].",
])
s += [Spacer(1, 2), P("Key numbers", H3),
      table([["Question", "Answer", "How sure"],
             ["What 30 days of this plan most likely produces", f"About {r10(base['signups'])} verified sign-ups and "
              f"{r10(base['retained'])} students active in week 4 (planning case)", "Low: built on assumptions"],
             ["Range across 50,000 simulated sprints", f"{r10(mc['signups'][0])} to {r10(mc['signups'][2])} sign-ups and "
              f"{r10(mc['retained'][0])} to {r10(mc['retained'][2])} active in week 4 (10th to 90th percentile)", "Low"],
             ["Team time needed", f"About {r10(base['hours'])} person-hours: roughly 6 people at 10 hours a week, plus a "
              "Founding Crew at 2 to 3 hours each", "Medium"],
             ["If we only have 120 hours", f"About {r10(greedy['120']['signups'])} sign-ups and {r10(greedy['120']['retained'])} "
              "active: the first half of the hours buys about two-thirds of the result", "Medium"],
             ["Best channels per hour", "Captains, the launch-hour teaser, hostel reps, society events, class reps: 7 to 14 "
              "team-minutes per sign-up", "Low until measured"],
             ["Worst channel per hour", "Instagram reels: over 2 hours per sign-up. Reels build trust for later; they will not "
              "bring the first 1,000", "Medium on direction"],
             ["What matters more than any channel", f"Whether students want it and come back: these two swing week-4 actives "
              f"from about {r10(tor[0][1])} to {r10(max(tor[0][2], tor[1][2]))}", "High on direction"]],
            [52, 86, 32]),
      Spacer(1, 3),
      P("Every model input is an assumption unless a source is named (Appendix A); Section 8 turns the riskiest into 30-day tests.", S),
      PageBreak()]

# =====================================================================================================  2. what changed
s += [P("2. What changed from version 1", H2),
      P("The first version's core idea, win the gatekeepers instead of chasing 15,000 students, holds up well against the "
        "research. What it lacked was evidence, numbers, a calendar and a way to tell which channels work. Here is the "
        "difference in one table."),
      table([["", "What"],
             ["<b>Kept</b>", "Gatekeepers over mass reach. Lead with Community Hub plus a weekly events feed. Game Night. Share cards "
              "that turn WhatsApp leakage into a channel. DTU-only verification. Judging channels by users who return. The "
              "'things to avoid' list (spam, fake numbers, permissions, data protection)."],
             ["<b>Changed</b>", cell_bullets([
                 "'Win about 60 gatekeepers' becomes: map about 250 attention-holders, recruit 60 in month one, and rank channels "
                 "by students active per team-hour.",
                 "'About 25 no-cash ambassadors' becomes a selected Founding Crew of 10 to 12 with one real job each, 2 to 3 hours "
                 "a week (Internshala's model [25]), and a revenue share once Sponsors Hub earns (Task 5's franchise idea [61]).",
                 "'Waitlist with jump-the-queue' becomes Founding 500 numbered badges: the product is usable now, so nobody should wait.",
                 "'1,000 sign-ups in month one' is roughly the model's median, not a promise. The real gate is 25% active in week 4.",
                 "Team ideas reworked: discounts for society heads and free membership for class reps become free tools and "
                 "recognition (we have nothing to discount and everything is already free); a free cold drink for signing up "
                 "becomes a vendor-bartered freebie tied to joining a game."])],
             ["<b>New</b>", "The research base (Section 3). DTU's attention map with real numbers (Section 4). The hard-side and "
              "atomic-network framing. The launch hour. Links that work without the app. Women-first safety design. A 13-channel "
              "model with team-hours (Section 6). A dated plan around Dussehra, Diwali, end-terms and fests (Section 7). "
              "Falsifiable tests (Section 8). A pre-mortem (Section 9). A legal checklist covering Delhi's defacement law, the "
              "DPDP Rules 2025 and ASCI (Section 10). DU timing (Section 11). A scored bank of 50 ideas (Section 12)."],
             ["<b>Dropped</b>", cell_bullets([
                 "Posters as a main channel: approved boards only (Section 10), and in the model they sit in the bottom half for "
                 "students still active per team-hour.",
                 "Spreading memes through our own team in other people's groups.",
                 "Leading posters with 'feel lonely?': we lead with a specific, live use instead. Worth a small test, since some "
                 "students may not want to be seen scanning it."])]],
            [24, 146])]

# =====================================================================================================  3. evidence
s += [CondPageBreak(60 * mm), P("3. What the evidence says", H2),
      P("We looked for startups that grew on a campus or in a local community with little or no paid marketing, and for ones "
        "that died, to learn what killed them. One honest finding first: there are few well-documented Indian campus-first "
        "consumer apps, so the Indian evidence below is adjacent (students, sports, local discovery, WhatsApp-led growth). "
        "Where a number is a company's own claim, we say so."),
      P("3.1 Campus apps that won a campus", H3),
      table([["Startup", "What they actually did", "Numbers", "What we copy"],
             ["Facebook (Harvard, 2004)", "Harvard-only at first, with a college email; each new college could see only its own "
              "members; opened college by college as students elsewhere asked for it", "650 users on day one, 4,300 in two "
              "weeks, about 10,000 a month later [1]; 'two-thirds or three-quarters of Harvard in the first two weeks' [3]; about "
              "3 hours to set up each new school [2]", "DTU-only verification; go deep on one campus; let other colleges ask"],
             ["Tinder (USC, 2012)", "A co-founder presented at sorority chapter meetings and had members install the app on the "
              "spot, then visited the matching fraternities; parties where a download was the entry ticket",
              "About 5,000 to about 15,000 users during the campus tour [4][5]", "Win the hard side first; sign people up in person"],
             ["Fizz (Stanford, 2021)", "Campus-only (@college.edu); student ambassadors handing out donuts and merch; worked with "
              "campus meme pages; student moderators", "700+ users (about 10% of undergrads) in week one; about 75% by early 2022; "
              "about 95% of 7,600 by mid-2022 [6]", "Ambassadors and meme pages work. But giveaways inflate downloads [7] and "
              "anonymity brought harassment [6]"],
             ["tbh (2017) and Gas (2022)", "One school at a time: a private Instagram account per school collected follow requests; "
              "at 4 pm, as school let out, it went public with the app link", "tbh: 5M downloads in nine weeks (founder's "
              "account) [9], #1 on the US App Store [10]; Gas: most-downloaded US app in October 2022 [11]",
              "The launch hour. But both closed within about a year [10][11]: a spike without a habit fades"],
             ["Snackpass (Yale, 2017)", "Food ordering with gifting and shared rewards; student groups launch it on each new "
              "campus; parties and tailgates so it feels student-led", "Often 75% of a campus within six months [12]",
              "Student groups as launch partners; social rewards"],
             ["Partiful (US, 2020)", "Event invites sent as a link, often by text; guests do not need the app to respond",
              "Google Play's best app of 2024 [13]; about 500,000 monthly users in early 2025, up 400% (Sensor Tower estimate) [14]",
              "Every game and event is a link that works without the app"]],
            [27, 55, 50, 38]),
      Spacer(1, 4), P("3.2 Indian comparables", H3),
      table([["Who", "What happened", "Lesson for UniWize"],
             ["Unstop (Delhi, 2017)", "Companies and colleges host competitions on it and bring their own audiences; about 6M "
              "students from 20,000+ colleges and about 2M monthly users [24]", "Organisers are the channel. Don't fight Unstop on "
              "national competitions; own the small, local, weekly things at DTU"],
             ["Internshala Student Partners", "About 1,000 student partners run by a 3-person team; 5 to 7% of applicants "
              "selected; 2 to 3 hours a week; paid per registration plus a certificate; some 'inactive from day 1' [25]",
              "Select hard, give one small weekly job, track each person. Certificates add to motivation; they are not the motivation"],
             ["Playo (Bengaluru, 2015)", "Find players and book venues. 20,000 users in year one by word of mouth; 1M by January "
              "2019 with a 55% repeat rate [26]; now says 5M+ players [27]", "Even a funded sports app grew slowly across a city. "
              "A campus is denser. Compete on 'only DTU students', not on 'find players'"],
             ["Hudle and Sportido (Delhi NCR)", "Hudle says it hosts 1 lakh games a month at 1,300 venues in 60 cities [28] "
              "(company claim). In 2023 it bought a controlling stake in Sportido, a 2016 Noida app for finding players [29]",
              "Delhi already has player-finding apps. Our edge: college verification, the same timetable, walking distance"],
             ["LBB (Delhi, 2011)", "Began as a Tumblr blog of things to do in Delhi; 10,000 Delhi users by 2013; about 70 to 75% "
              "of growth organic [30]", "Curation alone builds an audience: the Monday 'What's on at DTU' card"],
             ["ShareChat", "Content shared to WhatsApp carried a 'shared by ShareChat' watermark, which drove brand recall and "
              "organic installs [17]", "WhatsApp leakage can be our channel: every card carries our mark and link"],
             ["Hike (2012 to 2021)", "100M+ users at its peak; shut down because the 'network effect [was] too strong' [18]",
              "Never try to replace WhatsApp chat. Sit on top of it"]],
            [30, 78, 62]),
      Spacer(1, 4), P("3.3 The graveyard", H3),
      table([["Startup", "Cause of death", "What we do differently"],
             ["Yik Yak (2013 to 2017)", "Anonymous campus posts led to bullying and school bans; downloads fell 76% in 2016; once "
              "valued at $350M+, its assets sold for about $1M [19]", "Verified names, report and block, no anonymous feed"],
             ["BeReal", "Spread on campuses partly through a paid ambassador programme; daily users fell from about 15M (October "
              "2022) to about 6M by spring 2023 [20]", "Ambassadors can start growth; only a weekly reason keeps it"],
             ["tbh, Gas, Clubhouse", "Top of the charts, then gone: tbh closed for 'low usage', Gas after a steep decline, "
              "Clubhouse downloads down 99.8% from their peak [10][11][21]", "Week-4 activity is the target, not downloads"],
             ["Plancast (2009 to 2012)", "An event-sharing site. Its founder: plans are too occasional to build a habit, the "
              "content was too thin, and people want a personal invitation from a friend [22]", "Events alone are not frequent "
              "enough; sport gives a weekly habit; invites come from friends"],
             ["IRL (2023)", "Claimed 20M users; 95% turned out to be bots; shut down after raising $200M+ [23]",
              "Show real, small, growing numbers"]],
            [30, 88, 52]),
      Spacer(1, 4), P("Seven lessons", H3)]
s += numbered([
    "<b>Density before reach.</b> Every campus win went deep in one place before going wide [1][3][6][12].",
    "<b>The hard side decides.</b> The few who create activity (organisers, captains) matter more than the many who consume "
    "it: Uber's 'power drivers' handle 60% of its trips [43].",
    "<b>Verification is both the moat and the safety feature</b> [1][6].",
    "<b>The product is the marketing.</b> Invites, share cards and no-app links did more than ads [13][15][16][17].",
    "<b>Frequency beats hype.</b> Spikes without a weekly reason fade [10][11][20][21][22].",
    "<b>Trust is the asset.</b> Anonymity, harassment and fake numbers end campus apps [6][19][23].",
    "<b>Ride WhatsApp; don't fight it</b> [17][18].",
])

# =====================================================================================================  4. DTU map
s += [CondPageBreak(75 * mm), P("4. First principles: DTU's attention map", H2),
      P("4.1 DTU in numbers", H3),
      table([["Fact", "Number", "So what"],
             ["Students on roll", "13,189 UG and PG plus 1,381 PhD scholars [31]", "About 12,500 reachable on the main campus; "
              "we leave out most BBA and MBA students at the East Delhi campus in Vivek Vihar [33]"],
             ["B.Tech students", "10,431, about 2,600 a year [31]", "If sections hold about 65 (assumption), about 160 class "
              "reps can reach every B.Tech student"],
             ["Women", "2,689, or 20%; 14% of B.Tech [31]", "Safety design and women hosts are not optional. Girls' hostel reps are "
              "a key channel"],
             ["From outside Delhi", "6,812 (52%), including 510 from abroad [31]", "Half the campus arrived without a local circle. "
              "That is the strongest need for 'people to play with'"],
             ["Hostel beds", "About 2,700 (1,105 for women, 1,605 for men) after two hostels opened in 2022 [32]",
              "Most outstation students must live in PGs or commute (inference): PG clusters and evening slots matter"],
             ["Fests", "Invictus 2025: 15,000+ students, 80+ activities by 22 societies [35]. Aahvaan 2020: 2,000+ athletes from "
              "about 100 colleges, 40,000 footfall [36]. Engifest 2020: listed at 1.5 lakh+ [34]", "February is the year's "
              "biggest audience. Plan for it now"],
             ["Exams", "In 2025 the end-term date sheet came out on 31 October and the exams ran in November and December; "
              "mid-terms fall around March [37]", "Expect end-terms from late November 2026 (inference): about four campaign "
              "weeks are left"]],
            [28, 64, 78]),
      Spacer(1, 4), P("4.2 Who controls attention: the 250", H3),
      table([["Who", "How many (estimate)", "Reach each", "What they want", "What we offer (no cash)"],
             ["Class reps", "About 160 (assumption)", "55 to 75 classmates", "Less admin, a smooth class",
              "A weekly class card (deadlines, polls) that we make for them; a Founding CR badge"],
             ["Society heads and core teams", "Dozens; 22 technical societies alone ran Invictus [35]", "50 to 2,000 members",
              "Attendance, registrations, sponsors", "Free RSVP page, QR check-in, attendee list, a 'who's going' count; we set it "
              "up on their laptop on the spot [44]; a slot in the Monday card"],
             ["Team captains and regulars", "20 to 40 (assumption)", "10 to 40 players", "Full games, practice partners",
              "'Need N more' links, a reliability score, first pick of courts at Game Night"],
             ["Hostel and wing reps, including girls' hostels", "10 to 20 (assumption)", "50 to 150 residents",
              "Something to do in the evening", "A weekly hostel tournament run on UniWize; Hostel Wars points (Task 5 [61])"],
             ["Meme and confession page admins", "A handful", "Thousands of followers", "Engagement",
              "Ready-made polls and brackets; collab credit"],
             ["Seniors running notes and placement groups", "A handful", "Hundreds of juniors", "Credit, reach",
              "We host their PYQ packs with credit (exam mode)"],
             ["E-Cell, student media, fest core teams", "A few", "The whole campus", "Stories, legitimacy, volunteers",
              "A student-startup story; a registration desk at February fests"]],
            [30, 30, 24, 30, 56]),
      Spacer(1, 3),
      P("Add it up and roughly 250 people sit between UniWize and every student at DTU. We do not need all of them: about 60 "
        "who act in month one is enough to reach most of the campus (assumption, tested in Section 8).", S),
      P("4.3 How many students actually play", H3),
      P("Most Indians stop playing sport after school. In the national Time Use Survey 2024, fewer than 1% of Indians played a "
        "sport on a given day, and more than 80% of those who did were under 20 [41]. Dalberg's 2024 survey found 66% of "
        "adolescents play sport regularly but only 10% of adults play at all [42]. That is Riyo's problem statement in data: "
        "students want to play, but their circle stops. It also means DTU's regular players are probably 1,000 to 3,000 "
        "students, not 12,500 (assumption). So Community Hub gives us frequency through a smaller core, and the Events feed "
        "gives us breadth across everyone."),
      P("4.4 The atomic network: one sport, one time, one place", H3),
      P("Andrew Chen calls the smallest group that can sustain itself an <i>atomic network</i>; for Uber it was riders at one "
        "train station at 5 pm, and Uber's target was a wait under three minutes [43]. Ours should be one sport, one time window "
        "and one place, for example badminton and football from 5 to 8 pm on weekdays at the DTU grounds. We pick the slot "
        "with a three-question poll in week 0 and market only that slot until 80% of posted games fill within two hours. Then "
        "we add the next slot. Half of DTU's students are from Delhi [31] and many head home by evening, so we test two Game "
        "Night times: about 4:30 pm for day scholars and 8 pm for hostel and PG residents (assumption)."),
      P("4.5 Women first", H3),
      P("Women are 20% of DTU and 14% of B.Tech [31]. Nationally, women get about 20% less physical activity than men, with "
        "safety and access among the barriers [42]. Women-only games with women hosts, run with the girls' hostel reps, are both "
        "a safety rule and a growth channel. Every game is in a public campus venue, and only verified DTU students can join.")]

# =====================================================================================================  5. engines
s += [CondPageBreak(70 * mm), P("5. The plan: five engines", H2),
      P("Version 1 had three engines (borrowed audiences, product loops, campus presence). The evidence adds two: a launch "
        "moment and a content engine that borrows other accounts' audiences. Every engine has one job: get a DTU student to "
        "do something real on UniWize this week."),
      P("Engine 1. The hard side: gatekeepers", H3)]
s += bullets([
    "<b>Build the list of 250 in week 0</b>: name, role, reach, which of us owns the relationship, and status (not contacted, "
    "pitched, acted). One Google Sheet.",
    "<b>Ask each person for one specific action</b>: post this card in your group; run your next event's RSVPs on UniWize; post "
    "Thursday's practice as an open game; forward the freshers' guide to your batch.",
    "<b>Do it for them on the spot.</b> Paul Graham's term is the 'Collison installation': when someone agrees to try it, set it "
    "up right there on their laptop [44]. We set up the society's RSVP page in the meeting, and sign players up at the court.",
    "<b>Founding Crew, chosen from gatekeepers who act</b> rather than from an application form: 10 to 12 people, each owning a "
    "hostel, a branch-year or a cluster of societies; 2 to 3 hours a week; a public leaderboard; a certificate only for "
    "documented work; a revenue share once Sponsors Hub earns. Internshala runs 1,000 partners this way with a team of three [25].",
])
s += [P("Pitch lines (drafts to test)", H3),
      table([["To", "Line"],
             ["Society head", "'Your next event: RSVPs, QR check-in and an attendee list, free. We'll set it up with you in 10 minutes "
              "and put it in Monday's What's on at DTU.'"],
             ["Class rep", "'We'll make your class a weekly card with deadlines and a poll. You just forward it. Free.'"],
             ["Captain", "'Post your practice as an open game. When someone drops out, the link finds you a replacement from DTU.'"],
             ["Hostel rep", "'Let's run a carrom or TT tournament for your wing this week. We handle the draw and the results.'"],
             ["Meme page admin", "'We'll send you a ready-made bracket: worst canteen dish at DTU. You post it, we both get the "
              "engagement.'"]],
            [26, 144]),
      P("Engine 2. Product loops: every use is an invite", H3),
      table([["Loop", "How it works", "Evidence"],
             ["Links that work without the app", "Every game and event has a public link; RSVP with phone number and DTU email; the "
              "app is optional", "Partiful guests respond without the app [13]"],
             ["Share card with our mark", "An auto-made image, 'Badminton, 6 pm, 2 spots left, DTU only', plus the join link, "
              "shaped for WhatsApp", "ShareChat's watermarked WhatsApp shares [17]"],
             ["Founding 500", "Numbered badges #001 to #500. 3 friends who join = Founding badge; 10 = priority at Game Night; "
              "25 = Captain status and first pick of sponsor perks later", "Harry's tiered referrals brought 77% of about "
              "100,000 sign-ups in a week [15]"],
             ["Two-sided perk", "Both the inviter and the friend get priority on the next full game",
              "Dropbox's two-sided reward permanently lifted sign-ups 60% [16]"],
             ["DTU-only", "A verified badge; DTU-only games and events", "Facebook and Fizz [1][6]"],
             ["Post-game card", "Score, an MVP vote and 'play again with this group', ready to share", "Assumption: test it"],
             ["Leaderboards", "Most active hostel, branch and year each week", "Task 5's Hostel Wars [61]; assumption"]],
            [32, 82, 56]),
      P("Engine 3. Rituals and campus presence", H3)]
s += bullets([
    "<b>Game Night:</b> same day, same place, every week, in the chosen slot. Sign people up at the court. Film it for content.",
    "<b>Monday 'What's on at DTU':</b> one card with this week's events and open games, posted to a UniWize WhatsApp Channel "
    "(followers' phone numbers stay hidden and forwarded posts link back to the channel [50]), forwarded by group admins "
    "(a WhatsApp group holds up to 1,024 members [51]), and posted as an Instagram carousel. LBB built a Delhi audience on curation alone [30].",
    "<b>Canteen table cards with a live count</b> ('3 DTU students want a badminton partner right now'), with the owner's "
    "permission. Vendor data suggests table cards get scanned far more than posters (25 to 60% against 1 to 4%) [46], and "
    "UPI has made scanning a daily habit: 24.07 billion UPI payments in September 2026 [47].",
    "<b>Posters only on approved noticeboards</b> (Section 10 explains why).",
    "<b>Help desk with a live demo</b> at crowd spots, but only on event and fest days; on ordinary days it costs more time "
    "than it returns (Section 6).",
    "<b>Exam mode (late November to December):</b> PYQ packs made with seniors and credited to them, plus 9 pm study-break "
    "games (Task 5's Midnight League [61]). Useful when everyone else goes quiet.",
])
s += [P("Engine 4. The launch moment", H3)]
s += bullets([
    "<b>The launch hour, Friday 23 October.</b> A private @uniwize.dtu account with the bio 'You're invited: UniWize opens for "
    "DTU on Friday at 5 pm. DTU only.' During the week we follow DTU students by hand (slowly: Instagram restricts accounts "
    "that follow too fast), and societies and captains share the teaser in their Stories. At 5 pm the account goes public "
    "with the link in its bio and a Story; Game Night starts at 6. tbh collected interest first and converted it in one hour "
    "so that the spike was concentrated [9]. This is a test: it has not been tried in an Indian college that we know of.",
    "<b>Fresher-first games</b> in the first two weeks, for the 2026 batch still forming its circles (assumption).",
    "<b>Staged unlocks for features, not access:</b> a hostel league unlocks when 30 players from that hostel join. tbh's "
    "one-state-at-a-time rollout built anticipation [9].",
    "<b>'Bring UniWize to your college'</b> list for NSUT, IIIT-Delhi and DU colleges. Facebook expanded where students asked [3].",
])
s += [P("Engine 5. Borrowed audiences and content", H3)]
s += bullets([
    "<b>Collab posts</b> with societies, creators and captains: up to five co-authors, and the post appears on every one of "
    "their profiles [53].",
    "<b>Trial reels</b> show a reel to non-followers first, so we can test hooks without tiring followers [54].",
    "<b>Design for sends.</b> Instagram's head says watch time, likes and sends are the top ranking signals, and sends matter "
    "slightly more for reaching non-followers [55]. Hook: 'Tag the friend who always bails on the game.'",
    "<b>Founding Creators</b> (Task 4 [61]) make UniWize content. Any perk they get counts as a 'material connection' under "
    "ASCI's influencer rules, so the post is labelled upfront [60].",
    "<b>Earned media:</b> the E-Cell newsletter, student media and LinkedIn build-in-public posts (Task 3 [61]).",
])
s += [P("Hooks to test (drafts)", H3)]
s += bullets([
    "'Need a 4th for badminton at 6? 3 DTU players are looking right now.'",
    "'Friends bailed? Play anyway. Only DTU students.'",
    "'Aaj DTU mein kya scene hai? Everything on this week, in one link.'",
    "'Beginner? Play beginners. Pro? Play pros.'",
    "'Founding 500: be one of the first 500 DTU players. #001 is taken.'",
])

# =====================================================================================================  6. numbers
chan_order = sorted(bc.items(), key=lambda kv: -(kv[1]["retained"] / kv[1]["hours"]))
NAMES = {c["key"]: c["name"] for c in o["chan"]}
NAMES.update({"guide": "Freshers' survival guide (full version needs sign-up)"})
MCR = {c["key"]: (c["signups_p10"], c["signups_p90"]) for c in o["chan"]}
BASIS = {  # model.py's basis notes, with source numbers added
    "captains": "Hard side first [43]; new players per captain assumed",
    "teaser": "tbh launch method [9]; follow-request numbers assumed",
    "hostel": "Group-by-group launches (Tinder, Snackpass) [4][12]; numbers assumed",
    "society": "Organiser loop (Unstop) [24]; Fizz posts took a formal from 50 to ~700 sign-ups [8]; numbers assumed",
    "cr": "~160 B.Tech sections if ~65 per section (assumption)",
    "guide": "A new batch arrives every year; numbers assumed",
    "gamenight": "Launch parties (Tinder) [4][5], in-person events (Fizz, Snackpass) [6][12]; numbers assumed",
    "posters": "Poster scan rate 1 to 4% (vendor benchmark) [46]; rest assumed",
    "tables": "Table cards scan far better than posters [46]; campus rates assumed lower",
    "whatsapp": "Curation-led growth (LBB) [30]; WhatsApp 500M+ users in India [49]; rates assumed",
    "desk": "Manual recruiting [44]; numbers assumed",
    "meme": "Fizz used campus meme pages [6]; numbers assumed",
    "reels": "Collabs, trial reels, sends [53][54][55]; 414M Instagram users in India [48]; reach of a new account assumed",
}
rows = [["Channel", "Sign-ups (planning case)", "Range (10th to 90th pct)", "Team hours", "Minutes per sign-up",
         "Active in week 4", "Basis"]]
for k, v in chan_order:
    rows.append([NAMES[k], n0(v["signups"]), f"{n0(MCR[k][0])} to {n0(MCR[k][1])}", n0(v["hours"]),
                 n0(v["hours"] * 60 / v["signups"]), n0(v["retained"]), BASIS[k]])
rows.append(["Share cards and invites (loop)", n0(base["loop"]), "", str(o["LOOP_HOURS"]), "", n0(base["retained"] - sum(v["retained"] for v in bc.values())),
             "Assumption: k = 0.2 per two-week cycle"])
rows.append(["<b>Total</b>", f"<b>{n0(base['signups'])}</b>", f"<b>{n0(mc['signups'][0])} to {n0(mc['signups'][2])}</b>",
             f"<b>{n0(base['hours'])}</b>", f"<b>{n0(base['hours'] * 60 / base['signups'])}</b>", f"<b>{n0(base['retained'])}</b>", ""])

s += [CondPageBreak(120 * mm), P("6. The numbers: what each channel buys", H2),
      P("To decide where the hours go, we built a planning model of the 30-day DTU sprint (model.py, next to this PDF). For "
        "each of 13 channels it takes a low, most likely and high value for how often we run it, how many students each run "
        "reaches, how many of them sign up, the team-hours it costs, and how many sign-ups are still active in week 4. It "
        "counts a student reached twice only once, adds two two-week cycles of share cards and invites, and links the channels "
        "through two shared unknowns: how much DTU students want UniWize, and how sticky it is. Because plans tend to "
        "overestimate results (the planning fallacy [62]), every channel's sign-ups are shaded down 15% and its week-4 activity "
        "10% before anything is measured. We ran "
        "50,000 simulated sprints."),
      callout("<b>Read this as a ranking and a range, not a forecast.</b> Almost every input is our assumption (Appendix A). Its "
              "value is in showing which channels deserve our scarce hours and which unknowns to measure first. After two "
              "weeks the tracking sheet replaces the inputs and we re-run it."),
      Spacer(1, 5),
      img("c_efficiency.png", 165),
      P("Students active in week 4 per 10 team-hours, planning case. Blue: core channels to run first. Orange: rituals that score "
        "low on acquisition but are the product's supply (Game Night) and retention (Monday card), so they run anyway.", S),
      table(rows, [44, 18, 22, 13, 15, 15, 43]),
      Spacer(1, 3),
      P("Planning case: every input at its most likely value. Minutes per sign-up is team-time divided by sign-ups. Week-4 "
        "activity means the student played, RSVPed or attended something in week 4.", S),
      CondPageBreak(90 * mm),
      P("How many sign-ups to expect", H3),
      img("c_signups.png", 165),
      P(f"Across 50,000 simulated sprints the median is about {r10(mc['signups'][1])} verified sign-ups and the middle 80% runs "
        f"from {r10(mc['signups'][0])} to {r10(mc['signups'][2])}. The range sits above the planning case "
        f"({r10(base['signups'])}) because several channels can overshoot a lot but none can fall below zero. Task 1's Gate 1 bar of 300 "
        f"verified sign-ups is cleared in practically every run if the team puts in the hours; the first version's 1,000 is cleared in about "
        f"{mc['p_ge_1000'] * 100:.0f}% of runs. About {mc['share_retained'] * 100:.0f}% of sign-ups are active in week 4 in the "
        f"median run, and 250 or more are active in {mc['p_ret_ge_250'] * 100:.0f}% of runs.", B),
      CondPageBreak(80 * mm),
      P("What each extra hour buys", H3),
      img("c_curve.png", 165),
      table([["Team-hours available", "Run these channels", "Sign-ups", "Active in week 4"],
             ["About 80", "Game Night and captains (the supply), then the launch-hour teaser and hostel reps",
              n0(greedy["80"]["signups"]), n0(greedy["80"]["retained"])],
             ["About 120", "Add society events and class reps", n0(greedy["120"]["signups"]), n0(greedy["120"]["retained"])],
             ["About 180", "Add the freshers' guide, posters, table cards, meme pages and the Monday card",
              n0(greedy["180"]["signups"]), n0(greedy["180"]["retained"])],
             [f"About {r10(base['hours'])} (full plan)", "Add the help desk and Instagram reels", n0(base["signups"]), n0(base["retained"])]],
            [32, 88, 22, 28]),
      Spacer(1, 3),
      P("Channels are added in priority order: supply first, then by students active per hour. Past about 180 hours, more hours "
        "buy little; that time is better spent fixing whatever makes people leave.", S),
      CondPageBreak(95 * mm),
      P("What moves the result most", H3),
      img("c_tornado.png", 165),
      P(f"Each bar moves one input from its low to its high value while the others stay at their most likely value. The two "
        f"biggest swings are not channels at all: how much students want UniWize ({r10(tor[0][1])} to {r10(tor[0][2])} active in "
        f"week 4) and whether they come back ({r10(tor[1][1])} to {r10(tor[1][2])}). Next come the share-card loop and society "
        f"events. So the first two weeks should measure appeal and stickiness before we scale anything, and the share card "
        f"should be built before a single poster is printed.", B),
      P("What this means", H3)]
s += bullets([
    "Gatekeeper channels win on time: 7 to 14 team-minutes per sign-up, against more than 2 hours for a reel from a new account.",
    "Game Night and the Monday card look weak on acquisition but are the product's heartbeat. They stay in every version of the plan.",
    "The first 120 hours buy about two-thirds of the result. If the team has less time, cut channels, not quality.",
    "Measure before scaling: if appeal or stickiness come in low (Section 8, tests 1 and 5), more marketing will not save the launch.",
])

# =====================================================================================================  7. dated plan
s += [CondPageBreak(100 * mm), P("7. The dated plan", H2),
      img("c_calendar.png", 165),
      P("DTU's end-term and mid-term windows are inferred from its 2025 to 2026 date sheets [37]; DU dates come from its "
        "2026 to 2027 calendar [38]; festivals from the 2026 holiday list [40]. Fest seasons are expected from past years "
        "[34][35][36]. Diwali falls on 8 November; many outstation students go home.", S),
      P("Sprint 1, week by week", H3),
      table([["When", "Do", "Numbers to hit"],
             ["Tue 13 to Wed 14 Oct (week 0)", "Agree the plan at the team discussion. Pick the atomic slot with a three-question poll "
              "(sport, time, place). Fix Game Night's day and two time slots. One Google Form with a pre-filled 'source' field "
              "per channel, and a QR code for each. The list of 250. Share-card template in Canva. Plain-language consent text "
              "(Section 10). Hours log: each person notes hours per channel weekly", "Tracking sheet live; 250 names listed"],
             ["Thu 15 to Mon 19 Oct (week 1)", "30 gatekeeper conversations, 5 per team member, each asking for one action. Recruit "
              "6 to 10 captains. Teaser account live (private). Draft the freshers' guide. A soft Game Night with the captains' "
              "teams, filmed", "10 of 30 gatekeepers act; 6 captains posting games"],
             ["Tue 20 Oct", "Dussehra: no push", ""],
             ["Wed 21 to Tue 27 Oct (week 2)", "<b>Fri 23 Oct, 5 pm: launch hour; 6 pm Game Night.</b> First Monday card on 26 Oct. "
              "First society event run on UniWize. Class cards in 10 sections. Table cards in 2 canteens, with permission",
              "150 sign-ups in launch week; 60% of Game Night spots taken by students outside the team"],
             ["Wed 28 Oct to Wed 4 Nov (week 3)", "Hostel tournaments in 3 to 6 wings, including a girls' hostel. Second society "
              "event. Freshers' guide out. Founding 500 leaderboard. First collab posts", "80% of posted games fill within 2 hours"],
             ["Thu 5 to Fri 6 Nov", "Review: rank channels by week-2 cohort activity per team-hour. Double the top two; drop the "
              "bottom two", "Decision written down"],
             ["Sat 7 to Wed 11 Nov", "Diwali: an online chess or BGMI cup for students at home (Task 5); no campus push", "32 players"],
             ["Thu 12 to Fri 20 Nov", "Final push before end-terms: hostel finals, PYQ pack with seniors' credit; numbers ready for Task 1's "
              "Gate 1 on 27 November", "300+ verified sign-ups; 25% of week-1 sign-ups active in week 4"],
             ["Late Nov to Dec", "Exam mode: study-break games, PYQ packs, banked content (Task 3)", "Keep weekly actives above 100"],
             ["January", "'New sem, new squad' relaunch. DU: first 2 to 3 colleges. Pitch February fest teams on registration desks and a "
              "fest companion", "3 DU champions; 2 fest teams agreed"],
             ["February", "Fest season: a fest companion (schedule, who's going, find teammates, lost and found), registration desks, "
              "a photo booth by Founding Creators", "Fest sign-ups tracked by source"]],
            [30, 104, 36]),
      Spacer(1, 4), KeepTogether([P("Who does what", H3),
      table([["Role", "Owns", "Hours a week"],
             ["Gatekeeper lead", "The list of 250, societies, class reps", "10"],
             ["Community lead", "Captains, Game Night, hostel tournaments, women's games (with a woman co-lead)", "10"],
             ["Launch and loops", "Teaser account, share cards, Founding 500, invite tracking", "8"],
             ["Content", "Monday card, collab posts, trial reels", "8"],
             ["Data", "Tracking sheet, hours log, weekly 20-minute review", "4"],
             ["Founding Crew (10 to 12)", "One hostel, branch-year or society cluster each", "2 to 3 each"]],
            [36, 104, 30]),
      Spacer(1, 3),
      P("About 40 core hours plus about 25 crew hours a week, roughly 260 hours over four campaign weeks: close to the plan's "
        "230, with a little slack for exams.", S)]),
      P("Decisions for this week's team discussion", H3)]
s += bullets([
    "Lead with Community Hub and the Events feed for students; keep Creators Hub and Sponsors Hub for direct outreach only?",
    "The first atomic slot (sport, time, place) and Game Night's day and times.",
    "Launch hour on Friday 23 October, or a later Friday if the sign-up flow is not ready.",
    "Sign-up open to 18+ only for now, or a parental-consent step for under-18 freshers (Section 10).",
    "Who owns each role above, and how many hours each person can honestly give before end-terms.",
])

# =====================================================================================================  8. tests
s += [CondPageBreak(90 * mm), P("8. Tests for the first 30 days", H2),
      P("Each test can fail. If it does, we change the plan rather than push harder. All of them come from the tracking sheet."),
      table([["#", "Hypothesis", "Test", "Pass", "If it fails"],
             ["1", "DTU students want same-campus games and events (appeal)", "Launch hour plus the first two Game Nights",
              "150+ verified sign-ups in launch week; 60%+ of Game Night spots taken by people outside the team",
              "Under 60 sign-ups: stop adding channels; re-test the pitch and the hub with 20 interviews"],
             ["2", "A posted game fills fast in the chosen slot (liquidity)", "Every game in the atomic slot for 3 weeks",
              "80%+ fill within 2 hours", "Under 50%: narrow to one sport and fewer slots; recruit captains before players"],
             ["3", "Gatekeepers act when asked for one thing", "First 30 gatekeepers pitched", "10+ act within 7 days",
              "Under 5: the offer is wrong; ask 5 of them what would make it worth their time"],
             ["4", "Share cards and invites bring friends (k)", "Count sign-ups that arrive through share and invite links",
              "2 new sign-ups per 10 existing ones every two weeks (k of 0.2)", "Under 0.1: redesign the card and perks before "
              "spending more hours on channels"],
             ["5", "People come back (stickiness)", "Week-1 sign-up cohort", "25%+ do something real in week 4",
              "Under 15%: pause acquisition and fix the product and rituals; this is the tbh and Gas failure"],
             ["6", "Societies convert registrants", "First 3 society events on UniWize", "40%+ of registrants become verified users",
              "Under 20%: offer more organiser value (check-in, attendee export) or drop the channel"],
             ["7", "Gatekeeper channels beat content channels on time", "Hours log against week-4 activity by source",
              "3x more week-4 actives per hour", "If not, rebalance hours toward whatever wins"]],
            [6, 34, 36, 46, 48]),
      Spacer(1, 4),
      P("How we count, at zero cost", H3)]
s += bullets([
    "<b>One sign-up form, many doors:</b> each channel gets its own pre-filled link and QR code, so the 'source' column fills "
    "itself. No paid link tools needed.",
    "<b>Verified sign-up:</b> a DTU student who signed up with a DTU email or passed an ID-card check.",
    "<b>Weekly cohorts:</b> for each week's sign-ups, did they play, RSVP or attend in week 2, 3 and 4?",
    "<b>Hours log:</b> two minutes every Sunday, hours per channel per person, or we cannot rank channels by time.",
    "<b>Honest public counters:</b> 'games played this week: 37' only if it is 37. IRL's 95% fake users ended it [23].",
])

# =====================================================================================================  9. pre-mortem
s += [P("9. Pre-mortem: how this fails", H2),
      P("Imagine it is March 2027 and the DTU launch has failed. The three most likely reasons, most likely first, and what "
        "we do now to prevent each one:"),
      table([["Rank", "How it happens", "Prevention, starting now"],
             ["1. Spike, then silence", "The launch hour works and 400 students sign up. Games don't fill because they are spread "
              "across six sports and three times; the first visit finds nothing happening; by week 3 the feed is stale. tbh, Gas "
              "and Clubhouse went this way [10][11][21], and Plancast showed events alone are too infrequent [22]",
              "One atomic slot until 80% of games fill; Game Night every week; the Monday card; test 5 as a hard gate before more "
              "marketing"],
             ["2. The team runs out of hours", "Mid-semester pressure, Diwali and then end-terms. Gatekeeper follow-ups stop, the "
              "Monday card skips a week, Game Night is cancelled twice, and trust drains", "The 120-hour core plan; rituals with "
              "named owners and stand-ins; content banked ahead (Task 3); a crew built on 2 to 3 hours a week [25]"],
             ["3. Spam backlash or a trust incident", "Cards get forwarded into groups without permission; admins remove us; a "
              "society head complains publicly. Or someone has a bad experience at a game, especially a woman, and the story "
              "spreads faster than any reel", "Post only through admins; never add people to groups; verified DTU students only; "
              "public venues; women-only games with women hosts; report and block with a same-day response; no anonymous posting "
              "(Yik Yak [19], Fizz [6])"]],
            [26, 86, 58]),
      Spacer(1, 3), P("Also watch", H3)]
s += bullets([
    "<b>Fighting incumbents on their ground:</b> 'find players' against Playo and Hudle, or competitions against Unstop "
    "[24][26][28]. Our line is what they cannot say: only DTU students, on our campus, this week.",
    "<b>Ambassador decay:</b> BeReal's paid ambassadors started growth that did not last [20]; Internshala sees partners inactive "
    "from day one [25]. Choose people who already acted, give one job each, and drop inactive members after three weeks.",
    "<b>Chasing growth with anonymity or giveaways:</b> both inflate numbers and invite trouble [6][7][19].",
])

# =====================================================================================================  10. rules
s += [CondPageBreak(90 * mm), P("10. Rules we must follow", H2),
      table([["Rule", "What it says", "What we do"],
             ["Delhi Prevention of Defacement of Property Act, 2007", "Defacing property in public view by writing or marking can "
              "mean up to one year in prison, a fine of up to Rs 50,000, or both [56]. DU's guidelines, approved by the Delhi High "
              "Court in 2018, treat pasting pamphlets or banners as defacement and require the penalties to be displayed on "
              "campuses [57]", "Posters only on approved noticeboards, with written permission. Table cards only with the "
              "owner's OK. Nothing on walls, poles or metro property"],
             ["DPDP Act 2023 and DPDP Rules 2025", "Rules notified on 13 November 2025; most duties apply from 13 May 2027. "
              "Consent notices must be standalone, plain and itemised, and withdrawing consent must be as easy as giving it [58]. "
              "A child is anyone under 18: their data needs verifiable parental consent, and tracking or targeted ads aimed at "
              "them are banned, with penalties up to Rs 200 crore [59]", "A plain consent screen from day one, listing exactly "
              "what we collect and why. Ask date of birth. Many first-years are 17, so either open sign-up to 18+ only for now "
              "or design a parental-consent step, and take legal advice before scaling. Never sell or share individual data "
              "(Task 1, gap G16 [61])"],
             ["ASCI influencer guidelines (2021)", "Any 'material connection' (money, free products, discounts, gifts) must be "
              "disclosed upfront with a label such as 'Ad', 'Collaboration' or 'Free gift' [60]", "Every creator or student "
              "post made in exchange for a perk is labelled at the start"],
             ["WhatsApp rules", "Businesses must get opt-in before messaging people; accounts with low quality for a sustained "
              "period get rate-limited [52]", "Our own channel for broadcasts; groups only through their admins; never add "
              "people to groups without asking"],
             ["Instagram", "Platforms restrict accounts that follow or message too fast (practical caution, no published "
              "limit)", "Follow by hand over days, not hours; no mass DMs"]],
            [34, 76, 60])]

# =====================================================================================================  11. DU
s += [Spacer(1, 6), P("11. Taking it to DU and beyond", H2),
      P("DU is a federation of 91 colleges with about 1.32 lakh regular students [39], so it is many small campuses, each with "
        "its own atomic network. Its 2026 to 2027 calendar sets the timing: autumn vacation 18 to 25 October, preparation leave "
        "from 20 November, theory exams from 4 December, and even-semester classes from 1 January 2027 [38]."),
      table([["Step", "What"],
             ["Now to 19 Nov", "Find one champion per target college through the 'Bring UniWize to your college' list and DTU "
              "students' school friends. Facebook opened where students asked for it [3]"],
             ["January", "Launch 2 to 3 colleges that sit close together, so they can share games and events (assumption: a "
              "North Campus cluster). Each gets a 3-person founding team with a revenue share once deals close in that college "
              "(Task 5's franchise idea [61])"],
             ["Verification", "Where colleges have no student email, an ID-card check by a moderator or vouching by a verified "
              "society head (Task 1, gap G14 [61])"],
             ["The bridge", "Inter-college fixtures: DTU against NSUT and IIIT-Delhi first, plus an online chess or BGMI cup "
              "that needs no venue (Task 5 [61])"],
             ["Rule", "Each new college must reach DTU's own week-4 numbers before we open the next one"]],
            [28, 142])]

# =====================================================================================================  12. idea bank
ideas = [
    # (idea, from, verdict / when)
    ("Free society toolkit: RSVP page, QR check-in, attendee list", "v1, Task 5", "Run now (core)"),
    ("Class reps' weekly class card, made by us", "v1, Aditya", "Run now (core)"),
    ("Hostel wing reps and weekly hostel tournaments", "v1", "Run now (core)"),
    ("Captains post practice and 'need N more' games", "v1", "Run now (core)"),
    ("Launch-hour Instagram teaser", "New", "Run on 23 Oct (test)"),
    ("Weekly Game Night, two time slots", "v1", "Run now (ritual)"),
    ("Monday 'What's on at DTU' card and WhatsApp Channel", "v1", "Run now (ritual)"),
    ("Links that work without the app", "New", "Build first"),
    ("Share card with our mark for WhatsApp", "v1, new", "Build first"),
    ("Founding 500 numbered badges and invite tiers", "New (replaces waitlist)", "Run from launch"),
    ("Two-sided invite perk", "New", "Run from launch"),
    ("DTU-only verified badge", "v1", "Run from launch"),
    ("Women-only games with women hosts", "New", "Run from week 2"),
    ("Fresher-first games", "New", "Run in weeks 1 to 3"),
    ("Freshers' survival guide", "v1, Task 5", "Run in October"),
    ("Hostel and branch leaderboards (Hostel Wars)", "v1, Task 5", "From week 3"),
    ("Post-game card with MVP vote", "New", "Test"),
    ("Canteen table cards with a live count", "v1", "Test, with permission"),
    ("Posters on approved boards, specific hooks", "v1, Aditya, team", "Small test only"),
    ("Meme and confession page collabs", "v1", "Test"),
    ("Collab posts with societies and creators", "Task 3, new", "Run"),
    ("Trial reels to test hooks", "New", "Run"),
    ("Help desk with a live demo", "v1", "Event and fest days only"),
    ("Classroom board line, with the CR's OK", "v1", "Test"),
    ("E-Cell and incubation cell listing", "v1", "Run (low hours)"),
    ("Earned media: student media, E-Cell newsletter", "New", "Run once"),
    ("'Bring UniWize to your college' list", "New", "Run now (for DU)"),
    ("Staged feature unlocks per hostel", "New", "Test"),
    ("Vendor-bartered freebie for joining a game", "Aditya (reworked)", "Test"),
    ("Need Hunters: 5 student conversations a day each", "Team proposal", "Week 1"),
    ("100 Needs Challenge as an honest public counter", "Team proposal", "Run"),
    ("UniWize Solved It stories, with consent", "Team proposal", "Run (content)"),
    ("Need Wall / Need vs Skill Wall", "Team proposal", "Digital version first"),
    ("Referral Chain: recognition, not costly rewards", "Team proposal", "Merged into Founding 500"),
    ("Hotspot named 'Try UniWize'", "Aditya", "Fun extra on fest days"),
    ("Memes spread by our team in groups", "Aditya", "Drop: through admins only"),
    ("Discounts for society heads", "Aditya", "Reworked: free tools instead"),
    ("Free membership for class reps", "Aditya", "Reworked: Founding CR status"),
    ("Exam-season PYQ pack with seniors' credit", "v1", "Late Nov to Dec"),
    ("9 pm study-break games (Midnight League)", "Task 5", "Exam weeks"),
    ("Online chess or BGMI cup", "Task 5", "Diwali week"),
    ("Fest registration desk", "v1", "February fests"),
    ("Fest companion: schedule, who's going, teammates, lost and found", "New", "February fests"),
    ("Photo booth by a Founding Creator", "v1", "February fests"),
    ("DTU lost-and-found board", "New", "Test (needs moderation)"),
    ("Seniors' notes and placement groups", "v1", "Exam mode"),
    ("College franchise teams with revenue share", "Task 5", "January (DU)"),
    ("WhatsApp as the notification layer", "Task 5", "Run (Community Hub)"),
    ("Campus ranked ladder", "Task 5", "After liquidity is proven"),
    ("Student Pass with local discounts", "Task 5", "Later (Sponsors Hub)"),
]
rows = [["#", "Idea", "From", "Verdict and timing"]] + [[str(i), a, b, c] for i, (a, b, c) in enumerate(ideas, 1)]
s += [CondPageBreak(80 * mm), P("12. Idea bank: 50 ideas, scored", H2),
      P("Every zero-budget idea from version 1, the team proposal, Aditya's notes, Task 5 and this round, in one place with a "
        "verdict. 'Run now' items are in the dated plan; 'test' items get one small trial and stay only if they beat the "
        "channels already running on students active per hour."),
      table(rows, [8, 92, 32, 38])]

# =====================================================================================================  appendix A
inp = o["inputs"]
def rng(t, pct=False):
    f = (lambda x: f"{x * 100:g}%") if pct else (lambda x: f"{x:g}")
    return f"{f(t[0])} / {f(t[1])} / {f(t[2])}"
rows = [["Channel", "Times run", "Reach per run", "Conversion steps", "Hours per run", "Week-4 activity"]]
for c in inp:
    steps = "; ".join(rng(st, True) for st in c["steps"]) or "reach = sign-ups"
    hrs = rng(c["hours"]) + (f" + {c['fixed']} fixed" if c["fixed"] else "")
    rows.append([c["name"], rng(c["units"]), rng(c["reach"]), steps, hrs, rng(c["w4"], True)])
s += [PageBreak(), P("Appendix A. Model inputs", H2),
      P("Low / most likely / high for each input. All are assumptions except where the 'basis' column of Section 6 names a "
        "source. Pool: 12,500 students on the main campus (built on NIRF 2025 [31]). Invite loop k: "
        f"{rng(o['K'])} new sign-ups per sign-up per two-week cycle; week-4 activity of invited friends {rng(o['W4_LOOP'], True)}; "
        f"{o['LOOP_HOURS']} hours to set up. Shared factors: student appeal {rng(o['APPEAL'])} (multiplies every conversion) "
        f"and stickiness {rng(o['STICKY'])} (multiplies week-4 activity and the loop); both have most likely values below 1 "
        "to correct for the planning fallacy [62]. Draws use a beta-PERT distribution; 50,000 runs; seed 2026."),
      table(rows, [44, 18, 26, 36, 24, 22]),
      Spacer(1, 4),
      P("To update: edit the tuples in model.py, run model.py, charts.py and build_pdf.py with UW_BUILD set to any folder.", S)]

# =====================================================================================================  appendix B
SOURCES = [
    ("Harvard Magazine, 'How Facebook Escaped Harvard'", "https://www.harvardmagazine.com/technology/harvard-facebook-history-mark-zuckerberg-winklevoss"),
    ("The Harvard Crimson, 'Facebook Expands Beyond Harvard', 1 Mar 2004", "https://www.thecrimson.com/article/2004/3/1/facebook-expands-beyond-harvard-harvard-students/"),
    ("Xconomy, Paul Graham interviews Mark Zuckerberg on Facebook's early history, 22 Oct 2012", "https://legacy.xconomy.com/2012/10/22/the-flexibility-to-explore-zuckerberg-on-facebooks-early-history/3"),
    ("Entrepreneur, 'Tinder can trace its growth to signing up sorority girls'", "https://www.entrepreneur.com/article/253165"),
    ("Alexander Jarvis, 'Tinder: doing things that don't scale'", "https://www.alexanderjarvis.com/tinder-doing-things-that-dont-scale/"),
    ("Stanford Center for Ethics in Society, 'Fizz: A Case Study in Social Media Growth'", "https://ethicsinsociety.stanford.edu/sites/ethicsinsociety/files/media/file/case_study_fizz1.pdf"),
    ("TechCrunch, 'College social app Fizz is growing fast, maybe too fast', 23 Nov 2022", "https://techcrunch.com/2022/11/23/fizz-college-social-app-series-a/"),
    ("The Stanford Daily, 'The Fizz phenomenon', 24 Jan 2024", "https://stanforddaily.com/2024/01/24/the-fizz-phenomenon-stanfords-social-startup-that-stuck/"),
    ("Indie Hackers, 'Nikita Bier got 5M users in 2 months with a $0 marketing budget'", "https://www.indiehackers.com/post/nikita-bier-got-5m-users-in-2-months-with-a-0-marketing-budget-and-then-sold-his-business-to-facebook-for-30m-he-did-it-twice-b3e0cc1c68"),
    ("Wikipedia, 'Tbh (app)'", "https://en.wikipedia.org/wiki/Tbh"),
    ("Wikipedia, 'Gas (app)'", "https://en.wikipedia.org/wiki/Gas_(app)"),
    ("TechCrunch, Snackpass profile, 19 Dec 2019", "https://techcrunch.com/2019/12/19/snackpass/"),
    ("TechCrunch, 'Partiful is Google's best app of 2024', 18 Nov 2024", "https://techcrunch.com/2024/11/18/partiful-is-googles-best-app-of-2024"),
    ("CNBC via NBC New York, 'Meet Partiful, the Gen Z party-planning staple', 2025", "https://www.nbcnewyork.com/news/business/money-report/meet-partiful-the-gen-z-party-planning-staple-thats-taking-on-apple/6231135/"),
    ("Tim Ferriss blog, Jeff Raider on Harry's prelaunch referral campaign, 21 Jul 2014", "https://tim.blog/2014/07/21/harrys-prelaunchr-email/"),
    ("Drew Houston, 'Dropbox: Startup Lessons Learned', 2010", "https://www.slideshare.net/slideshow/dropbox-startup-lessons-learned-3836587/3836587"),
    ("YourStory, 'The role tech played in the journey of ShareChat', Apr 2021", "https://yourstory.com/2021/04/product-roadmap-social-media-startup-sharechat-unicorn"),
    ("Storyboard18, 'Kavin Bharti Mittal reflects on Hike's shutdown'", "https://www.storyboard18.com/brand-makers/kavin-bharti-mittal-reflects-on-hikes-shutdown-network-effect-too-strong-india-tough-market-for-messaging-apps-79227.htm"),
    ("Wikipedia, 'Yik Yak'", "https://en.wikipedia.org/wiki/Yik_Yak"),
    ("Wikipedia, 'BeReal'", "https://en.wikipedia.org/wiki/BeReal"),
    ("Appfigures, 'Downloads are down 99.8% since peak' (Clubhouse), 15 Sep 2023", "https://appfigures.com/resources/insights/20230915/2-downloads-are-down-99-8-percent-since-peak-for-this-app-and-its-not-threads"),
    ("TechCrunch, 'The uphill battle of social event sharing: a post-mortem for Plancast', 2012", "https://techcrunch.com/?p=483633"),
    ("TechCrunch, 'IRL shuts down after finding 95% of its users were fake', 26 Jun 2023", "https://techcrunch.com/2023/06/26/irl-shut-down-fake-users/"),
    ("Inc42, 'Unstop raises $5 Mn from Japan's Mynavi'", "https://inc42.com/buzz/unstop-raises-5-mn-japans-mynavi-students-freshers-jobs"),
    ("Internshala, 'Our thought process on campus ambassador programs'", "https://internshala.com/blog/our-thought-process-on-campus-ambassador-programs-and-how-we-run-our-own-internshala-student-partner-program/"),
    ("YourStory, 'Meet Playo', Jan 2019", "https://yourstory.com/2019/01/meet-playo-new-player-going-global"),
    ("Apple App Store, Playo listing (India)", "https://apps.apple.com/in/app/playo-sports-community-app/id1018786950"),
    ("Entrackr, 'Hudle raises Rs 7 Cr in pre-Series A round', Apr 2024", "https://entrackr.com/2024/04/hudle-raises-rs-7-cr-in-pre-series-a-round/"),
    ("Inc42, 'IPV-backed Hudle acquires sportstech startup Sportido', 2 Mar 2023", "https://inc42.com/buzz/ipv-backed-hudle-acquires-sportstech-startup-sportido/"),
    ("Inc42, 'How LBB grew from 10K users a month to 100K users a day', Nov 2016", "https://inc42.com/startups/little-black-book-growth-story/"),
    ("NIRF 2025, Delhi Technological University data (University category)", "https://www.nirfindia.org/nirfpdfcdn/2025/pdf/University/IR-O-U-0098.pdf"),
    ("Careers360, 'DTU gets 2 new hostels, to accommodate 1,000 more students', 20 Jul 2022", "https://news.careers360.com/dtu-gets-2-new-hostels-accommodate-1000-more-students"),
    ("PagalGuy, USME DTU (East Delhi campus, Vivek Vihar)", "https://www.pagalguy.com/colleges/delhi-technological-university-usme-dtu"),
    ("Wikipedia, 'Engifest'", "https://en.wikipedia.org/wiki/Engifest"),
    ("Education Post, 'Invictus 2025, DTU's annual tech fest', Feb 2025", "https://educationpost.in/news/technology/invictus-2025-dtus-annual-tech-fest-fuses-samurai-tradition-with-cutting-edge-innovation"),
    ("The Bridge, 'DTU to host Aahvaan 2020'", "https://thebridge.in/news/dtu-to-host-north-indias-largest-inter-college-sports-fest-aahvaan-2020/"),
    ("DTU Examination, date sheets", "https://exam.dtu.ac.in/DateSheet.htm"),
    ("Business Standard, 'DU releases academic calendar for 2026-27', Jul 2026", "https://www.business-standard.com/india-news/du-releases-academic-calendar-for-2026-27-session-classes-from-july-28-126070200587_1.html"),
    ("Wikipedia, 'Delhi University'", "https://en.wikipedia.org/wiki/Delhi_University"),
    ("CDSL, holiday list 2026", "https://www.cdslindia.com/Publications/Holidays.html"),
    ("IndiaSpend via Newslaundry, '9 in 10 Indians do not exercise' (NSO Time Use Survey 2024), 27 Jan 2026", "https://www.newslaundry.com/2026/01/27/9-in-10-indians-do-not-exercise"),
    ("Dalberg, 'State of Sports and Physical Activity' report, Sep 2024", "https://dalberg.com/announcements/state-of-sports-and-physical-activity-report/"),
    ("Charter, summary of Andrew Chen's 'The Cold Start Problem' (2021)", "https://www.charterworks.com/the-cold-start-problem-andrew-chen/"),
    ("Paul Graham, 'Do Things that Don't Scale', Jul 2013", "https://paulgraham.com/ds.html"),
    ("Adjust, 'What makes a good retention rate?', 2024", "https://www.adjust.com/blog/what-makes-a-good-retention-rate/"),
    ("Linkbreakers, 'QR code physical placement benchmarks' (vendor estimates)", "https://linkbreakers.com/help/article/qr-code-physical-placement-benchmarks"),
    ("StartupTalky, UPI volume in September 2026 (NPCI data)", "https://startuptalky.com/upi-transactions-september-2026/"),
    ("DataReportal, Instagram statistics (Jan 2025: 414M users in India)", "https://datareportal.com/essential-instagram-stats"),
    ("Asia Financial, 'WhatsApp gets India nod to expand payments service' (500M+ users in India), Apr 2022", "https://www.asiafinancial.com/whatsapp-gets-india-nod-to-expand-payments-service"),
    ("Meta, 'WhatsApp Channels: here's everything you need to know', Sep 2023", "https://about.fb.com/news/2023/09/whatsapp-channels-heres-everything-you-need-to-know/"),
    ("TechRadar, WhatsApp Communities and 1,024-member groups, Nov 2022", "https://www.techradar.com/news/whatsapp-launches-communities-alongside-polls-bigger-groups-and-more"),
    ("Meta for Developers, 'Get opt-in for WhatsApp'", "https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in"),
    ("Buffer, 'How to use Instagram collab posts'", "https://buffer.com/resources/instagram-collab-post/"),
    ("Business Today, 'Instagram launches trial reels', 12 Dec 2024", "https://www.businesstoday.in/technology/news/story/instagram-launches-trial-reels-letting-creators-test-content-before-reaching-followers-457022-2024-12-12"),
    ("Social Media Today, 'Instagram shares algorithm insights for 2025'", "https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/"),
    ("Delhi Prevention of Defacement of Property Act, 2007 (text)", "https://www.indianemployees.com/acts-rules/details/delhi-prevention-of-defacement-of-property-act-2007"),
    ("University of Delhi guidelines on defacement under the Delhi High Court order of 29 May 2018 (circular hosted by SRCC)", "https://www.srcc.edu/sites/default/files/circular30818.pdf"),
    ("TaxGuru, 'India's Digital Personal Data Protection Rules 2025: detailed breakdown'", "https://taxguru.in/corporate-law/indias-digital-personal-data-protection-rules-2025-detailed-breakdown.html"),
    ("King Stubb and Kasiva, 'Children's data protection under India's DPDP Rules'", "https://ksandk.com/data-protection-and-data-privacy/childrens-data-protection-under-indias-dpdp-rules/"),
    ("Mondaq, 'ASCI releases final guidelines for influencer advertising on digital media', 2021", "https://www.mondaq.com/india/social-media/1076110/advertising-standards-council-of-india-asci-releases-final-guidelines-for-influencer-advertising-on-digital-media"),
    ("UniWize team documents: version 1 of this task; Task 1 workflow and gaps; Task 3 content workflow; Task 4 Creator Hub plan; "
     "Task 5 new ideas; Creators Hub quantitative study (all in uniwise/ in the project folder)", ""),
    ("SPSP, Buehler on the planning fallacy (Buehler, Griffin and Ross, 1994, Journal of Personality and Social Psychology 67, 366-381)", "https://spsp.org/news-center/blog/buehler-planning-fallacy"),
]
s += [CondPageBreak(60 * mm), P("Appendix B. Sources", H2),
      P("All web sources were read on 12 October 2026. Company figures are the companies' own claims unless an outside "
        "measurement is named.", S)]
for i, (t, u) in enumerate(SOURCES, 1):
    link = f' <a href="{u}" color="#2a78d6">{u}</a>' if u else ""
    s.append(Paragraph(f"[{i}] {t}.{link}", SRC))

# No heading at the foot of a page: each heading needs room below it (tables still split across pages)
flow = []
for f in s:
    if isinstance(f, Paragraph) and f.style.name in ("h2", "h3") and not (flow and isinstance(flow[-1], CondPageBreak)):
        flow.append(CondPageBreak((45 if f.style.name == "h2" else 35) * mm))
    flow.append(f)
s = flow

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                        title="UniWize: Zero-Budget Marketing, Version 2", author="UniWize core team")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT)
