from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

OUT = "/mnt/project-files/uniwise/brainstorm/Creator_Hub_Launch_Plan.pdf"

INK, INK2, ACC, RULE = colors.HexColor("#0b0b0b"), colors.HexColor("#52514e"), colors.HexColor("#2a78d6"), colors.HexColor("#d9d8d3")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=INK, spaceAfter=4)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=10, leading=13.5, textColor=INK2, spaceAfter=10)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=8, spaceAfter=5)
H3 = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, leading=13.2, textColor=INK, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8, leading=10.5, textColor=INK2)
BUL = ParagraphStyle("bul", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2.5)
BOX = ParagraphStyle("box", parent=B, fontSize=9.5, leading=13.5, spaceAfter=0)
TC = ParagraphStyle("tc", parent=B, fontSize=8.3, leading=10.6, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold")


def P(t, st=B): return Paragraph(t, st)
def bullets(items): return [Paragraph(i, BUL, bulletText="•") for i in items]
def numbered(items): return [Paragraph(i, BUL, bulletText=f"{n}.") for n, i in enumerate(items, 1)]


def table(rows, widths, head=True):
    data = [[Paragraph(str(c), TH if (head and i == 0) else TC) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w*mm for w in widths], repeatRows=1 if head else 0)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK),
                           ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("TOPPADDING", (0, 0), (-1, -1), 3),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 3)]))
    return t


def callout(text):
    t = Table([[Paragraph(text, BOX)]], colWidths=[170*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef4fc")), ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(INK2)
    c.drawString(20*mm, 10*mm, "UniWize | Creator Hub launch plan (Task 4) | October 2026")
    c.drawRightString(190*mm, 10*mm, f"Page {d.page}"); c.restoreState()


s = []

# ---------- 1. Summary
s += [P("Creator Hub: How We Start It", H1),
      P("Task 4 brainstorm: pillars, workflow, creator onboarding, approach and execution. Built on the Creators Hub "
        "quantitative study (uniwise/creators-hub/) and the team's earlier notes. Prepared for the core team, 12 October 2026.", SUB),
      P("1. The plan on one page", H2),
      P("Creator Hub connects student creators (reel makers, photographers, editors, designers) with people who want to reach "
        "students or need creative work done. Our own numbers say the obvious version, Rs 1,500 campus reels for cafes, mostly "
        "loses money for the cafe (it breaks even only about 29% of the time) and leaves Uniwise Rs 270 per campaign. "
        "So we start differently:"),
      ]
s += numbered([
    "<b>Sell outcomes to businesses where one customer is worth a lot</b>: PGs and flats, gyms, coaching institutes, "
    "driving schools, event organisers. A PG owner who fills one bed has paid for the campaign.",
    "<b>Add a creative-services side from day one</b>: societies and fest teams hiring editors, photographers and designers. "
    "This is demand that already exists every semester and needs no proof of ROI.",
    "<b>Track every campaign</b> with a unique code or link per creator, so we can show clients real results and learn the "
    "one number that decides everything: what share of local viewers actually act.",
    "<b>Build toward multi-college brand packages</b> (Rs 10,000+ for 5 creators across colleges). One package is worth about "
    "seven local reels to Uniwise. This is where the money is, but we need DTU proof and a DU creator pool first.",
    "<b>Make Uniwise the easiest way to book, so clients don't bypass us</b>: protected payments, a replacement guarantee, "
    "bundles, and a results report only we can produce.",
])
s += [Spacer(1, 4),
      callout("<b>Execution in one line:</b> recruit 20 Founding Creators by 31 October, run 15 to 20 tracked pilot campaigns in "
              "November, then decide at a go/no-go review in the first week of December using the metrics in Section 8."),
      Spacer(1, 6),
      P("Key numbers we are building on (from the quant study)", H3),
      table([["Number", "Value", "What it means for the launch"],
             ["Cafe reel breaks even for the client", "29% of the time", "Don't lead with cafes at Rs 1,500"],
             ["Local viewers who must act to break even", "about 2.6%", "The pilot's main metric"],
             ["Uniwise net per Rs 1,500 campaign", "Rs 270", "Local reels alone can't pay a salary"],
             ["Uniwise net per brand package", "about Rs 1,800", "Brands pay the bills; locals build proof"],
             ["Campus reel cost vs Meta ads", "16x dearer per view", "Sell trust and conversion, never reach"],
             ["Chance a campus reel passes 10K views", "about 1 in 290", "Never promise virality"],
             ["Max sponsored reels per creator", "3 a month", "Protects the creator's audience trust"]],
            [62, 38, 70])]
s.append(PageBreak())

# ---------- 2. Pillars
s += [P("2. The pillars", H2),
      P("Four pillars face customers; one foundation sits underneath all of them. We launch pillars A and B in the pilot, "
        "use C internally from day one, and open D once DTU proof and a DU creator pool exist."),
      table([["Pillar", "Who pays", "What they get", "When"],
             ["<b>A. Local Campaigns</b>", "PGs, gyms, coaching, driving schools, event organisers; food only at a lower price or pay-per-result",
              "1 to 3 creator reels or stories with a tracked code, briefed and checked by us", "Pilot (Nov)"],
             ["<b>B. Campus Creative Services</b>", "Societies, fest teams, clubs, student startups",
              "Editors, photographers, designers, anchors for fests and events; \"all in one in a single deal\" packages", "Pilot (Nov)"],
             ["<b>C. Uniwise Content Engine</b>", "Uniwise itself (paid in exposure, credits, featuring)",
              "Creators make Uniwise's reels and the build-in-public series; it also trains and tests new creators", "Day one"],
             ["<b>D. Brand Packages</b>", "Student-focused brands (edtech, food delivery, apparel, apps)",
              "Multi-creator, multi-college campaigns under one contract, with one report", "From DU expansion"],
             ["<b>Foundation: Trust and Tracking</b>", "Built into every deal",
              "Verified creators, protected payments, unique codes, results report, ASCI-compliant disclosure", "Day one"]],
            [36, 46, 66, 22]),
      Spacer(1, 6),
      P("Why these four", H3)]
s += bullets([
    "<b>A</b> is what everyone pictures, but only works with the right buyers and tracking. It produces case studies.",
    "<b>B</b> is the fastest real revenue: fests and societies already spend on edits, posters and photos every semester, "
    "and they pay for a deliverable, not for a result they have to trust. It also gives creators steady work beyond ads.",
    "<b>C</b> solves two problems at once: Uniwise needs content (Task 3) and we need a low-risk trial for new creators.",
    "<b>D</b> is the business. Our advantage, many creators across many colleges under one booking, only matters to a brand "
    "once we can actually offer it.",
])
s += [Spacer(1, 4), P("What Creator Hub is not", H3)]
s += bullets([
    "Not a virality promise. We sell delivered work and tracked results.",
    "Not a talent agency that manages creators' careers. Creators keep their own deals outside Uniwise; we only ask that "
    "clients met through Uniwise are booked through Uniwise.",
    "Not an app on day one. The pilot runs on Google Forms, a Sheet, WhatsApp and UPI. We build software after we know what works.",
])

# ---------- 3. Workflow
s += [PageBreak(), P("3. The workflow, end to end", H2),
      P("One campaign, from first contact to rebooking. The same flow covers creative services; only the brief and "
        "deliverables change.")]
s.append(table([
    ["Step", "What happens", "Owner", "Tool (pilot)"],
    ["1. Lead", "Client found (outreach, referral, inbound form) or society asks for an editor/photographer", "Sales lead", "Lead sheet"],
    ["2. Brief", "15-minute call or form: goal, offer, budget, deadline, do's and don'ts", "Sales lead", "Brief form"],
    ["3. Match", "We shortlist 2 to 3 creators by niche, audience location, tier and availability; client picks or we pick", "Creator manager", "Creator sheet"],
    ["4. Quote and pay", "Fixed package price; client pays 50 to 100% upfront to Uniwise", "Sales lead", "UPI, invoice"],
    ["5. Creative plan", "Creator sends hook, script outline and shoot slot; we approve in 24 hours", "Creator + QC", "WhatsApp group"],
    ["6. Shoot and draft", "Creator shoots; one round of client changes included", "Creator", "Drive folder"],
    ["7. Approve and post", "Client approves; reel goes live as an Instagram Collab post with paid-partnership label and code", "Creator + QC", "Instagram"],
    ["8. Track", "Code redemptions or link clicks logged by the client (or our person at the counter for the first week)", "Ops", "Redemption sheet"],
    ["9. Report", "After 14 days: views, local reach (Insights top cities), redemptions, cost per customer", "Ops", "One-page report"],
    ["10. Pay and rebook", "Creator paid within 48 hours of approval; client offered a rebook discount if booked through us", "Ops + sales", "UPI"],
], [24, 86, 26, 34]))
s += [Spacer(1, 6), P("Gaps and how we fix them", H3),
      table([["Gap or problem", "Fix"],
             ["Client and creator meet, then deal directly next time (leakage)",
              "Creator agreement with a non-circumvention clause for Uniwise clients; the value only we give (payment protection, "
              "replacement creator, report, bundles); rebook discount; creators' tier and featuring depend on platform deals"],
             ["Creator misses deadlines or ghosts", "Advance held by Uniwise until delivery; backup creator on every booking; strike system"],
             ["Client changes the brief endlessly", "One revision included; extra revisions charged; brief signed off before shooting"],
             ["Client disputes results", "Agree the metric and how it is counted before posting; report uses Insights screenshots and the code log"],
             ["Reels look like ads and flop", "Creator keeps their own style; our brief gives the offer and must-say points, not a script"],
             ["Undisclosed ads (ASCI rules)", "Every paid post uses Instagram's paid-partnership label or #ad; written into the agreement"],
             ["Client hard to reach on redemptions", "First week: a team member checks the code log in person; simple counter card for staff"],
             ["Creator overloaded with ads, audience tunes out", "Cap of 3 sponsored reels a month per creator"],
             ["Exams and holidays kill demand and supply", "Plan around December exams and summer; push creative services before fests"]],
            [55, 115])]

# ---------- 4. Creator onboarding
s += [PageBreak(), P("4. Creator onboarding", H2),
      P("Supply is not our constraint (the base case needs about 110 creators at peak across DTU and DU), so we can be "
        "selective. We start with a small, high-quality <b>Founding Creators</b> batch of about 20 at DTU."),
      P("Where to find them", H3)]
s += bullets([
    "The team's own list of known photographers, dancers, editors, designers and coders on campus.",
    "Media, photography, film and design societies; fest media teams; society social-media heads.",
    "Instagram: DTU location tags, campus meme and confession pages, people who already make campus reels.",
    "Referrals: each Founding Creator nominates two more (and gets a bonus when their nominee completes a paid job).",
])
s += [P("How they join", H3)]
s += numbered([
    "<b>Apply (5 minutes):</b> Google Form with name, college and year, Instagram handle, skills (reels, photo, edit, design, anchoring), "
    "3 best work links, niches (food, fitness, tech, fashion, study), rates they expect, availability.",
    "<b>Screen:</b> we check Instagram Insights screenshots (followers, average reel views, top cities, age split). "
    "Local audience matters more than follower count.",
    "<b>Trial task (paid in credit or featuring):</b> one reel or edit for the Uniwise Content Engine, made to a real brief and deadline. "
    "This tests reliability, not just talent.",
    "<b>Agreement:</b> one-page creator agreement: payout terms, disclosure rules, non-circumvention for Uniwise clients, "
    "3 sponsored reels a month cap, content usage rights.",
    "<b>Welcome:</b> added to the Creators WhatsApp community, given the brief template, a 20-minute session on how to do a "
    "sponsored reel that doesn't feel like an ad, and their creator card in our database.",
])
s += [P("Creator tiers", H3),
      table([["Tier", "How to reach it", "What they get"],
             ["Rookie", "Passed screening and trial task", "Creative-services jobs, Uniwise content, smaller local campaigns"],
             ["Verified", "3 paid jobs delivered on time, client rating 4+ of 5", "All local campaigns, featured on our page, higher rate"],
             ["Pro", "10 jobs, strong tracked results", "Brand packages, first pick of jobs, mentoring Rookies (paid)"]],
            [24, 66, 80]),
      Spacer(1, 6), P("What we offer creators (the honest pitch)", H3)]
s += bullets([
    "About Rs 1,200 for a Rs 1,500 local reel, around Rs 300 an hour, which beats most student part-time work.",
    "Paid within 48 hours of approval; Uniwise chases the client, not the creator.",
    "A portfolio with real clients and real results, and a path to brand deals across colleges.",
    "Not a career: at 3 sponsored reels a month the ceiling is around Rs 3,600 a month from campaigns, more with creative services. "
    "Saying this upfront builds trust.",
])

# ---------- 5. Approach: clients and pricing
s += [PageBreak(), P("5. Approach: which clients first, and what we charge", H2),
      P("Finding the first clients", H3)]
s += bullets([
    "<b>Week 1 map count:</b> list every student-facing business within about 2 km of DTU on Google Maps (the quant model assumed 80; "
    "we need the real number), tagged by category.",
    "<b>Priority order:</b> PGs and flat brokers, gyms, coaching and test-prep, driving schools, event organisers and fests, "
    "then food places with a strong offer.",
    "<b>Walk-in pitch, not DMs:</b> two people, a printed one-page offer, and a past example. Owners near campus decide on the spot.",
    "<b>Societies:</b> message every fest and society head before the next fest season with a creative-services menu.",
])
s += [P("Pitch in three sentences (local business)", H3),
      callout("\"Students near DTU trust seniors more than ads. We'll get two campus creators to feature your PG/gym with a code "
              "only their followers have, so you'll see exactly how many students came from it. For the pilot, you pay a small "
              "fixed fee and a bonus only for students who actually sign up.\""),
      Spacer(1, 6), P("Price menu for the pilot", H3),
      table([["Package", "Price (pilot)", "Why"],
             ["High-ticket local (PG, gym, coaching)", "Rs 1,000 fixed + Rs 200 to 500 per tracked sign-up",
              "Low risk for the client; one sign-up pays for it"],
             ["Food and cafes", "Rs 600 to 800 per reel, or free meal + Rs 300 to 500",
              "At Rs 800 the base case roughly breaks even for the cafe"],
             ["Creative services (edit, photo, poster, aftermovie)", "Creator's quote + 15 to 20% Uniwise fee",
              "Societies pay for deliverables; easy first revenue"],
             ["Fest bundle", "Photographer + editor + 3 reels, one price",
              "\"All in one in a single deal\" for fest teams"],
             ["Brand package (later)", "Rs 10,000+ for 5 creators across colleges", "Real margin; Uniwise's actual advantage"]],
            [52, 60, 58]), Spacer(1, 3),
      P("Uniwise keeps 20% of creator fees on campaigns. This is in line with agencies (15 to 25%) and is defensible only while "
        "we do real work: briefing, quality checks, payment protection and tracking.", S)]

# ---------- 6. Anti-bypass
s += [Spacer(1, 4), P("6. Keeping clients on Uniwise", H2),
      P("If more than about 20% of repeat business moves off-platform, the model stops working. We can't stop it entirely, so we make "
        "booking through us clearly better:")]
s += bullets([
    "<b>Payment protection:</b> client pays us; we pay the creator only after approval. Replacement creator if someone drops out.",
    "<b>Bundles:</b> 2 to 3 creators in one booking, which a client can't easily arrange alone.",
    "<b>The results report:</b> tracked codes and a cost-per-customer number that only exist when we run the campaign.",
    "<b>Rebook discount</b> (for example 10% off the third campaign) and a monthly retainer option for regular clients.",
    "<b>Creator side:</b> non-circumvention clause for 6 months for clients met through Uniwise; tier, featuring and brand-package "
    "access all depend on platform jobs.",
])

# ---------- 7. Execution timeline
s += [PageBreak(), P("7. Execution: the first eight weeks", H2),
      table([["When", "Goal", "Key actions", "Done when"],
             ["13 to 18 Oct", "Set up",
              "Finalise pillars and prices; creator form, brief form, agreement, lead sheet, redemption sheet; "
              "Google Maps count of businesses; outreach list of societies", "All forms live; list of nearby businesses with categories"],
             ["19 to 31 Oct", "Founding Creators",
              "Recruit and screen; trial tasks via the Uniwise Content Engine; sign agreements; first Creators meet-up",
              "20 creators signed, at least 10 with completed trials"],
             ["19 to 31 Oct (parallel)", "First clients",
              "Walk-in pitches to 30+ businesses; message 20+ society and fest heads", "8 to 10 committed pilot clients"],
             ["1 to 21 Nov", "Pilot campaigns",
              "Run 15 to 20 tracked campaigns across A and B; plan around Diwali week; one person on tracking",
              "15+ campaigns posted with codes"],
             ["22 to 30 Nov", "Measure",
              "14-day reports to every client; collect ratings; ask for rebooks; write 3 case studies", "All reports sent; data sheet complete"],
             ["1 to 7 Dec", "Decide",
              "Go/no-go review using the metrics below; update the quant model with real numbers", "Decision and plan for January"],
             ["Dec exams", "Quiet build", "Case-study reels, DU creator outreach, brand pitch deck", "Ready to sell in January"]],
            [24, 26, 76, 44]),
      Spacer(1, 6), P("8. Pilot metrics and the go/no-go test", H2),
      table([["Metric", "Go if", "Why it matters"],
             ["Local viewers who redeem or sign up (food)", "above 2.6%", "Below this a cafe reel doesn't pay for itself"],
             ["High-ticket clients with at least 1 tracked sign-up", "at least 60%", "Proves the high-value category bet"],
             ["Clients who rebook or ask to", "at least 40%", "The model depends on repeat business"],
             ["Repeat deals that went off-platform", "below 20%", "Above this the model stops working"],
             ["Creator jobs delivered on time", "at least 90%", "Reliability is what we sell"],
             ["Creative-services jobs completed", "at least 5", "Tests the fastest revenue pillar"],
             ["Average client rating", "4 of 5 or higher", "Needed for case studies and referrals"]],
            [70, 30, 70]), Spacer(1, 5),
      P("If the food numbers fail but high-ticket and services pass, drop cafes and double down on those. If most metrics fail, "
        "rethink pricing (pay-per-result only) before scaling to DU.", B)]

# ---------- 9. Team and tools
s += [P("9. Team roles and tools", H2),
      table([["Role", "Does", "Weekly time"],
             ["Creator manager", "Recruits, screens and supports creators; matching; QC of drafts", "6 to 8 hours"],
             ["Sales lead (2 people)", "Business and society outreach, briefs, quotes, rebooking", "8 to 10 hours each"],
             ["Ops and tracking", "Payments, code logs, 14-day reports, data sheet", "4 to 6 hours"],
             ["Content lead", "Runs the Uniwise Content Engine and the build-in-public series", "4 to 6 hours"]],
            [36, 100, 34]), Spacer(1, 3),
      P("Pilot stack, all free: Google Forms and Sheets, WhatsApp Community, Google Drive, UPI, Instagram Collab posts, "
        "Canva for reports. No app until the pilot shows what to build.", S)]

# ---------- 10. Risks
s += [PageBreak(), P("10. Risks", H2),
      table([["Risk", "Likelihood", "What we do"],
             ["Local clients see few customers and don't return", "High for food, lower for high-ticket", "Lead with high-ticket; pay-per-result pricing; honest expectations"],
             ["Leakage after the first booking", "Medium", "Section 6 measures; track it from day one"],
             ["Creator quality is uneven", "Medium", "Trial task, tiers, QC step, backup creator"],
             ["Clients don't log redemptions properly", "Medium", "Simple counter card; our person checks in week 1; link tracking where possible"],
             ["Too few creators outside DTU for brand packages", "Medium", "Start DU creator outreach in December, before selling packages"],
             ["Disclosure or brand-safety issue", "Low", "Paid-partnership label mandatory; no alcohol, betting or misleading claims"],
             ["Team time runs out around exams", "High in December", "Pilot ends before exams; December is for building, not selling"]],
            [58, 34, 78])]

# ---------- 11. Ideas
s += [Spacer(1, 4), P("11. Extra ideas worth trying", H2)]
s += bullets([
    "<b>\"Senior Recommends\" series:</b> one recurring format (a senior's honest pick for PGs, gyms, food, coaching) that clients buy "
    "into. A known format feels less like an ad and is easy to sell.",
    "<b>PG and flat hunting season:</b> a July to August bundle when new students look for rooms. PGs pay most then.",
    "<b>Fest Content Squad:</b> a pre-built team (photographer, editor, two reel makers) sold to fest teams as one booking.",
    "<b>Creator of the Month:</b> featured on Uniwise's page with their best result; free motivation and social proof.",
    "<b>Public rate card and results wall:</b> transparent prices and real case studies build trust with small owners.",
    "<b>Creator Skill Nights:</b> monthly free sessions (editing, hooks, pricing). Grows supply and our brand at once.",
    "<b>Society sponsorship bridge:</b> when the Sponsors Hub lands a sponsor for a fest, upsell creator content as part of the deal.",
    "<b>Event Hub tie-in:</b> event organisers listed on the Events Hub get a discounted promo reel package.",
])

# ---------- 12. Discussion
s += [Spacer(1, 4), P("12. Decisions for the team before Wednesday", H2)]
s += numbered([
    "Do we agree to lead with high-ticket local clients and creative services, not cafes?",
    "Pilot pricing: fixed + per-sign-up bonus for high-ticket, or fixed fee only?",
    "Who takes the four roles in Section 9?",
    "Founding Creators: who is already on our list, and who runs the trial tasks?",
    "Who does the Google Maps business count this week?",
])

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm,
                        title="Creator Hub Launch Plan", author="UniWize core team")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("ok")
