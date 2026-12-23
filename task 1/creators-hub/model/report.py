import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether)

D = "/tmp/claude-0/-home-claude/e69a13b9-40dd-5b3c-88f2-6602cf32c48e/scratchpad/"
OUT = "/mnt/project-files/uniwise/creators-hub/Creators_Hub_Quantitative_Feasibility.pdf"
o = json.load(open(D + "model_out.json"))
mc = o["mc"]

INK, INK2, ACC, RULE = colors.HexColor("#0b0b0b"), colors.HexColor("#52514e"), colors.HexColor("#2a78d6"), colors.HexColor("#d9d8d3")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=INK, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=10, spaceAfter=5)
H3 = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, leading=13.2, textColor=INK, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8, leading=10.5, textColor=INK2)
BUL = ParagraphStyle("bul", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2.5)
BOX = ParagraphStyle("box", parent=B, fontSize=9.5, leading=13.5)
TC = ParagraphStyle("tc", parent=B, fontSize=8.3, leading=10.4, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold")

def P(t, st=B): return Paragraph(t, st)
def bullets(items): return [Paragraph(i, BUL, bulletText="•") for i in items]
def L(x): return f"Rs {x/1e5:.1f} lakh" if abs(x) >= 1e5 else f"Rs {x:,.0f}"
def pct(x, d=0): return f"{x*100:.{d}f}%"
def table(rows, widths, head=True):
    data = [[Paragraph(str(c), TH if (head and i == 0) else TC) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w*mm for w in widths], repeatRows=1 if head else 0)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK),
          ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    t.setStyle(TableStyle(st)); return t
def callout(text):
    t = Table([[Paragraph(text, BOX)]], colWidths=[170*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef4fc")), ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t
def img(name, w=170):
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(D + name).getSize(); return Image(D + name, w*mm, w*mm*ih/iw)
def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(INK2)
    c.drawString(20*mm, 10*mm, "Uniwise | Creators Hub quantitative feasibility | October 2026")
    c.drawRightString(190*mm, 10*mm, f"Page {d.page}"); c.restoreState()

yrs = o["years"]; mix = o["rev_mix"]
s = []
s += [P("Creators Hub: Does the Maths Work?", H1),
      P("A quantitative feasibility study using public data, a Monte Carlo campaign model and three 36-month scenarios. Prepared for the Uniwise core team, 12 October 2026.", S),
      Spacer(1, 6)]

s += [P("1. The answer in one page", H2),
      callout(f"<b>Creators Hub can work, but not in the form we have been describing.</b> A Rs 1,500 campus reel for a food stall "
              f"pays for itself only about <b>{pct(mc['p_roi_total_ge1'])}</b> of the time in our simulation, and Uniwise keeps only "
              f"<b>Rs {o['net_per_local']:.0f}</b> of it. Even if 30% of all ~80 nearby DTU businesses bought one reel a month, Uniwise would net about "
              f"<b>{L(o['dtu_ceiling']['0.3'])}</b> a month. The model only reaches profit when three things change: "
              f"(1) sell to <b>high-value categories</b> (PGs, gyms, coaching, events) instead of mostly cafes; "
              f"(2) sell <b>multi-campus packages to student-focused brands</b>, where Uniwise's real advantage (one contract, many creators, many colleges) is worth paying for; "
              f"(3) keep <b>off-platform leakage</b> below about 20%."),
      Spacer(1, 6),
      P("Key numbers", H3),
      table([["Question", "Answer from the model", "How sure"],
             ["Chance a campus nano creator's reel passes 10K views", f"about 0.1% to 0.6% per reel (1 in 170 to 1 in 700)", "Medium: fitted to public benchmarks"],
             ["Chance of at least one 10K+ reel in our first 100 campaigns", pct(o["at_least_one"]["100"]), "Medium"],
             ["Cost per 1,000 views: campus reel vs Meta ads", f"Rs {o['creator_cpm']:,.0f} vs Rs {o['meta_cpm_inr']:.0f} ({o['cpm_ratio']:.0f}x dearer)", "High on direction"],
             ["Median new customers a cafe gets from one reel", f"{mc['new_cust_median']:.1f} (10th-90th pct: {mc['new_cust_p10']:.1f} to {mc['new_cust_p90']:.0f})", "Low: needs pilot data"],
             ["Cafe campaigns that earn back their cost", f"{pct(mc['p_roi_total_ge1'])} (incl. repeat visits)", "Low: needs pilot data"],
             ["Uniwise net revenue per Rs 1,500 campaign", f"Rs {o['net_per_local']:.0f} (20% take minus 2% payment fee)", "High"],
             ["Campaigns a month to pay one Rs 25,000 salary", f"{o['breakeven']['Rs 25,000/month'][0]:.0f} local, or {o['breakeven']['Rs 25,000/month'][1]:.0f} brand packages", "High (arithmetic)"],
             ["Year-3 revenue: bear / base / bull", f"{L(yrs['Bear'][2][0])} / {L(yrs['Base'][2][0])} / {L(yrs['Bull'][2][0])}", "Low: scenario ranges"]],
            [62, 70, 38]),
      Spacer(1, 4),
      P("Every input is listed with its source in Section 10. Numbers marked ASSUMPTION are our estimates and are the first things the pilot should replace with real data.", S),
      PageBreak()]

# 2 market
dtu = o["A"]["dtu_students"][0]; du = o["A"]["du_ug_admits"][0]*3.3 + o["A"]["du_pg_admits"][0]*2
s += [P("2. Market size: how many students, how much money", H2),
      P(f"Students are the audience, but they are not the buyer. The buyers are businesses and organisations that want to reach them. So the market has two sides, and the paying side is much smaller than the student numbers suggest."),
      table([["Segment", "Students", "Basis"],
             ["DTU", f"{dtu:,}", "NIRF 2025: UG 10,431, PG 507, PhD 1,309"],
             ["Delhi University (69 colleges)", f"about {du/1e5:.1f} lakh", "72,230 UG + 10,457 PG admitted in 2025-26 (Careers360). Stock = UG x 3.3 years + PG x 2 (ASSUMPTION)"],
             ["DTU + DU", f"about {(dtu+du)/1e5:.1f} lakh", "Phase 1 and 2 of the roadmap"]], [45, 30, 95]),
      Spacer(1, 6),
      P("Buyers near DTU (ASSUMPTION, to be counted on Google Maps in week 1)", H3),
      P("We assume about 80 student-facing businesses within ~2 km of DTU (food, cafes, printing, PGs, gyms, coaching), about 50 societies and fest teams, and, from month 5 to 13 depending on scenario, a few student-focused brands buying multi-campus packages."),
      P("The DTU ceiling", H3),
      P(f"If every one of those 80 businesses bought one Rs 1,500 reel each month, the gross spend would be Rs 1.2 lakh a month and Uniwise would keep Rs 21,600. Realistic adoption is far lower:"),
      table([["Share of DTU businesses buying 1 reel/month", "10%", "20%", "30%", "50%"],
             ["Uniwise net revenue per month"] + [L(o["dtu_ceiling"][k]) for k in ("0.1", "0.2", "0.3", "0.5")]], [70, 25, 25, 25, 25]),
      Spacer(1, 4),
      callout("<b>Implication:</b> DTU alone is a proving ground, not a business. Its job is to produce evidence (tracked redemptions, case studies) "
              "that lets us sell at DU scale and to brands. The roadmap's plan to launch Creators Hub first is fine, but DTU revenue should not be in anyone's expectations."),
      Spacer(1, 4),
      P("For context: India's influencer marketing market is about Rs 3,000-3,500 crore (Kofluence 2025), with an estimated 1.8-2.3 million creators active on Instagram. "
        "HypeAuditor's 2026 data puts 81.5% of Instagram creators in the nano tier (1K-10K followers), which is where almost all campus creators sit.", S),
      PageBreak()]

# 3 virality
vt = o["viral_table"]
rows = [["Creator size", "Spread (sigma)", "P(> 5K views)", "P(> 10K views)", "P(> 100K views)"]]
for r in vt:
    rows.append([r[0], f"{r[1]}", pct(r[2], 2), pct(r[3], 2), ("< 0.01%" if r[4] < 1e-4 else pct(r[4], 2))])
s += [P("3. What is the probability of a reel blowing up?", H2),
      P("Reel views follow a heavy-tailed distribution: most reels get a few hundred views and a tiny share gets thousands of times more. We modelled each creator's views as a "
        "<b>log-normal distribution</b> centred on public averages for their size (Socialinsider 2025: 580 average views for accounts with 1-5K followers, 1,000 for 5-10K). "
        "Sigma is how unpredictable a creator is; we cannot measure it without data, so we show three values. As a cross-check, we fitted the same curve to Quso's study of "
        "32,229 short videos, where 1 in 6 passed 1K views, 1 in 35 passed 10K and 1 in 358 passed 100K."),
      table(rows, [50, 25, 30, 32, 33]), Spacer(1, 4),
      img("c_views.png", 160),
      P("Simulated views for a typical campus creator (average 800 views, sigma 1.2).", S),
      P("What this means", H3)]
s += bullets([
    f"A typical campus creator has roughly a <b>1 in 290</b> chance per reel of passing 10K views. Over our first 100 campaign reels, there is a {pct(o['at_least_one']['100'])} chance that at least one does; over 300, {pct(o['at_least_one']['300'])}.",
    "The platform-wide row is much higher because it mixes in big accounts. Do not use \"1 in 35 reels go viral\" for planning; it does not apply to campus creators.",
    "<b>Virality is not the product.</b> A viral reel's extra views come mostly from outside Delhi through Explore, and those people cannot visit a DTU food stall. For local clients, what matters is the "
    "number of nearby viewers, and that is set by the creator's local following, not by luck. Virality matters for Uniwise's own brand account, not for a client's ROI.",
    "Sell guaranteed outcomes (delivered reel, story, minimum views, tracked code), never viral potential. Promising virality guarantees disappointed clients."])
s += [PageBreak()]

# 4 unit economics
s += [P("4. Does a campaign make money for the business that pays for it?", H2),
      P("This is the most important question, because if clients lose money they do not come back, and the whole model rests on repeat purchases. "
        "We simulated 200,000 campaigns of a Rs 1,500 reel for a campus cafe, drawing each input from a range:"),
      table([["Input", "Range used (low / most likely / high)", "Source"],
             ["Views per reel", "log-normal, average 500 / 800 / 1,500", "Socialinsider 2025 (nano averages)"],
             ["Share of viewers who are local", "20% / 40% / 60%", "ASSUMPTION. Check with Instagram Insights 'top cities'"],
             ["Local viewers who visit within 2 weeks", "0.5% / 1.5% / 4%", "Food & beverage conversion 1-3% (Umbrex); higher end assumes an offer code"],
             ["Order value", "Rs 120 / 180 / 300", "ASSUMPTION"],
             ["Contribution margin", "40% / 50% / 60%", "ASSUMPTION"],
             ["Extra visits per new customer in a semester", "0 / 1 / 3", "ASSUMPTION"]], [52, 55, 63]),
      Spacer(1, 4), img("c_roi.png", 140),
      P(f"Result: the median cafe earns back <b>{mc['roi_total_median']:.2f}x</b> its spend including repeat visits ({mc['roi_first_median']:.2f}x from first visits alone). "
        f"Only <b>{pct(mc['p_roi_total_ge1'])}</b> of campaigns break even. Buying three creators for Rs 4,000 does not help ({pct(mc['p_roi_total_ge1_bundle3'])}), because cost grows as fast as reach. "
        f"The median reel brings {mc['new_cust_median']:.1f} new customers; a cafe needs about {mc['breakeven_cust_total']:.0f} (each worth about Rs 180 of profit over two visits)."),
      P("Which assumptions matter most", H3), img("c_tornado.png", 140),
      P(f"Each bar shows the cafe's ROI when one input moves across its range and the rest stay at their most likely value. The <b>visit rate</b> dominates: the campaign breaks even "
        f"if about <b>{pct(o['breakeven_visit'], 1)}</b> of local viewers visit. That single number is what the pilot must measure, with a unique code per creator."),
      PageBreak()]

# 5 categories & pricing
s += [P("5. Who should Creators Hub sell to?", H2),
      P("The same reel is worth very different amounts to different businesses. A cafe earns about Rs 90 per visit; a gym earns thousands per member. "
        "The chart shows how many new customers each category needs to repay a Rs 1,500 reel (profit per customer is our ASSUMPTION; see Section 10)."),
      img("c_category.png", 160),
      P("High-ticket categories convert at lower rates than food, so the 3.2 median does not transfer directly. But they need 10-40 times fewer customers, "
        "so even a much lower conversion rate leaves them comfortably profitable. <b>A PG owner who fills one bed has paid for the campaign.</b>"),
      P("Cost per view versus Meta ads", H3),
      P(f"The median Meta ad CPM in India is about $1.35 (Superads, Jul 2025-Jul 2026), around Rs {o['meta_cpm_inr']:.0f} per 1,000 impressions. "
        f"A Rs 1,500 campus reel with 800 views costs Rs {o['creator_cpm']:,.0f} per 1,000, which is <b>{o['cpm_ratio']:.0f}x more expensive</b>. Meta also lets a shop target "
        "18-24 year olds within a small radius. So Creators Hub cannot win on reach. It must win on <b>trust and conversion</b> (a familiar senior recommending a place) "
        "and on <b>convenience</b> (one booking, many creators, shoot handled). The pilot must show conversion at least ~16x higher than an ad to justify the price."),
      P("Pricing approaches to test", H3),
      table([["Model", "How it works", "Pros", "Cons"],
             ["Flat fee (current idea)", "Rs 1,000-1,500 per reel", "Simple, predictable", "Client bears all risk; poor fit for cafes"],
             ["Lower price for food", "Rs 600-800 per reel for food clients", "Breaks even at base case (ROI ~1.08 at Rs 800)", "Creator earns ~Rs 500-650 a reel"],
             ["Pay-per-redemption", "Client pays e.g. Rs 40 per redeemed code", "Client never loses money; proves value", "Uniwise and creator carry risk; needs tracking"],
             ["Hybrid", "Small fixed fee + per-redemption bonus", "Shares risk; rewards good creators", "More complex to explain"],
             ["Barter + fee", "Free meal for creator + Rs 300-500 fee", "Common for nano creators; cheap for cafes", "Little revenue for Uniwise"],
             ["Brand package", "Rs 10,000+ for 5 creators across colleges", "Real margin; uses Uniwise's network", "Needs a creator pool across colleges first"]],
            [30, 45, 48, 47]),
      PageBreak()]

# 6 money distribution
sp = o["split"]
s += [P("6. Where does the money go?", H2),
      P("Split of a single Rs 1,500 campaign at a 20% take rate:"),
      table([["Party", "Amount", "Share"]] + [[k, f"Rs {v:,.0f}", pct(v/1500)] for k, v in sp.items()], [60, 40, 30]),
      Spacer(1, 4),
      P("Benchmarks for the take rate: agencies charge 15-25% of creator spend, self-serve platforms 8-15% (upGrowth 2026). 20% is defensible only while Uniwise does real work: "
        "briefing, quality checks, payment protection and tracking. GST at 18% applies on top of Uniwise's fee once registered (mandatory above Rs 20 lakh turnover for services) and is passed to the client, so it is not in the margins here.", S),
      P("Is it worth it for the creator?", H3),
      P(f"At Rs 1,200 per reel and about 4 hours per reel (idea, shoot, edit, revisions: ASSUMPTION), a creator earns about <b>Rs {o['creator_hourly']:.0f} an hour</b>, which beats most student part-time work. "
        "If we keep each creator to at most 3 sponsored reels a month (to protect their audience's trust), the most a creator earns through Uniwise is about Rs 3,600 a month. "
        "That is pocket money, not a living, so the pitch to creators should be portfolio, steady side income and brand deals, not a career."),
      P("How much creator supply is needed?", H3),
      table([["Scenario", "Peak creator-reels per month", "Creators needed (max 3 each)"]] +
            [[k, f"{v[0]:.0f}", f"{v[1]:.0f}"] for k, v in o["creator_need"].items()], [40, 60, 60]),
      P("Brand packages count as 5 reels. The base case needs about 110 active creators at peak, across DTU and DU. "
        "Supply is unlikely to be the constraint; buyers are."),
      P("Break-even volumes for Uniwise", H3),
      table([["Monthly cost to cover", "Local campaigns needed (Rs 270 each)", "or brand packages needed (Rs 1,800 each)"]] +
            [[k, f"{v[0]:.0f}", f"{v[1]:.0f}"] for k, v in o["breakeven"].items()], [50, 60, 60]),
      Spacer(1, 4),
      callout("<b>One brand package is worth almost seven local reels to Uniwise.</b> The local-business side builds proof and creator supply; the brand side pays the bills."),
      PageBreak()]

# 7 scenarios
SC = o["SC"]
s += [P("7. Three-year scenarios", H2),
      P("Month 1 is November 2026. DTU only for months 1-6, DU from month 7, other Delhi colleges from month 19 (base and bull). Demand follows the academic calendar: "
        "low in December and May (exams) and June-July (summer break), and high in February and September-October (fests). All inputs below are ASSUMPTIONS chosen to bracket plausible outcomes."),
      table([["Driver", "Bear", "Base", "Bull"],
             ["Share of nearby businesses that buy", *[pct(SC[k]["adopt"]) for k in SC]],
             ["Campaigns per buyer per active month", *[str(SC[k]["freq"]) for k in SC]],
             ["Repeat business lost off-platform (leakage)", *[pct(SC[k]["leak"]) for k in SC]],
             ["Student-brand packages per month (at full ramp)", *[str(SC[k]["brand_max"]) for k in SC]],
             ["DU businesses reached / other Delhi", *[f"{SC[k]['du_biz']} / {SC[k]['delhi_biz']}" for k in SC]],
             ["Monthly costs (team stipends, tools, marketing)", "Rs 2K, then 8K", "Rs 5K, 20K, then 60K", "Rs 5K, 30K, then 1.2 lakh"]], [70, 33, 33, 34]),
      Spacer(1, 4),
      table([["Result", "Bear", "Base", "Bull"],
             ["Year 1 revenue (GMV)", *[f"{L(yrs[k][0][0])} ({L(yrs[k][0][1])})" for k in SC]],
             ["Year 2 revenue (GMV)", *[f"{L(yrs[k][1][0])} ({L(yrs[k][1][1])})" for k in SC]],
             ["Year 3 revenue (GMV)", *[f"{L(yrs[k][2][0])} ({L(yrs[k][2][1])})" for k in SC]],
             ["Cash position after 36 months", *[L(o["scen"][k][-1]["cum"]) for k in SC]]], [55, 38, 38, 39]),
      Spacer(1, 4), img("c_cash.png", 160),
      KeepTogether([P("Base case month by month", H3), img("c_base_monthly.png", 160),
      P("In the base case revenue covers costs only in the strong months of year 3; the summer and exam dips push it back under. "
        "Only the bull case, with high adoption, low leakage and ~25 brand packages a month, builds a real cash surplus.", S)]),
      PageBreak()]

# 8 risks & plan
s += [P("8. Risks we can put numbers on", H2),
      table([["Risk", "What the numbers say", "Mitigation"],
             ["Leakage (client goes direct to creator)", "Moving leakage from 30% to 15% raises base year-3 revenue by about 16%. "
              "Research is mixed: one cleaning platform saw almost none (Bray et al.), another lost ~24% of jobs (Karacaoglu et al. 2022).",
              "Keep value in the platform: tracking dashboard, payment protection, multi-creator booking, repeat discount"],
             ["Clients lose money", f"Only {pct(mc['p_roi_total_ge1'])} of cafe campaigns break even at Rs 1,500", "Shift category mix; lower price or pay-per-redemption for food"],
             ["Seasonality", "June-July demand at 20-30% of normal; December and May at 40%", "Sell semester packages; push fest season hard; build cash in Feb and Sep-Oct"],
             ["Audience fatigue", "A creator with 2,000 mostly-local followers posting 3 ads a month will see engagement drop", "Cap sponsored reels per creator; rotate creators"],
             ["Concentration on one campus", "DTU ceiling is about Rs 5-10K net per month", "Reach DU North Campus (Kamla Nagar, Hudson Lane) by month 7"],
             ["Platform risk (Instagram reach changes)", "Socialinsider: reel engagement fell from 0.52% (2025) to 0.48% (Q2 2026)", "Sell outcomes (codes, visits), not views"]],
            [38, 70, 62]),
      P("9. Pilot plan: replace assumptions with data", H2),
      P("Run 15-20 paid or subsidised campaigns at DTU over 6-8 weeks before building more product. Track every campaign in one sheet:")]
s += bullets(["Views, reach and Instagram Insights 'top cities' (gives the local share)",
              "Unique code or QR per creator per client: redemptions in 14 days (gives the visit rate, the most important number)",
              "Client's order value and whether redeemers return (gives repeat rate)",
              "Creator's hours spent; whether the client re-books, and whether through Uniwise (gives leakage)",
              "Mix: at least 5 food, 5 high-ticket (PG, gym, coaching), and 3 societies/fests"])
s += [P("Go / adjust / stop thresholds", H3),
      table([["Measured after pilot", "Go", "Adjust", "Stop or pivot"],
             ["Local viewers who redeem", "> 2.6%", "1-2.6%: cut food price or go per-redemption", "< 1%"],
             ["Clients who re-book within 6 weeks", "> 40%", "20-40%", "< 20%"],
             ["Re-bookings that stay on Uniwise", "> 80%", "60-80%", "< 60%"],
             ["Student brands that say yes to a paid pilot (pitch 10)", ">= 2", "1", "0"]], [55, 25, 55, 35]),
      PageBreak()]

# 10 sources & assumptions
s += [P("10. Sources and assumptions", H2),
      P("Public data used", H3)]
src = [
 "NIRF 2025 data submission, Delhi Technological University (nirfindia.org/nirfpdfcdn/2025/pdf/Engineering/IR-E-U-0098.pdf): 12,247 students.",
 "Careers360, 28 Nov 2025: DU UG admissions 72,230 across 69 colleges; PG 10,457.",
 "Dazzlerr, Influencer rates India 2026: nano (1K-10K) reel Rs 500-5,000; micro Rs 5,000-25,000.",
 "upGrowth, Influencer marketing pricing India 2026: nano Rs 2,000-8,000 per deliverable; agency commission 15-25%; self-serve platforms 8-15%.",
 "Kofluence, Micro vs Nano vs Macro 2026: nano engagement 5-10%, reel Rs 1,000-12,000. Kofluence 2025 report via Storyboard18: market Rs 3,000-3,500 crore; 1.8-2.3M Instagram creators.",
 "HypeAuditor State of Influencer Marketing 2026, via EMARKETER (24 Feb 2026): nano engagement 1.78%; 81.5% of Instagram creators are nano.",
 "Socialinsider 2025 Instagram benchmarks: average reel views 580 (1-5K followers), 1,000 (5-10K); reel engagement 0.52% (2025), 0.48% (Q2 2026).",
 "Quso.ai research on 32,229 matured short videos: 1 in 6 pass 1K views, 1 in 35 pass 10K, 1 in 358 pass 100K; Instagram reel median 182 views.",
 "Superads Facebook Ads CPM, India: median $1.35, monthly range $0.36-$5.02 (Jul 2025-Jul 2026).",
 "Umbrex, Conversions from influencer content: conversion 1-5% overall, food & beverage 1-3%.",
 "Bray et al., A disquieting lack of evidence for disintermediation in a home-cleaning platform (Kellogg/SSRN); Karacaoglu et al. 2022 as cited there (~24%).",
]
s += bullets(src)
s += [P("Our assumptions (change these in the spreadsheet)", H3),
      table([["Assumption", "Value", "Why"],
             ["Campus reel price", "Rs 1,500", "Low end of nano rate cards, matching a student creator with 1-5K followers"],
             ["Brand package", "Rs 10,000 for 5 reels across colleges", "Below one micro-creator reel; affordable for D2C brands and apps"],
             ["Take rate / payment fee", "20% / 2%", "Middle of agency range; typical gateway fee"],
             ["Nearby businesses (DTU / DU / other Delhi)", "80 / 300-900 / 0-1,500", "Rough; count on Google Maps"],
             ["Societies buying promotion", "50 at DTU, 4x that at DU", "Rough"],
             ["Profit per new customer by category", "Cafe Rs 180, bubble tea Rs 242, gym Rs 3,240, print Rs 144, PG Rs 2,700, coaching Rs 7,500, event Rs 210", "Ticket x margin x visits; illustrative"],
             ["Hours per reel", "4", "Idea, shoot, edit, revisions"],
             ["Max sponsored reels per creator", "3 per month", "Protects audience trust"],
             ["Seasonality", "Feb 1.3x; Sep-Oct 1.1-1.2x; Dec & May 0.4x; Jun 0.2x; Jul 0.3x", "Academic calendar"],
             ["USD to INR", "85", ""]], [50, 55, 65]),
      Spacer(1, 6),
      P("Method note: the model is a Python script (Monte Carlo, 200,000 draws, fixed seed) saved alongside this PDF together with an Excel version of the inputs and scenarios, "
        "so anyone on the team can change an assumption and see the effect.", S)]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm,
                        title="Creators Hub Quantitative Feasibility", author="Uniwise")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("written", OUT)
