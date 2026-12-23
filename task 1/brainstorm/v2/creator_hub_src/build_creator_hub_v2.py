"""Builds Creator_Hub_Launch_Plan_v2.pdf (Task 4 retry: Creator Hub pillars, workflow, onboarding, approach, execution).

Run: python3 build_creator_hub_v2.py [output.pdf]
Every number in the text comes from creator_hub_v2_model.py in this folder (Monte Carlo, seed 7) or from a numbered source.
"""
import os
import sys
import runpy
import datetime as dt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
                                KeepTogether, CondPageBreak)
from reportlab.graphics.shapes import Drawing, Rect, Line, String

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "Creator_Hub_Launch_Plan_v2.pdf")
M = runpy.run_path(os.path.join(HERE, "creator_hub_v2_model.py"))["out"]

# ------------------------------------------------------------------ fonts and colours
FD = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS", FD + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LS-B", FD + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("LS-I", FD + "LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("LS-BI", FD + "LiberationSans-BoldItalic.ttf"))
addMapping("LS", 0, 0, "LS"); addMapping("LS", 1, 0, "LS-B"); addMapping("LS", 0, 1, "LS-I"); addMapping("LS", 1, 1, "LS-BI")

HX = colors.HexColor
INK, INK2, MUTED = HX("#0b0b0b"), HX("#52514e"), HX("#898781")
GRID, AXIS, RULE = HX("#e1e0d9"), HX("#c3c2b7"), HX("#d9d8d3")
ACC, ACC_BG = HX("#2a78d6"), HX("#eef4fc")
GRAYBAR, OFFBAR = HX("#c3c2b7"), HX("#d9d8d3")
NEUTRAL_BG = HX("#f4f4f1")

W = 170 * mm  # content width (A4 minus 20 mm margins)

H1 = ParagraphStyle("h1", fontName="LS-B", fontSize=20, leading=24, textColor=INK, spaceAfter=3)
SUB = ParagraphStyle("sub", fontName="LS", fontSize=9.4, leading=12.8, textColor=INK2, spaceAfter=8)
H2 = ParagraphStyle("h2", fontName="LS-B", fontSize=13.5, leading=17, textColor=INK, spaceBefore=8, spaceAfter=4)
H3 = ParagraphStyle("h3", fontName="LS-B", fontSize=10.3, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3)
B = ParagraphStyle("b", fontName="LS", fontSize=9.1, leading=12.6, textColor=INK, spaceAfter=4.5)
SMALL = ParagraphStyle("s", parent=B, fontSize=7.6, leading=9.8, textColor=INK2, spaceAfter=3)
CAP = ParagraphStyle("cap", parent=B, fontSize=7.8, leading=10.2, textColor=INK2, spaceAfter=6)
BUL = ParagraphStyle("bul", parent=B, leftIndent=11, bulletIndent=1, spaceAfter=2.4)
BOX = ParagraphStyle("box", parent=B, fontSize=9.1, leading=12.8, spaceAfter=0)
BOXB = ParagraphStyle("boxb", parent=BOX, leftIndent=10, bulletIndent=0, spaceBefore=1.5)
TC = ParagraphStyle("tc", parent=B, fontSize=7.9, leading=10.1, spaceAfter=0)
TCS = ParagraphStyle("tcs", parent=TC, fontSize=7.3, leading=9.2)
TH = ParagraphStyle("th", parent=TC, fontName="LS-B")
THS = ParagraphStyle("ths", parent=TCS, fontName="LS-B")
SRC = ParagraphStyle("src", parent=B, fontSize=7.1, leading=9.0, textColor=INK2, spaceAfter=1.6, leftIndent=15, firstLineIndent=-15)


# ------------------------------------------------------------------ numbers from the model
def pct(x): return f"{round(x * 100):.0f}%"
def rs(x): return f"Rs {x:,.0f}"
def r10(x): return f"{round(x, -1):,.0f}"


CAFE, PT, SENS = M["cafe"], M["point"], M["sens"]
TEAM = {t["key"]: t for t in M["team"]}
CAT = {r["cat"]: r for r in M["cat_rows"]}
MINW = M["min_wage_hour"]
LTV, BE = M["ltv"], M["breakeven_25k"]


def hourly(key): return f"Rs {TEAM[key]['per_hour_first']:,.0f}"
def hourly_rep(key): return f"Rs {TEAM[key]['per_hour_repeat']:,.0f}"


def near100(x): return int(round(x / 100) * 100)


LTV_SINGLE = f"Rs {near100(min(LTV['single'])):,} to {near100(max(LTV['single'])):,}"
LTV_BASE = f"Rs {near100(min(LTV['base'])):,} to {near100(max(LTV['base'])):,}"

# ------------------------------------------------------------------ sources, numbered by first citation
SOURCES = {
    "quant": "UniWize core team, ‘Creators Hub: quantitative feasibility study’, Oct 2026 (uniwise/creators-hub/: PDF, workbook and model). "
             "Its own inputs include Socialinsider nano-creator reach, Superads’ median Meta CPM for India, F&amp;B conversion benchmarks, "
             "GST thresholds and two leakage studies.",
    "wf2": "UniWize core team, ‘UniWize: the whole workflow, stress-tested’ (Task 1, v2), 12 Oct 2026 (brainstorm/v2/UniWize_Workflow_v2.pdf). "
           "Source for Gate 1 and Gate 2, approximate DTU exam dates, team-hour budget and the entity plan.",
    "team": "UniWize team notes: Aditya Kumar’s handwritten answers (9 Oct 2026), the UniWize.pdf proposal, and the 25-video journey roadmap (photos).",
    "ig_marketplace": "exchange4media, ‘Meta expands Instagram’s Creator Marketplace to India’, 22 Feb 2024. "
                      "exchange4media.com/digital-news/meta-expands-instagrams-creator-marketplace-to-india-132695.html",
    "ig_eligibility": "Inro, ‘Instagram Creator Marketplace’ (guide), updated 20 May 2026. inro.social/blog/instagram-creator-marketplace",
    "meta_tools": "Storyboard18, ‘Meta introduces AI-powered marketing tools to help brands partner with creators’, 26 Mar 2025. "
                  "storyboard18.com/brand-marketing/meta-introduces-ai-powered-marketing-tools-to-help-brands-partner-with-creators-60395.htm",
    "famebit": "TechCrunch, ‘YouTube’s FameBit rebrands as YouTube BrandConnect, shuts down its self-service program’, 16 Jun 2020. "
               "techcrunch.com/2020/06/16/youtubes-famebit-rebrands-as-youtube-brandconnect-shuts-down-its-self-service-program",
    "frapp": "Social Samosa, ‘Agency feature: Frapp’, 30 Nov 2018. socialsamosa.com/2018/11/agency-feature-frapp-in",
    "pracify": "Outlook Business, ‘Start-up taps into gig economy and comes up trumps’ (Pracify), 4 Nov 2020. "
               "outlookbusiness.com/enterprise/big-idea/start-up-taps-into-gig-economy-and-comes-up-trumps-6077",
    "trell": "The Quint, ‘Trell continues to lose employees, creators allege overdue payments’, 28 Jun 2022. "
             "thequint.com/amp/story/tech-and-auto/tech-news/trell-continues-to-lose-employees-creators-allege-overdue-payments",
    "gcc_2022": "Inc42, ‘Good Glamm Group acquires Vidooly, Winkl; spins off a creator-focussed entity’, 5 Jan 2022. "
                "inc42.com/buzz/good-glamm-group-acquires-vidooly-winkl-spins-off-a-creator-focussed-entity-with-26-8-bn-investment/",
    "gg_selloff": "Social Samosa, ‘Good Glamm Group shuts down one-brand umbrella, begins sell-off’, 24 Jul 2025. "
                  "socialsamosa.com/industry-updates/good-glamm-group-shuts-down-one-brand-umbrella-begins-sell-off-9529857",
    "gg_nclt": "Storyboard18, ‘246 employee claims, crores in dues: inside Good Glamm’s mounting NCLT liabilities’, 13 Feb 2026. "
               "storyboard18.com/amp/how-it-works/exclusive-246-employee-claims-crores-in-dues-inside-good-glamms-mounting-nclt-liabilities-89569.htm",
    "kofluence_fin": "Inc42, ‘Kofluence: financials’ (company page), accessed Oct 2026. inc42.com/company/kofluence/financials/",
    "wishlink": "Inc42, ‘Wishlink raises $17.5 Mn to expand creator network’, 24 Feb 2026. inc42.com/buzz/wishlink-raises-17-5-mn-to-expand-creator-network",
    "unstop": "Inc42, ‘Unstop: financials’ (company page), accessed Oct 2026. inc42.com/company/unstop/financials/",
    "youthbeat": "afaqs!, ‘Sociowash Network’s YouthBeat has been awarded the youth marketing mandate for Pizza Hut’, 6 Jun 2024. "
                 "afaqs.com/news/mktg/sociowash-networks-youthbeat-has-been-awarded-the-youth-marketing-mandate-for-pizza-hut",
    "myntra": "Fashion Network, ‘Myntra StyleCast launches college ambassador programme’, 21 Jun 2022. "
              "in.fashionnetwork.com/news/Myntra-StyleCast-launches-college-ambassador-programme-to-strengthen-Gen-Z-ties,1416516.html",
    "redfm": "The Media Ant, ‘Red FM Delhi: college activation’ (rate card), accessed Oct 2026. themediaant.com/radio/red-fm-delhi/college-activation",
    "collabstr": "Collabstr, ‘Pricing’, accessed Oct 2026. collabstr.com/pricing",
    "fiverr": "Climb the Ladder, ‘What percentage does Fiverr take from sellers?’, 29 Apr 2026. climbtheladder.com/what-percentage-does-fiverr-take-from-sellers/",
    "upwork": "Blake Oliver, ‘Upwork pricing changes, June 2016’ (blakeoliver.com/blog/upwork-pricing-changes-june-216); Harvard Business School "
              "Digital Initiative, ‘Upwork: changing the way we work’ (d3.harvard.edu/platform-digit/submission/upwork-changing-the-way-we-work/).",
    "urbanco": "Free Press Journal, ‘Urban Company cuts commission to 25% from 30% after workers’ protest’, 15 Oct 2021. "
               "freepressjournal.in/business/urban-company-cuts-commission-to-25-from-30-after-workers-protest",
    "homejoy": "Scaled and Failed, ‘Issue 24: Home services’ (Homejoy). scaledandfailed.substack.com/p/issue-24-home-services",
    "ugc": "Dazzlerr, ‘The rise of UGC creators in India’, 19 Jun 2026. dazzlerr.com/rise-ugc-creators-india/",
    "rates2026": "Dazzlerr, ‘Influencer rates in India 2026’, 16 Jun 2026. dazzlerr.com/influencer-rates-india-2026/",
    "kantar_trust": "exchange4media, ‘67% of Indians trust influencer recommendations over traditional ads: Kantar’, 22 Apr 2025. "
                    "exchange4media.com/influence-zone-news/67-indians-trust-influencer-recommendations-over-traditional-ads-kantar-142821.html",
    "kantar_attention": "Storyboard18, ‘Influencer content holds 2.2x higher attention than average digital ads: Kantar’, 11 Jul 2025. "
                        "storyboard18.com/digital/influencer-content-holds-2-2-higher-attention-than-average-digital-ads-kantar-74033.htm",
    "ig_help": "Instagram Help Centre, ‘Stop an advertiser from running partnership ads from your account’. help.instagram.com/ipad-app/1159476377787773",
    "meta_geo": "BigEye, ‘Geographic targeting for Meta ads: 2026 guide’, updated 4 Oct 2026 (bigeyeagency.com/insights/geographic-targeting-for-meta-ads-guide-2026); "
                "Jon Loomer, ‘Why Meta ads reach people outside the targeted location’ (jonloomer.com/meta-ads-reach-people-outside-of-the-targeted-location/).",
    "meta_budget": "eChai Ventures, ‘Meta ads: budget to start in India’, 2026. echai.ventures/d2c/d2c-meta-ads-fundamentals/budget-to-start-india",
    "meta_sac": "Meta for Developers, ‘Special Ad Category’ (Marketing API documentation), accessed Oct 2026. "
                "developers.facebook.com/docs/marketing-api/audiences/special-ad-category",
    "kofluence_report": "Kofluence, ‘Decoding Influence 2026’ annual research report (brand and creator surveys), 2026. "
                        "kofluence.com/influencer-marketing-research-report-2025/",
    "meta_partnership": "Superfiliate Field Guide, Maurice Rahmey (former Meta sales), ‘The role of creator programs in your marketing strategy’, "
                        "citing Meta research; undated. superfiliate.com/field-guide/video/the-role-of-creator-programs-in-your-marketing-strategy-by-maurice-rahmey",
    "photo_rates": "Kamero, ‘Event photography pricing guide India’, 2 Jan 2026. kamero.ai/resources/event-photography-pricing-guide-india",
    "engifest": "Wikipedia, ‘Engifest’ (DTU’s annual cultural festival, usually in February). en.wikipedia.org/wiki/Engifest",
    "cat_fees": "Cracku, ‘Top CAT coaching institutes in Delhi’, 23 Feb 2026. cracku.in/top-cat-coaching-institutes-in-delhi/",
    "gate_fees": "Collegedunia, ‘GATE coaching institutes in Delhi NCR’, 2026. collegedunia.com/coaching/gate-institutes-in-delhi-ncr",
    "agents": "GradPilot, ‘Universities pay Indian agents: the commission loophole’, 3 Sep 2026 (US contract rates). "
              "gradpilot.com/news/universities-pay-indian-agents-commission-loophole",
    "ccpa_coaching": "MediaNama, ‘CCPA’s new guidelines to curb misleading ads in the coaching sector’, 14 Nov 2024. "
                     "medianama.com/2024/11/223-ccpa-new-guidelines-curb-misleading-ads-coaching-sect/",
    "gym_fees": "Lyfskills, ‘Best standard gyms in Delhi’, 22 May 2026. discover.lyfskills.com/gyms/delhi/city_guides/best-standard-gyms-delhi",
    "asci_health": "exchange4media, ‘ASCI updates influencer guidelines with respect to health, finance influencers’, 28 Apr 2025. "
                   "exchange4media.com/advertising-news/asci-updates-influencer-guidelines-with-respect-to-health-finance-influencers-142977.html",
    "pti_pg": "PTI via Careers360, ‘Satya Niketan building collapse: students pay heavy price’, 10 Sep 2026. "
              "news.careers360.com/satya-niketan-building-collapse-students-pg-bathroom-in-balcony-study-table-for-rs-2000-delhi-pay-heavy-price-education",
    "newslaundry_rent": "Newslaundry, ‘How Delhi’s soaring rent is eating into savings, triggering a student housing crisis’, 12 Nov 2024. "
                        "newslaundry.com/2024/11/12/how-delhis-soaring-rent-is-eating-into-savings-triggering-a-student-housing-crisis",
    "collapse": "The Quint, ‘Satya Niketan PG collapse: dead, rescued, FIR registered’, 7 Sep 2026. "
                "thequint.com/news/breaking-news/satya-niketan-pg-collapse-dead-rescued-fir-registered",
    "hitavada": "The Hitavada, ‘Box-like rooms, steep rents: Satya Niketan’s cramped PG maze’, 8 Sep 2026. "
                "thehitavada.com/Encyc/2026/9/8/box-like-rooms-steep-rents-satya-niketans-cramped-pg-maze.html",
    "stanza": "Entrackr, ‘Stanza Living turns profitable in FY25 on the back of Rs 277 Cr other income’, 7 Mar 2026. "
              "entrackr.com/fintrackr/stanza-living-turns-profitable-in-fy25-on-the-back-of-rs-277-cr-other-income-11182713",
    "jac_quota": "ALLEN, ‘Delhi state quota counselling’ (JAC Delhi seat split), accessed Oct 2026. allen.in/jee/delhi-state-quota-counselling",
    "dtu_hostels": "Careers360, ‘DTU gets 2 new hostels, accommodate 1,000 more students’, 20 Jul 2022. "
                   "news.careers360.com/dtu-gets-2-new-hostels-accommodate-1000-more-students",
    "du_hostels": "Brut India, ‘Satya Niketan collapse: the Delhi PGs students are forced to call home’, 14 Sep 2026. "
                  "brut.media/in/articles/satya-niketan-collapse-the-delhi-pgs-students-are-forced-to-call-home",
    "min_wage": "Zimyo, ‘Minimum wages in Delhi’ (unskilled Rs 18,456 a month, 1 Apr to 30 Sep 2026). zimyo.com/guides/minimum-wages/delhi",
    "razorpay": "Razorpay, ‘Pricing’ (standard 2% plus GST), accessed Oct 2026. razorpay.com/pricing/",
    "smb_churn": "BIA Advisory Services, ‘Vantage points: the SMB churn story’ (local-media churn 50 to 60% a year). bia.com/blog/vantage-points-the-smb-churn-story/",
    "justdial": "Just Dial Ltd, Q4 FY26 investor presentation, 13 Apr 2026 (NSE filing). "
                "nsearchives.nseindia.com/corporate/chintan_13042026222656_Investor_Presentation.pdf",
    "fairing": "Fairing, ‘How do you measure influencer marketing performance?’. fairing.co/resources/measurement-faqs/how-do-you-measure-influencer-marketing-performance",
    "hypeauditor": "HypeAuditor, ‘State of Instagram influencer marketing in India’, 26 Mar 2020 (early-2020 data). "
                   "blog.hypeauditor.com/state-of-instagram-influencer-marketing-in-india",
    "kofluence_market": "Storyboard18, ‘Creator earnings to rise 10-15% annually as influencer marketing heads to Rs 4,500 crore’, 23 Dec 2025. "
                        "storyboard18.com/brand-marketing/creator-earnings-to-rise-10-15-annually-as-influencer-marketing-heads-to-rs-4500-crore-86362.html",
    "dpdp": "Storyboard18, ‘Govt notifies final DPDP Rules, sets staggered rollout’, 14 Nov 2025. "
            "storyboard18.com/digital/breaking-govt-notifies-final-dpdp-rules-sets-staggered-rollout-with-key-obligations-for-data-fiduciaries-84201.htm",
    "asci_final": "Khurana &amp; Khurana, ‘Final guidelines for influencer advertising on digital media’ (ASCI), 21 Jun 2021. "
                  "khuranaandkhurana.com/2021/06/21/final-guidelines-for-influencer-advertising-on-digital-media/",
    "ccpa_endorse": "Business Today, ‘Influencers take note: Centre issues new social media regulations with fines up to Rs 50 lakh’, 21 Jan 2023. "
                    "businesstoday.in/technology/news/story/influencers-take-note-centre-issues-new-social-media-regulations-with-fines-up-to-rs-50-lakh-366984-2023-01-21",
    "gaming_act": "Drishti IAS, ‘Promotion and Regulation of Online Gaming Act, 2025’, Sep 2025. "
                  "drishtiias.com/daily-updates/daily-news-analysis/promotion-and-regulation-of-online-gaming-act,-2025/print_manually",
    "sebi": "MediaNama, ‘SEBI further restricts regulated entities from associating with finfluencers’, 1 Feb 2025. "
            "medianama.com/2025/02/223-sebi-regulated-entities-restriction-finfluencers/",
    "tds194r": "ClearTax, ‘TDS on social media influencers under Section 194R’. cleartax.in/s/influencer-tax-tds-on-social-media-influencers-under-section-194r-explained",
    "company_cost": "Patron Accounting, ‘Private limited company registration cost breakdown’, 2 Apr 2026. "
                    "patronaccounting.com/blog/private-limited-company-registration-cost-breakdown-government-fees",
    "du_calendar": "Careers360, ‘Delhi University academic calendar 2026-27’, 2026. "
                   "news.careers360.com/delhi-university-academic-calendar-2026-27-out-ug-pg-courses-classes-from-july-28-students-vacations-semester-1-to-8-exam-schedule",
    "diwali": "SmartPuja, ‘Diwali 2026 date’ (Sunday 8 November 2026). smartpuja.com/blog/diwali-2026-date-lakshmi-puja-muhurat-vidhi/",
}
_order = []


def c(*keys):
    """Citation marker; numbers are assigned in order of first use, so they follow the document."""
    nums = []
    for k in keys:
        if k not in SOURCES:
            raise KeyError(k)
        if k not in _order:
            _order.append(k)
        nums.append(_order.index(k) + 1)
    return "[" + ", ".join(str(n) for n in sorted(set(nums))) + "]"


# ------------------------------------------------------------------ layout helpers
def P(t, st=B): return Paragraph(t, st)
def bullets(items, st=BUL): return [Paragraph(i, st, bulletText="•") for i in items]
def numbered(items, st=BUL): return [Paragraph(i, st, bulletText=f"{n}.") for n, i in enumerate(items, 1)]
def section(title, need=45): return [CondPageBreak(need * mm), P(title, H2)]


def table(rows, widths, small=False, head=True, bold_first_col=False):
    tc, th = (TCS, THS) if small else (TC, TH)
    data = []
    for i, r in enumerate(rows):
        row = []
        for j, cell in enumerate(r):
            if isinstance(cell, (Paragraph, Drawing, Table)):
                row.append(cell)
            else:
                st = th if (head and i == 0) or (bold_first_col and j == 0) else tc
                row.append(Paragraph(str(cell), st))
        data.append(row)
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if head else 0)
    style = [("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE),
             ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
             ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    if head:
        style.append(("LINEBELOW", (0, 0), (-1, 0), 0.8, INK))
    t.setStyle(TableStyle(style))
    return t


def callout(content, bg=ACC_BG, bar=ACC):
    cells = content if isinstance(content, list) else [Paragraph(content, BOX)]
    t = Table([[cells]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 5.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def rulebox(title, items):
    """Neutral box for rules and checklists (no status colours)."""
    content = [Paragraph(f"<b>{title}</b>", BOX)] + [Paragraph(i, BOXB, bulletText="•") for i in items]
    return callout(content, bg=NEUTRAL_BG, bar=MUTED)


def footer(cv, d):
    cv.saveState()
    cv.setFont("LS", 7.2); cv.setFillColor(INK2)
    cv.drawString(20 * mm, 10 * mm, "UniWize | Creator Hub launch plan, v2 (Task 4 retry) | 12 October 2026")
    cv.drawRightString(190 * mm, 10 * mm, f"Page {d.page}")
    cv.setStrokeColor(RULE); cv.setLineWidth(0.4); cv.line(20 * mm, 13.5 * mm, 190 * mm, 13.5 * mm)
    cv.restoreState()


# ------------------------------------------------------------------ charts (reportlab graphics, dataviz rules:
# one hue plus gray, hairline solid grid, square baseline end with a small rounded data end, text in ink only)
def hbar(rows, vmax, ticks, tick_fmt, label_w=200, right_pad=96, row_h=23, bar_h=11, ref=None):
    """rows: (label lines, value, highlighted?, value text). ref: (value, label) for a reference line."""
    axis_h = 14
    top = 8 + (13 if ref else 0)
    h = top + len(rows) * row_h + axis_h
    d = Drawing(W, h)
    x0, x1 = label_w, W - right_pad
    X = lambda v: x0 + (x1 - x0) * v / vmax
    y_top = h - top
    for t in ticks:
        d.add(Line(X(t), axis_h, X(t), y_top, strokeColor=GRID, strokeWidth=0.5))
        d.add(String(X(t), axis_h - 9, tick_fmt(t), fontName="LS", fontSize=6.8, fillColor=MUTED, textAnchor="middle"))
    if ref:
        rv, rl = ref
        d.add(Line(X(rv), axis_h, X(rv), y_top + 4, strokeColor=INK2, strokeWidth=0.8))
        d.add(String(X(rv) + 3, y_top + 5, rl, fontName="LS", fontSize=7, fillColor=INK2))
    for i, (lab, v, hi, vt) in enumerate(rows):
        yc = y_top - (i + 0.5) * row_h
        y = yc - bar_h / 2
        col = ACC if hi else GRAYBAR
        w = max(X(v) - x0, 0.6)
        r = min(3, w / 2)
        d.add(Rect(x0, y, w, bar_h, rx=r, ry=r, fillColor=col, strokeColor=None, strokeWidth=0))
        d.add(Rect(x0, y, min(w, 4), bar_h, fillColor=col, strokeColor=None, strokeWidth=0))
        lines = lab if isinstance(lab, (list, tuple)) else [lab]
        lh = 8.8
        ys = yc + (len(lines) - 1) * lh / 2 - 2.6
        for k, ln in enumerate(lines):
            d.add(String(x0 - 6, ys - k * lh, ln, fontName="LS", fontSize=7.4, fillColor=INK2, textAnchor="end"))
        lx = X(v) + 5 if not ref or X(v) + 5 > X(ref[0]) + 2 else X(ref[0]) + 4
        d.add(String(lx, yc - 2.7, vt, fontName="LS-B", fontSize=7.6, fillColor=INK))
    d.add(Line(x0, axis_h, x0, y_top, strokeColor=AXIS, strokeWidth=0.8))
    return d


def gantt(phases, start, end, markers, label_w=152, row_h=14.5, bar_h=8.5):
    """phases: (label, first day, last day, active?). markers: (day, label)."""
    top, bottom = 20, 14
    h = top + len(phases) * row_h + bottom
    d = Drawing(W, h)
    x0, x1 = label_w, W - 6
    span = (end - start).days
    X = lambda day: x0 + (x1 - x0) * (day - start).days / span
    y_top = h - top
    m = dt.date(start.year, start.month, 1)
    while m <= end:
        nm = dt.date(m.year + m.month // 12, m.month % 12 + 1, 1)
        if m >= start:
            d.add(Line(X(m), bottom, X(m), y_top, strokeColor=GRID, strokeWidth=0.5))
        a, b = max(m, start), min(nm, end)
        if (b - a).days > 8:
            lab = m.strftime("%b %Y") if m.month in (1, 10) else m.strftime("%b")
            d.add(String(X(a + (b - a) / 2), bottom - 9, lab, fontName="LS", fontSize=6.8, fillColor=MUTED, textAnchor="middle"))
        m = nm
    for day, lab in markers:
        d.add(Line(X(day), bottom, X(day), y_top + 3, strokeColor=INK2, strokeWidth=0.7))
        d.add(String(X(day), y_top + 6, lab, fontName="LS", fontSize=6.8, fillColor=INK2, textAnchor="middle"))
    for i, (lab, a, b, active) in enumerate(phases):
        yc = y_top - (i + 0.5) * row_h
        w = max(X(b + dt.timedelta(days=1)) - X(a), 2.5)
        d.add(Rect(X(a), yc - bar_h / 2, w, bar_h, rx=2, ry=2, fillColor=ACC if active else OFFBAR, strokeColor=None, strokeWidth=0))
        d.add(String(x0 - 6, yc - 2.6, lab, fontName="LS", fontSize=7.3, fillColor=INK2, textAnchor="end"))
    d.add(Line(x0, bottom, x1, bottom, strokeColor=AXIS, strokeWidth=0.8))
    return d


# ================================================================== the document
s = []

# ---------- title and one-page answer
s += [P("Creator Hub: how we start it (v2)", H1),
      P("Task 4, second version: pillars, workflow, creator onboarding, approach and execution, checked against what Indian creator "
        "platforms, agencies and campus marketers actually charge, earn and die of, plus new numbers on top of the Creators Hub "
        "quantitative study. Numbers in brackets point to the source list at the end; ASSUMPTION marks our own estimates, which the "
        "pilot replaces. Version 1 (brainstorm/Creator_Hub_Launch_Plan.pdf) still stands wherever this document does not revise it. "
        "Prepared for the core team, 12 October 2026.", SUB),
      P("1. The answer on one page", H2),
      P(f"Creator Hub should start as a <b>managed campus content desk</b>, not a marketplace app. Our own maths already showed the "
        f"obvious product, a Rs 1,500 reel for a cafe, pays off for the cafe only {pct(CAFE['organic_1500']['p'])} of the time {c('quant')}. "
        f"This version adds a second problem: it also pays our team about {hourly('single')} an hour, below Delhi’s minimum wage of about "
        f"Rs {MINW:,.0f} {c('min_wage')}. Five moves fix both:")]
s += numbered([
    f"<b>Lead with the Creative Desk.</b> Societies and fest teams already pay for photographers, editors and reels, and judge us on "
    f"delivery, not on ROI. Finding creators is already free: Instagram’s Creator Marketplace launched in India in February 2024 "
    f"{c('ig_marketplace')}. When YouTube closed FameBit’s self-serve side, it carried only 4% of creator payouts {c('famebit')}. "
    f"Clients pay for the work around the post.",
    f"<b>Sell outcomes to high-ticket local clients: a Rs 2,000 minimum base, an optional boost at cost, and a success fee per verified "
    f"sign-up.</b> A cafe needs about {CAT['Cafe / food stall']['cust_needed_2500']:.0f} new customers to repay a Rs 2,500 campaign; a "
    f"coaching centre needs a fifth of one enrolment. At DTU, coaching and test prep come first. PGs are mainly a North Campus play in "
    f"July and August, and only with the visit checklist in section 7.",
    f"<b>Pay creators for content and trust; buy reach from Meta at cost.</b> In our model, the same Rs 1,500 split into a Rs 1,000 "
    f"creator fee and a Rs 500 targeted boost lifts a cafe’s chance of breaking even from {pct(CAFE['organic_1500']['p'])} to "
    f"{pct(CAFE['ads_1000_500']['p'])}. That rests on assumptions about how strangers respond, so it is the first thing the pilot "
    f"tests (section 3).",
    f"<b>Run Campus Formats on a UniWize page.</b> A recurring series such as ‘Eats under Rs 150’ sells five Rs 700 cafe slots per reel. "
    f"Each cafe breaks even {pct(CAFE['guide_slot_700']['p'])} of the time, and the audience belongs to UniWize, which makes "
    f"going around us pointless. This is Aditya’s food-bundle idea, made to pay {c('team')}.",
    f"<b>Price brand work as Campus Programs from Rs 25,000.</b> Red FM sells one college activation at Rs 22,000 {c('redfm')}, "
    f"and YouthBeat runs 500-student programmes for Pizza Hut {c('youthbeat')}. Version 1’s Rs 10,000 package undersold the network.",
])
s += [Spacer(1, 3),
      callout("<b>Execution in one paragraph.</b> Set up 13 to 18 October. Sign 20 Founding Creators and book the first Desk jobs by 31 October. "
              "Run a small tracked sprint from 26 October to 20 November, pausing for Diwali, to score four 30-day tests (section 13). Feed "
              "the results into Gate 1 on 27 November, the checkpoint in the workflow v2 plan. Don’t sell during exams. Pre-sell January "
              "over the break, run the main pilot of 15 to 20 campaigns from 4 January to 28 February, and decide go, adjust or stop at "
              f"Gate 2 on 28 February {c('wf2')}.")]

# ---------- what changed and key numbers
s += [PageBreak(), P("What changes from version 1", H2)]
s.append(table([
    ["Topic", "Version 1 said", "Version 2 says", "Why"],
    ["Price", "Rs 1,500 reel, UniWize keeps 20%", "Rs 2,000 minimum; boost passed through at cost; success fee on sign-ups",
     f"The Rs 1,500 reel pays our team {hourly('single')} an hour (section 6)"],
    ["Cafes", "Rs 600 to 800 per reel", "Only through shared food-guide slots at Rs 700",
     f"Break-even chance rises from {pct(CAFE['organic_1500']['p'])} to {pct(CAFE['guide_slot_700']['p'])}"],
    ["Reach", "Organic only", "Optional boost through partnership ads, tested A/B", "Campus reach costs about 10x Meta’s (section 3)"],
    ["Pillars", "Local Campaigns, Creative Services, Content Engine, Brand Packages",
     "Creative Desk first; Campaigns; new Campus Formats; Campus Programs; Studio as engine", "Lead with existing demand; own the channel"],
    ["PGs", "A priority near DTU", "North Campus first, July to August peak, checklist, never ‘safe’",
     "DTU’s Delhi quota; the September 2026 collapse"],
    ["Timeline", "Pilot 1 to 21 Nov, decide 1 to 7 Dec", "Sprint and 30-day tests in Oct to Nov; main pilot Jan to Feb; decide at Gate 2",
     "Diwali 8 Nov; exams from about 1 Dec"],
    ["Brand work", "Rs 10,000 for 5 creators", "Campus Program from Rs 25,000", "Market rate for campus programmes"],
    ["Rules", "One line on labels", "Full rules table and an exclusions list (section 10)", "Fines up to Rs 50 lakh; new coaching rules"],
    ["Leakage", "Clause, discounts", "Sliding fee, owned channel, measured at day 30", "Upwork’s and Homejoy’s lessons"],
    ["Proof", "Go/no-go thresholds", "Go/adjust/stop bands, four 30-day tests, pre-mortem", "Decide early, on numbers"],
], [20, 40, 58, 52], small=True))
s += [Spacer(1, 6), P("Key numbers this plan stands on", H3)]
s.append(table([
    ["Number", "Value", "So"],
    ["Cafe breaks even on a solo Rs 1,500 reel", f"{pct(CAFE['organic_1500']['p'])} of the time {c('quant')}", "Don’t sell solo cafe reels"],
    ["Same Rs 1,500 as creator Rs 1,000 + Rs 500 boost", f"{pct(CAFE['ads_1000_500']['p'])} (ASSUMPTION-heavy)", "Test boosts in the first sprint"],
    ["One Rs 700 slot in a 5-cafe food-guide reel", f"{pct(CAFE['guide_slot_700']['p'])}", "How we serve cafes"],
    ["UniWize per team-hour, Rs 1,500 single reel", f"{hourly('single')} (repeat job {hourly_rep('single')})", "Below minimum wage: drop it"],
    ["UniWize per team-hour, Rs 2,000 base campaign", f"{hourly('base')} (repeat job {hourly_rep('base')})", "Minimum order Rs 2,000"],
    ["New customers needed to repay Rs 2,500", f"Cafe {CAT['Cafe / food stall']['cust_needed_2500']:.1f}; gym {CAT['Gym member (3 months)']['cust_needed_2500']:.1f}; "
     f"coaching {CAT['Coaching enrolment (CAT/GATE)']['cust_needed_2500']:.2f}", "Lead with high-ticket clients"],
    ["Cost per 1,000 local views: campus reel vs boost", f"About Rs {r10(PT['cpm1000_local_organic'])} vs about Rs {r10(PT['cpm1000_local_boost'])} (ASSUMPTION)",
     "Creators for trust, Meta for reach"],
    ["Self-serve share of FameBit payouts before it closed", f"4% {c('famebit')}", "Managed service first"],
], [70, 52, 48], small=True))

# ---------- 2. market
s += section("2. What the market already tells us")
s.append(P("Before building anything we checked who has tried this in India and abroad, what they charge, and what killed them."))
s.append(table([
    ["Player", "What they did", "What happened", "Lesson for us"],
    ["Instagram Creator Marketplace (Meta)",
     f"Free creator search for brands; in India since Feb 2024 {c('ig_marketplace')}. Creators must be 18+ with a professional account; "
     f"payment happens off-platform {c('ig_eligibility')}",
     f"Mar 2025: AI creator recommendations and partnership-ad tools added {c('meta_tools')}",
     "A creator directory is worth nothing alone. Sell what Meta leaves out: briefs, payment, tracking, local trust"],
    ["YouTube FameBit", "Self-serve marketplace where creators pitched brands",
     f"Closed in 2020: self-serve was 4% of payouts; creators earned 30x more on managed deals {c('famebit')}",
     "Managed service beats self-serve at small scale"],
    ["Frapp (Mumbai)", "Student app where brands post ‘missions’: content, ambassadors, sampling",
     f"Found a product alone wasn’t enough; built a full team to deliver and own results {c('frapp')}", "Same lesson, in India, with students"],
    ["Pracify", "Student gig platform started by the founder of the DU Express page",
     f"Platform fees of 15 to 50% in its beta {c('pracify')}", "Clients accept a real fee when we do the work"],
    ["Trell", "Paid creators for branded short videos",
     f"In 2022 creators said they had gone unpaid for six to seven months; Trell denied it {c('trell')}", "Paying on time wins creators"],
    ["Good Creator Co (Good Glamm Group)", f"Rs 200 crore creator arm with 250,000+ creators (Plixxo, Winkl) {c('gcc_2022')}",
     f"Group, once valued at $1.26 billion, began selling brands one by one in Jul 2025 {c('gg_selloff')}; 246 employee claims at NCLT {c('gg_nclt')}",
     "A big creator database is not a business. Stay lean"],
    ["Kofluence", "Influencer platform and agency", f"FY25 revenue Rs 52.5 crore, loss Rs 5.0 crore {c('kofluence_fin')}",
     "Even scaled players run thin. Margin comes from service and repeat clients"],
    ["Wishlink", "Creators earn a share of brand commission on sales from their links",
     f"About 40,000 monthly active creators; raised $17.5 million in Feb 2026 {c('wishlink')}", "Pay-for-results is normal; success fees won’t surprise"],
    ["Unstop", "Campus competitions and hiring platform", f"FY25 revenue Rs 33.1 crore, loss Rs 12.8 crore {c('unstop')}",
     "Campus platforms are costly to run. Earn before we build"],
    ["Campus agencies and media",
     f"YouthBeat: Pizza Hut’s 500-student programme in 8 cities {c('youthbeat')}. Myntra StyleCast: about 500 college micro-creators {c('myntra')}",
     f"Red FM sells one college activation at Rs 22,000 {c('redfm')}", "Rs 25,000 for a multi-creator programme is a normal ticket"],
    ["Marketplace fees",
     f"Collabstr: 10% from brands plus 15% from creators {c('collabstr')}. Fiverr: 20% plus 5.5% {c('fiverr')}. Upwork: 20%, falling to 5% as billings with a client grow {c('upwork')}",
     f"Urban Company cut its top commission from 30% to 25% after worker protests {c('urbanco')}",
     "About 25% all-in is normal; suppliers revolt when it feels unfair. Show creators their full quote"],
    ["Homejoy (US home cleaning)", "Booked cleaners through an app",
     f"Shut in 2015; clients rebooked trusted cleaners directly and nothing made them stay {c('homejoy')}", "Repeat local services leak. Design for it (section 9)"],
], [26, 52, 50, 42], small=True))
s += [Spacer(1, 4), KeepTogether([P("Five lessons", H3)] + numbered([
    "<b>Don’t build a directory or an app first.</b> Discovery is free. Sell managed, delivered work.",
    "<b>Creators have been burned.</b> Paying within 48 hours of approval is how we get the best ones.",
    "<b>Results-based pay is spreading.</b> Build success fees in from day one.",
    "<b>Brands already pay Rs 20,000 and more for campus programmes.</b> Don’t undersell the network.",
    "<b>Leakage and fee anger kill marketplaces.</b> Keep the fee fair and visible, and give clients reasons to stay.",
]))]

# ---------- 3. first principles
s += section("3. First principles: what a client actually buys")
s.append(P("Strip a campus campaign down and a client is buying four things. Each has a market price, and student creators are the "
           "cheapest source of only one of them."))
s.append(table([
    ["Part", "What it is", "Market price", "Cheapest source"],
    ["Content", "A reel, photo or edit that looks native, not like an ad",
     f"UGC video Rs 2,500 to 5,500 {c('ugc')}; nano-creator reel Rs 500 to 5,000 {c('rates2026')}", "Student creators"],
    ["Local reach", "Students within about 2 km of the business",
     f"Campus reel: about Rs {r10(PT['cpm1000_local_organic'])} per 1,000 local views. Meta: about Rs {PT['meta_cpm']:.0f} per 1,000 "
     f"impressions nationally {c('quant')}; about Rs {r10(PT['cpm1000_local_boost'])} per 1,000 local people with a 1-mile pin (ASSUMPTION)",
     "Meta, by about 10x"],
    ["Trust", "A face students know, vouching for it",
     f"67% of Indians trust influencer recommendations over ads {c('kantar_trust')}; influencer ads hold 1.4x the viewing time in India {c('kantar_attention')}",
     "Campus creators: our real edge"],
    ["Service", "Brief, quality check, tracking, payment protection, report",
     f"About 25% all-in on marketplaces {c('collabstr', 'fiverr', 'upwork')}", "UniWize"],
], [20, 44, 74, 32], small=True))
s += [Spacer(1, 5),
      callout("So the product is: <b>pay creators for content and trust, buy reach from Meta at cost, and charge for the service.</b> "
              "We call the reach part <b>Creator Ads</b>."),
      P("How Creator Ads work", H3)]
s += numbered([
    "The creator posts the reel as an Instagram Collab post with the client (or with UniWize’s page for Campus Formats), with the paid-partnership label on.",
    f"The creator gives the client’s or UniWize’s ad account permission to run it as a partnership ad. The creator can take that permission back at any time {c('ig_help')}.",
    f"UniWize runs the boost: Reels placement, a pin with a 1-mile (about 1.6 km) radius, Meta’s smallest {c('meta_geo')}, ages 18 to 24, "
    f"Rs 500 to 1,000 over 5 to 7 days. Meta’s minimum is about $1 a day {c('meta_budget')}.",
    f"Location is a preference, not a fence: Meta lets some reach spill past the radius {c('meta_geo')}. So we judge boosts by redemptions, never by reach.",
    "The client pays the ad spend at cost, shown as its own invoice line. UniWize adds no margin on it.",
])
s += [P("What it does to a cafe’s odds", H3),
      P(f"We re-ran the quant study’s cafe model with the same inputs and 200,000 simulated campaigns, then spent the same money differently. "
        f"An organic reel needs {PT['be_visit_organic'] * 100:.1f}% of its local viewers to visit. A boost needs only about "
        f"{PT['be_visit_boost'] * 100:.2f}% of the local people it reaches, but they don’t know the creator. A boost pays for itself if strangers act "
        f"at more than about a sixth of a follower’s rate (at our most likely inputs). The pilot’s A/B pairs measure exactly that.")]
fig1 = hbar([
    (["Organic reel at Rs 1,500", "(v1 product)"], CAFE["organic_1500"]["p"] * 100, False, pct(CAFE["organic_1500"]["p"])),
    (["Organic reel at Rs 800", "(v1’s cafe price)"], CAFE["organic_800"]["p"] * 100, False, pct(CAFE["organic_800"]["p"])),
    (["Rs 2,000 base + Rs 500 boost", "(built for high-ticket clients)"], CAFE["base_2000_500"]["p"] * 100, False, pct(CAFE["base_2000_500"]["p"])),
    (["Same Rs 1,500 as creator Rs 1,000", "+ Rs 500 boost (Creator Ads)"], CAFE["ads_1000_500"]["p"] * 100, True, pct(CAFE["ads_1000_500"]["p"])),
    (["Rs 700 slot in a 5-cafe", "food-guide reel"], CAFE["guide_slot_700"]["p"] * 100, True, pct(CAFE["guide_slot_700"]["p"])),
], 100, [0, 25, 50, 75, 100], lambda t: f"{t}%")
s += [KeepTogether([fig1, Spacer(1, 3),
      P(f"Figure 1. Chance a cafe at least breaks even on what it pays (UniWize model, 200,000 runs; organic inputs as in the quant study "
        f"{c('quant')}). Blue marks what v2 recommends for cafes. Boost inputs are ASSUMPTIONS: local CPM Rs 150 to 400, 60 to 95% of boosted "
        f"reach local, strangers act at 5 to 40% of a follower’s rate. Across that last range the {pct(CAFE['ads_1000_500']['p'])} moves "
        f"between {pct(SENS['trust_factor'][0])} and {pct(SENS['trust_factor'][1])}; across the CPM range, between {pct(SENS['local_cpm'][0])} "
        f"and {pct(SENS['local_cpm'][1])}.", CAP)])]

s.append(P(f"Meta’s strict housing-ad targeting limits are mandatory only for the US, Canada and Europe {c('meta_sac')}, so a PG boost in "
           f"Delhi can still use a small radius. Supporting evidence, none of it campus-specific: 76.6% of brands in Kofluence’s survey have run "
           f"partnership ads {c('kofluence_report')}; a former Meta adviser cites Meta research showing 19% lower cost per acquisition and 53% "
           f"higher click-through for partnership ads (undated) {c('meta_partnership')}; Snitch reported 53% higher return on ad spend {c('meta_tools')}."))

# ---------- 4. who we sell to
s += section("4. Who we sell to first")
s.append(P("Rank buyers by what one new customer is worth to them. A typical campaign costs the client Rs 2,500 (the Rs 2,000 base plus a Rs 500 boost). "
           "Client margins and stay lengths are ASSUMPTIONS; ticket sizes are sourced in the next table."))
s.append(table([
    ["Category", "Client profit per new customer (low / likely / high)", "Customers to repay a Rs 2,500 campaign", "Campaigns one customer pays for"],
] + [[r["cat"], f"Rs {r['lo']:,.0f} / {r['mid']:,.0f} / {r['hi']:,.0f}", f"{r['cust_needed_2500']:.2f}" if r['cust_needed_2500'] < 1 else f"{r['cust_needed_2500']:.1f}",
      f"{r['campaigns_paid_by_one']:.1f}"] for r in M["cat_rows"]], [52, 58, 34, 26], small=True))
s += [Spacer(1, 4),
      P("<b>The first customer and the way in.</b> Our first paying customer is a fest or society team two to three weeks before an event: they "
        "need photos, edits and reels, have a budget, and judge us on delivery. The Creative Desk is the way in. It brings cash, creators "
        "and case studies while campaigns prove themselves. The first high-ticket local customer at DTU is a coaching or test-prep centre "
        "before a new batch starts."),
      table([
          ["Segment", "Why they pay", "Evidence", "Best months", "Main risk", "Verdict"],
          ["Societies, fest teams, event organisers", "Photos, edits, posters and reels on a deadline",
           f"College event photography Rs 10,000 to 30,000; Delhi 30 to 50% higher {c('photo_rates')}",
           f"Fest season (Engifest is in February {c('engifest')}); Aug to Oct", "Small budgets, late payment", "<b>Start now</b> (Creative Desk)"],
          ["Coaching, test prep, study-abroad advisers", "One enrolment is worth Rs 7,500 to 25,000 in profit (ASSUMPTION margins)",
           f"CAT courses Rs 20,000 to 60,000 {c('cat_fees')}; GATE Rs 24,000 to 42,000 {c('gate_fees')}; some US universities pay agents 10 to 25% of first-year tuition {c('agents')}",
           "Before new batches (ASSUMPTION)", f"Coaching ad rules: no rank, selection or placement claims {c('ccpa_coaching')}", "<b>DTU’s first high-ticket client</b>"],
          ["Gyms", "A 3-month member is worth about Rs 2,100 in profit (model)", f"Delhi gyms charge Rs 500 to 2,000 a month {c('gym_fees')}",
           "January; July to August (ASSUMPTION)", f"No technical health advice {c('asci_health')}", "<b>Main pilot, January</b>"],
          ["PGs and co-living", f"A tenant pays Rs 6,000 to 15,000+ a month {c('pti_pg', 'newslaundry_rent', 'hitavada')}",
           f"Brokers charge about 21 days’ rent {c('newslaundry_rent')}; some take Rs 10,000 to 12,000 advances and vanish {c('pti_pg')}",
           "July to August intake (ASSUMPTION)", f"Safety: the Satya Niketan PG collapse on 6 Sep 2026 killed seven {c('collapse')}",
           "<b>North Campus from January; peak Jul to Aug 2027</b>"],
          ["Cafes and food stalls", "Footfall; low ticket", f"A solo reel breaks even {pct(CAFE['organic_1500']['p'])} of the time {c('quant')}",
           "Any term week; before Diwali", "Too small to repay a campaign alone", "<b>Food-guide slots only</b>"],
          ["Student brands, organised co-living", "Reach across colleges",
           f"Stanza Living FY25 revenue Rs 545.5 crore {c('stanza')}; 76.6% of brands have run partnership ads {c('kofluence_report')}",
           "Admissions (Jul to Sep), fest season", "Need DTU proof and a DU creator pool", "<b>Pitch 10 in Jan to Feb</b>"],
      ], [24, 27, 45, 24, 28, 22], small=True),
      Spacer(1, 4),
      P(f"<b>Why PGs are not DTU’s first wedge.</b> 85% of DTU’s B.Tech seats go to Delhi-schooled students {c('jac_quota')}, many of whom live "
        f"at home, and DTU has 2,710 hostel places {c('dtu_hostels')}. Delhi University has over 2.5 lakh regular students and about 9,000 "
        f"hostel beds {c('du_hostels')}, so North Campus is the bigger PG market (ASSUMPTION on relative size). The September collapse "
        f"was in Satya Niketan, near South Campus {c('collapse', 'hitavada')}: any PG work must look like help, never like hype."),
      rulebox("What we never promote", [
          f"Real-money online games or betting: banned, and advertising them can mean up to 2 years in prison and a Rs 50 lakh fine {c('gaming_act')}.",
          f"Stock tips, trading calls or return claims {c('sebi')}; technical health or finance advice from creators without declared qualifications {c('asci_health')}.",
          f"Coaching ads with ranks, selection or placement claims, or toppers used without written consent given after the result {c('ccpa_coaching')}.",
          "Alcohol, tobacco and vapes, including surrogate ads (our rule); dating and loan apps (our rule).",
          "PGs that fail the visit checklist (section 7), and anything a creator would not recommend to a friend: creators can refuse any brand.",
      ])]

# ---------- 5. pillars
s += section("5. The pillars, rebuilt", 70)
s.append(P("Four pillars face customers. One engine and one foundation sit underneath. The order is the launch order."))
s.append(table([
    ["Pillar", "What we sell", "Who buys", "Starts", "In v1"],
    ["<b>1. Creative Desk</b>", "Photographers, editors, designers, hosts and reel teams at a fixed quote; the Fest Content Squad bundle",
     "Societies, fest teams, event organisers, student startups", "Now (October)", "B, now first"],
    ["<b>2. Campus Campaigns</b>", "1 to 3 creator reels or stories with a tracked offer, an optional boost, and a success fee on verified sign-ups",
     "Coaching, gyms, PGs, driving schools, local services", "Sprint 1; main pilot in January", "A, upgraded"],
    ["<b>3. Campus Formats</b>", "Recurring UniWize series co-posted with creators: ‘Eats under Rs 150’, PG walkthrough, Gym check. Sold as slots; "
     "at most 1 in 3 posts sponsored (ASSUMPTION) so the page stays worth following", "Cafes, PGs, gyms", "First food guide in Sprint 1", "New"],
    ["<b>4. Campus Programs</b>", "5 or more creators across 2 to 3 colleges, one tracked offer, one report; from Rs 25,000",
     "Student brands, co-living chains, apps", "Pitch January to February", "D, re-priced"],
    ["<b>Engine: UniWize Studio</b>", "Creators make UniWize’s own content (Task 3). It doubles as the paid trial for new creators and the lab for new formats",
     "UniWize", "Day one", "C"],
    ["<b>Foundation: trust, tracking, rules</b>", "Screening, codes and reports, payment protection, labels, exclusions, PG checklist",
     "Built into every job", "Day one", "Widened"],
], [30, 66, 34, 22, 18], small=True))
s += [Spacer(1, 4), P("How they feed each other", H3)]
s += bullets([
    "The <b>Desk</b> brings early cash and puts creators to work on low-risk jobs, which builds their portfolios and our list of reliable people.",
    "The <b>Studio</b> trains and tests creators on UniWize’s own content, so a client never gets an untested creator.",
    "<b>Formats</b> build an audience UniWize owns, so cafes and PGs buy from our series instead of DMing a creator.",
    "<b>Campaigns</b> earn from high-ticket locals and produce the tracked case studies that <b>Programs</b> need to sell to brands.",
])
s.append(P(f"Credit where due {c('team')}: Aditya’s idea to bundle college influencers for campus food places becomes the food guide. His ‘all in one "
           f"in a single deal’ for fest societies becomes the Fest Content Squad. His list of known photographers, dancers, editors and coders is "
           f"where Founding Creators start. The team proposal’s in-house content team and form-plus-trial onboarding become the Studio."))

# ---------- 6. rate card
s += section("6. Rate card and the economics behind it", 45)
s += bullets([
    "<b>Creators see their full quote.</b> UniWize’s fee is a visible line, never a hidden cut.",
    f"<b>Minimum campaign order Rs 2,000, with Rs 800 of it to UniWize.</b> A Rs 1,500 reel at 20% pays our team less than minimum wage {c('min_wage')}.",
    "<b>Ad spend passes through at cost</b>, shown separately. <b>Success fees are charged only on sign-ups we can verify.</b>",
])
s.append(table([
    ["Product", "Client pays", "Creator gets", "UniWize keeps", "Notes"],
    ["Creative Desk job", "Creator’s quote + 15 to 20%", "100% of quote", "15 to 20%", "Fee falls to 12% after Rs 20,000 billed with a client"],
    ["Fest Content Squad", "Rs 12,000 to 15,000", "About 82%", "About Rs 2,200 to 2,700", "Photographer, editor, 2 reel makers, backup on call"],
    ["Campus Campaign (base)", "Creator’s band rate + Rs 800; at least Rs 2,000", "Rs 1,200 (Verified)", "Rs 800", "Rs 500 from a client’s third booking"],
    ["Boost (optional)", "Rs 500 to 1,000 of ad spend", "Nothing", "Nothing", "Passed through at cost"],
    ["Success fee", "PG Rs 1,500 per tenant; coaching Rs 2,000 per enrolment; gym Rs 400 per member", "30%", "70%",
     "Only on codes, QR scans or register entries we can check"],
    ["Food-guide slot", "Rs 700 per cafe, 5 cafes per reel", "Rs 1,800 per reel", "About Rs 1,000 per reel", "Rs 700 of each reel’s Rs 3,500 buys the boost"],
    ["PG walkthrough", "Rs 2,500 + Rs 1,500 per tenant", "Rs 1,200 + 30% of fees", "Rs 1,300 + 70% of fees", "Only PGs that pass the checklist"],
    ["Campus Program (starter)", "Rs 25,000", "Rs 17,500 (5 x Rs 3,500)", "Rs 7,500", "5 creators, 2 to 3 colleges, one report"],
    ["Founding-client offer", "Base Rs 1,000 for the first 5 high-ticket clients; success fee as normal", "Rs 1,000", "Nothing on the base",
     "Buys case studies; ends 30 November"],
], [27, 42, 26, 25, 50], small=True))
s += [Spacer(1, 4), P("Price anchors", H3)]
s += bullets([
    f"A PG broker charges about 21 days’ rent {c('newslaundry_rent')}: roughly Rs 5,500 to 9,000 on an Rs 8,000 to 13,000 room. Our Rs 1,500 per tenant is a fraction of that.",
    f"Local businesses already pay for visibility: Justdial had 631,530 active paid campaigns at the end of March 2026 and Rs 307 crore of revenue that quarter "
    f"{c('justdial')}, roughly Rs 1,600 a month per campaign by our own rough division.",
    f"Brands pay Rs 22,000 for one college activation {c('redfm')} and Rs 5,000 to 25,000 for one micro-creator reel {c('rates2026')}; UGC videos cost Rs 2,500 to 5,500 {c('ugc')}.",
])
order = ["single", "base", "guide", "base_pg", "squad", "program"]
labels = {"single": ["Single Rs 1,500 reel at 20%", "(v1 product)"], "base": ["Campus Campaign, Rs 2,000 base"],
          "guide": ["Food-guide reel, 5 x Rs 700"], "base_pg": ["Campaign + 1 PG tenant", "(Rs 1,500 success fee)"],
          "squad": ["Fest Content Squad, Rs 12,000"], "program": ["Campus Program, Rs 25,000"]}
fig2 = hbar([(labels[k], TEAM[k]["per_hour_first"], k != "single",
              f"Rs {TEAM[k]['per_hour_first']:,.0f}  (repeat Rs {TEAM[k]['per_hour_repeat']:,.0f})") for k in order],
            500, [0, 100, 200, 300, 400, 500], lambda t: f"Rs {t}", ref=(MINW, f"Delhi minimum wage, about Rs {MINW:,.0f} an hour"))
s += [KeepTogether([P("What each product pays our team", H3), fig2, Spacer(1, 3),
      P(f"Figure 2. UniWize’s net earnings per hour of its own team’s time on a first job; the label adds a repeat job. Net is UniWize’s share minus "
        f"a 2% payment fee {c('razorpay')}. Hours per job are ASSUMPTIONS: single reel 4 then 2.5; base 4.5 then 3; food guide 6.5 then 3; PG "
        f"campaign 5 then 3; fest squad 4 then 3; programme 25 then 10. The line is Delhi’s unskilled minimum wage, Rs 18,456 a month "
        f"{c('min_wage')}, over 208 hours.", CAP)])]
s.append(P(f"<b>Client value and volume.</b> A client who keeps buying the base package is worth about {LTV_BASE} to UniWize over its life, "
           f"against {LTV_SINGLE} for a single-reel client. That assumes local-media clients leave at 50 to 60% a year {c('smb_churn')} "
           f"and buy in 9 months of 12 (ASSUMPTION). To earn Rs 25,000 a month UniWize would need {BE['single']:.0f} single reels, "
           f"{BE['base']:.0f} base campaigns, {BE['guide']:.0f} food-guide reels, {BE['squad']:.0f} fest squads or about {BE['program']:.1f} "
           f"Campus Programs a month. Local work builds proof; programmes and squads pay the bills."))

# ---------- 7. workflow
s += section("7. The workflow, with time limits", 50)
s.append(P("One Campus Campaign from first contact to rebooking. A Desk job uses steps 1 to 7 and 10."))
s.append(table([
    ["Step", "What happens", "Time limit", "Owner"],
    ["1. Lead", "Pitch, referral or inbound form; logged in the lead sheet the same day", "Day 0", "Sales"],
    ["2. Brief", "15-minute brief form: goal, offer, budget, metric, must-say and never-say points; checked against the exclusions list", "Day 0 to 1", "Sales"],
    ["3. Match", "2 to 3 creators shortlisted by niche, Delhi audience share, tier and availability; client picks", "Within 24 hours", "Creator lead"],
    ["4. Pay", f"Client pays the base and any boost upfront (50% for Desk jobs over Rs 10,000) into the entity’s current account or a payment link, never a personal UPI {c('wf2')}",
     "Before any work", "Ops"],
    ["5. Plan", "Creator sends hook and outline; quality check covers labels and claims", "Within 48 hours", "Creator, QC"],
    ["6. Shoot and draft", "One round of client changes included", "3 to 5 days", "Creator"],
    ["7. Post", "Collab post with the paid-partnership label and an on-screen label; code or QR in caption and on screen", "Agreed date", "Creator"],
    ["8. Boost", "Partnership ad from UniWize’s account: 1-mile pin, ages 18 to 24, 5 to 7 days", "Days 1 to 7", "Ops"],
    ["9. Track", "Codes and QR, counter card, ‘How did you hear about us?’, Insights screen recording at day 7, Ads Manager report", "Days 0 to 14", "Ops, client"],
    ["10. Report, pay, rebook", "One-page report; success fee invoiced on verified sign-ups; creator paid within 48 hours of approval; rebook offer",
     "Day 14 to 16", "Ops, sales"],
], [26, 98, 24, 22], small=True))
s += [Spacer(1, 4), P("The tracking kit", H3)]
s += bullets([
    f"One code or QR per creator per campaign, and per cafe in food guides. Where the workflow plan’s Student Pass exists, one-time codes per student {c('wf2')}.",
    "A counter card for staff to tick each code use, photographed every evening and sent on WhatsApp.",
    f"One question at the counter or on the enquiry form: ‘How did you hear about us?’ Codes undercount creator sales. In one brand’s "
    f"post-purchase surveys, 26% of new customers named influencers, far more than clicks suggested {c('fairing')}.",
    "The creator’s Insights screen recording at day 7 (views, reach, top cities) and the Ads Manager report for boosts.",
    "One Google Sheet, one row per campaign, the same columns every time. It feeds the pilot metrics in section 12.",
])
s.append(rulebox("PG walkthrough checklist: we film only if every item passes, and we film the items", [
    "A fire extinguisher, present and in date; two ways out of the building.",
    "No exposed wiring; working lights on the stairs and in the entry lane.",
    "No visible cracks, seepage or standing water in the basement. If in doubt, we don’t film.",
    "Written rent, deposit and notice terms; the owner’s ID and contact; rooms that match the photos; for women’s PGs, gate security and entry rules.",
    "Wording on screen and in the caption: ‘Visited on [date]. A checked visit, not a safety certificate.’ Never ‘safe’ or ‘verified’.",
    "Two people per visit, daytime only. Women creators are never sent alone.",
]))

# ---------- 8. onboarding
s += section("8. Creator onboarding", 45)
s.append(P("Supply is not the constraint, so we can be choosy. The target is <b>20 Founding Creators by 31 October</b>: about 8 reel creators "
           "with local audiences (food, fitness, study, campus life), 4 photographers, 4 editors, 2 designers and 2 hosts (ASSUMPTION). We start from "
           "the team’s own list, then media, photography and design societies, fest media teams, campus pages and referrals."))
s.append(table([
    ["Funnel (ASSUMPTION)", "Reached", "Applied", "Passed screening", "Finished Studio trial", "Signed"],
    ["Creators", "100", "50", "35", "25", "20"],
], [50, 24, 24, 24, 26, 22], small=True))
s += [Spacer(1, 4)]
join_steps = numbered([
    f"<b>Eligibility.</b> 18 or older: Instagram’s own Creator Marketplace requires it {c('ig_eligibility')}, and a minor can’t sign a binding "
    f"contract. A professional account. For campaign creators, at least 40% of the audience in Delhi (ASSUMPTION; Insights shows top cities).",
    f"<b>Screening in 15 minutes, on a live screen-share.</b> Screenshots are easy to fake. HypeAuditor found over 68% of Indian Instagram creators "
    f"inflating followers or engagement; among accounts with 1,000 to 5,000 followers only about 39% were free of it (2020 data) {c('hypeauditor')}. We look at "
    f"reach, top cities and age split, check that comments look human, and ask for three best pieces.",
    "<b>Paid trial in the Studio.</b> One UniWize piece to a real brief and a 72-hour deadline, paid in featuring and a small credit. It tests reliability, not only talent.",
    "<b>A one-page agreement.</b> Payment within 48 hours of client approval; a label on every paid post; at most 3 sponsored reels a month; "
    "6 months’ non-circumvention for clients met through UniWize; case-study rights; the right to refuse any brand; consent for the data we keep.",
    "<b>Welcome.</b> The Creators WhatsApp community, the brief template, a 20-minute session on sponsored reels that don’t feel like ads, and a scorecard.",
])
s += [KeepTogether([P("How a creator joins", H3)] + join_steps[:2])] + join_steps[2:]
s += [P("Tiers, pay and the scorecard", H3),
      table([
          ["Tier", "How to reach it", "Campaign reel rate", "What they get"],
          ["Rookie", "Passed screening and the Studio trial", "Rs 800 to 1,200", "Desk jobs, Studio work, food guides"],
          ["Verified", "3 paid jobs on time, client rating 4 of 5 or better", "Rs 1,200 to 2,000", "All campaigns, featuring, boosted posts"],
          ["Pro", "10 jobs and strong tracked results", "Rs 2,000 to 3,500", "Campus Programs, first pick, paid mentoring of Rookies"],
      ], [20, 58, 32, 60], small=True),
      Spacer(1, 3),
      P(f"For comparison, nano creators’ market rate is Rs 500 to 5,000 a reel {c('rates2026')}. The monthly scorecard tracks on-time delivery, "
        f"client rating, redemptions per 1,000 local views, revisions needed and correct labels. Tiers move only on the scorecard.", SMALL),
      P("The honest pitch to creators", H3)]
s += bullets([
    f"Paid within 48 hours of approval, every time. Trell’s creators said they waited months {c('trell')}; we make speed our promise.",
    "A portfolio with real clients and tracked results, and a path to Campus Programs across colleges.",
    f"Pocket money, not a salary. A Verified creator doing 3 sponsored reels a month earns Rs 3,600 to 6,000 from campaigns, plus Desk work. "
    f"Delhi’s minimum wage is Rs 18,456 a month {c('min_wage')}, and nano creators across India report Rs 5,000 to 25,000 {c('kofluence_market')}. Saying so builds trust.",
])
s.append(P(f"<b>Data.</b> Screen-shares, phone numbers and student codes are personal data. Most duties under the DPDP Rules start about 18 months "
           f"after November 2025, around May 2027 {c('dpdp')}. We build the habits now: a consent line on every form, only the data we use, "
           f"screenshots deleted after checking, no creators under 18."))

# ---------- 9. leakage
s += section("9. Keeping clients and creators on UniWize", 45)
s.append(P(f"Leakage is what kills repeat local services: Homejoy’s clients rebooked trusted cleaners directly {c('homejoy')}. Upwork cut its fee "
           f"from 20% to 10% and then 5% as billings with a client grew, which a Harvard Business School Digital Initiative essay says reduces the "
           f"risk of work moving off-platform {c('upwork')}. The quant study’s leakage evidence ranges from almost none to about 24% {c('quant')}, and the workflow plan "
           f"sets the alarm at re-bookings through UniWize falling under 80% {c('wf2')}."))
s.append(table([
    ["Fix", "How it works"],
    ["Sliding fee", "Base campaign fee drops from Rs 800 to Rs 500 from a client’s third booking; Desk fee drops from 20% to 12% after Rs 20,000 billed. Staying gets cheaper."],
    ["Things only we do", "Tracked report with cost per customer; replacement creator within 48 hours; success-fee verification; boosts from our ad account; several creators in one booking."],
    ["Own the channel", "Campus Formats run on UniWize’s page. A cafe can DM a creator, but it can’t buy a slot in ‘Eats under Rs 150’ anywhere else."],
    ["Creator incentives", "Tier, featuring and Program access depend on jobs done through UniWize; 6-month non-circumvention clause (hard to enforce, but it sets the norm)."],
    ["Let small leaks go", "A cafe paying a creator Rs 500 for a story directly is not worth a fight. Protect high-ticket and Program clients."],
    ["Measure it", "Day-30 call with every client: ‘Have you worked with any of our creators directly?’ Logged in the sheet."],
], [32, 138], small=True))

# ---------- 10. rules
s += section("10. Rules we follow", 70)
s.append(table([
    ["Rule", "What it says", "What we do"],
    ["ASCI influencer guidelines (from 14 Jun 2021)",
     f"Label paid posts (Collaboration, Ad, Sponsored, Partnership, Free gift). Videos up to 15 seconds show the label for at least 3 seconds; "
     f"15 seconds to 2 minutes, for at least a third of the length {c('asci_final')}",
     "Paid-partnership tag plus an on-screen ‘Ad’ label for the whole reel; checked before posting"],
    ["CCPA endorsement guidelines (Jan 2023)",
     f"Disclose any material connection; in videos, in both audio and visual form. Fines up to Rs 10 lakh (Rs 50 lakh for repeats); endorsement bans of 1 to 3 years {c('ccpa_endorse')}",
     "The creator says ‘paid partnership with...’ in the reel; required by the agreement"],
    ["CCPA coaching guidelines (Nov 2024)",
     f"No unverified success rates, ranks, placement guarantees or false urgency; toppers need written consent after the result; endorsers can be liable. "
     f"45 notices and Rs 54.6 lakh in penalties on 18 institutes so far {c('ccpa_coaching')}",
     "Coaching reels show the class, teachers, fees and a trial, never ranks or ‘guaranteed’; the client signs a claims sheet"],
    ["ASCI health and finance update (Apr 2025)",
     f"Creators giving technical health or finance advice must hold and declare qualifications; generic promotion is exempt {c('asci_health')}",
     "No diet plans, supplements or investment advice in the pilot"],
    ["Online Gaming Act 2025", f"Online money games banned; advertising them risks up to 2 years and Rs 50 lakh {c('gaming_act')}", "Never promoted"],
    ["SEBI finfluencer rules", f"Regulated firms can’t work with unregistered creators who give advice or return claims {c('sebi')}", "No trading, stock or crypto promotions"],
    ["Free products and TDS", f"A business giving one creator benefits above Rs 20,000 a year deducts 10% TDS (old Section 194R; not below Rs 1 crore turnover) "
     f"{c('tds194r')}; TDS moved to the Income-tax Act, 2025 from April 2026 {c('wf2')}", "Keep barter small and recorded; ask a CA before large barter deals"],
    ["GST", f"Registration needed above Rs 20 lakh turnover for services {c('quant')}",
     "If UniWize bills as principal, the whole invoice counts. Talk to a CA before Rs 15 lakh (ASSUMPTION buffer)"],
    ["DPDP Rules 2025", f"Notices, security, breach reporting and children’s data duties apply from about May 2027 {c('dpdp')}", "Section 8 habits, starting now"],
    ["Entity and payments", f"Private limited registration costs Rs 7,000 to 25,000 {c('company_cost')}; gateways charge about 2% plus GST {c('razorpay')}",
     f"Use the entity and current account the workflow plan starts in week 1 {c('wf2')}; UniWize invoices as principal and pays creators as vendors"],
], [34, 76, 60], small=True))

# ---------- 11. calendar
s += section("11. Execution on the real calendar", 90)
s.append(P(f"DU: autumn break 18 to 25 October, classes end 20 November, theory exams from 4 December, winter break 25 to 31 December, even "
           f"semester from 1 January, mid-semester break 21 to 28 March {c('du_calendar')}. DTU: end-semester exams from about 1 December and back "
           f"about 12 January (approximate, from the workflow plan {c('wf2')}; the team should confirm). Engifest is usually in February "
           f"{c('engifest')}. Diwali is Sunday 8 November {c('diwali')}."))
D = dt.date
fig3 = gantt([
    ("Set up", D(2026, 10, 13), D(2026, 10, 18), True),
    ("Four 30-day tests", D(2026, 10, 13), D(2026, 11, 12), True),
    ("Founding Creators, first sales", D(2026, 10, 19), D(2026, 10, 31), True),
    ("Sprint 1: 5 to 8 campaigns", D(2026, 10, 26), D(2026, 11, 5), True),
    ("Diwali: tracking only", D(2026, 11, 6), D(2026, 11, 11), False),
    ("Sprint 2 and reports", D(2026, 11, 12), D(2026, 11, 20), True),
    ("Measure, case studies", D(2026, 11, 21), D(2026, 11, 27), True),
    ("Exam mode: no selling", D(2026, 11, 28), D(2026, 12, 18), False),
    ("Build and pre-sell January", D(2026, 12, 19), D(2027, 1, 3), True),
    ("Main pilot: 15 to 20 campaigns", D(2027, 1, 4), D(2027, 2, 28), True),
    ("Gate 2 write-up", D(2027, 3, 1), D(2027, 3, 7), True),
], D(2026, 10, 12), D(2027, 3, 10), [(D(2026, 11, 8), "Diwali"), (D(2026, 11, 27), "Gate 1"), (D(2027, 2, 28), "Gate 2")])
s += [KeepTogether([fig3, Spacer(1, 3),
      P("Figure 3. The plan from today to the Gate 2 decision. Blue is active work; gray is a pause. Gates 1 and 2 are the workflow plan’s "
        "checkpoints, so Creator Hub reports into the same decisions as the other hubs. July and August 2027 are the next big window "
        "(fresher season, PG hunting) and sit outside the chart.", CAP)])]
s.append(table([
    ["When", "Phase", "What happens", "Done when"],
    ["13 to 18 Oct", "Set up", "Decisions in section 16; creator, brief and report forms; agreement; lead and tracking sheets; Google Maps count of student-facing "
     "businesses within 2 km of DTU; a Rs 300 test boost to measure real local CPM", "Forms live; business list; real CPM known"],
    ["19 to 31 Oct", "Founding Creators, first sales", "Recruit and screen; 20 Studio trials; DM 25 society and fest heads; walk in to 30 high-ticket businesses",
     "20 creators signed; first Desk jobs; 5 founding clients"],
    ["26 Oct to 5 Nov", "Sprint 1", "5 to 8 tracked campaigns: the first food-guide reel, 2 Creator Ads A/B pairs, coaching and gym campaigns", "All posted with codes and labels"],
    ["6 to 11 Nov", "Diwali", "No new posts; tracking continues", ""],
    ["12 to 27 Nov", "Sprint 2, measure", "Last sprint campaigns; 14-day reports; 30-day tests scored on 12 Nov; case studies; real numbers into the model", "Ready for Gate 1 on 27 Nov"],
    ["28 Nov to 18 Dec", "Exam mode", "No selling. Playbooks, Studio content, case-study reels", "Playbooks written"],
    ["19 Dec to 3 Jan", "Build and pre-sell", "Sell January gym and coaching campaigns; recruit 15 DU creators; brand deck; Engifest squad offers", "8 or more January bookings"],
    ["4 Jan to 28 Feb", "Main pilot", "15 to 20 campaigns: gyms first, then coaching, North Campus PG walkthroughs, February fest squads; pitch 10 brands",
     "Data for every metric in section 12"],
    ["28 Feb to 7 Mar", "Gate 2", "Go, adjust or stop on the section 12 bands", "Decision written up"],
], [22, 28, 82, 38], small=True))
s.append(P(f"Gyms can start on 4 January because 85% of DTU’s seats go to Delhi-schooled students {c('jac_quota')}, so many creators are in town over the break (ASSUMPTION).", SMALL))

# ---------- 12. metrics
s += section("12. Pilot metrics: go, adjust or stop at Gate 2", 70)
s.append(table([
    ["Metric", "Go", "Adjust", "Stop", "Why it matters"],
    ["Local viewers who redeem (organic reels)", "Above 2.6%", "1 to 2.6%", "Under 1%", f"2.6% is the cafe break-even point {c('quant')}"],
    ["Creator Ads arm vs organic arm (redemptions)", "1.5x or more", "1 to 1.5x", "Under 1x", "Tells us whether to sell boosts"],
    ["High-ticket clients with 1+ sign-up or 10+ enquiries", "60% or more", "40 to 60%", "Under 40%", "Proves the category bet"],
    ["Clients who rebook", "Above 40%", "20 to 40%", "Under 20%", "Client value depends on repeats"],
    ["Rebookings that stay on UniWize", "Above 80%", "60 to 80%", "Under 60%", "Leakage alarm"],
    ["Creative Desk jobs by 28 Feb", "10 or more", "5 to 9", "Under 5", "Fastest revenue"],
    ["Creator deliveries on time", "90% or more", "80 to 90%", "Under 80%", "Reliability is the product"],
    ["Our team hours per campaign", "3 or fewer", "3 to 4", "Over 4", "Above 4, 15 hours a week covers under 4 campaigns"],
    ["Brands agreeing to a Campus Program", "2 at Rs 20,000+", "1", "None", "The business case"],
    ["Paid posts correctly labelled", "100%", "", "Any miss: fix first", "The law"],
    ["Safety or legal incidents", "None", "", "Any: pause that category", "One incident can end us"],
], [50, 22, 20, 28, 50], small=True))
s.append(P("With 15 to 20 campaigns, one or two results swing these rates. Treat them as direction, and read them with the client conversations.", SMALL))

# ---------- 13. 30-day tests
s += section("13. Four tests in the first 30 days (13 October to 12 November)", 70)
s.append(P("Each test can fail, and each failure has a pre-agreed response, so a bad result changes the plan instead of starting a debate."))
s.append(table([
    ["Test", "How", "Pass", "Fail", "If it fails"],
    ["H1. High-ticket clients will pay upfront", "Walk in to 30 coaching centres, gyms, PGs and driving schools by 31 Oct with the founding-client offer",
     "5 or more pay Rs 1,000+ within 14 days", "2 or fewer", "Switch to success fee only for 10 more pitches; if still no, focus on the Desk and brands"],
    ["H2. Societies will buy the Desk", "DM 25 society and fest heads by 25 Oct with the Desk menu", "5 or more jobs of Rs 2,000+ booked by 12 Nov",
     "1 or fewer", "Keep the Desk as the Studio only; sell it through Sponsors Hub deals"],
    ["H3. Boosts beat organic", "Rs 300 test boost in week 1; 2 A/B pairs in Sprint 1 (same creator type, similar businesses, one boosted)",
     "1.5x the redemptions and local CPM of Rs 300 or less", "Under 1x, or CPM over Rs 500", "Drop boosts; serve cafes only through food guides"],
    ["H4. Creators deliver", "20 Studio trials to a real brief and a 72-hour deadline", "18 or more on time and to brief", "Under 15",
     "Tighter screening, smaller roster, a month of Studio-only work"],
], [30, 50, 30, 22, 38], small=True))
s.append(P("Two A/B pairs can’t prove much; H3 is a smoke test. The main pilot repeats it on 8 to 10 pairs.", SMALL))

# ---------- 14. pre-mortem
s += section("14. Pre-mortem: it’s March 2027 and Creator Hub failed. Why?", 70)
s.append(table([
    ["Rank", "Cause", "Early warning", "Prevention"],
    ["1", "No proof: clients didn’t log codes, so we couldn’t show results and nobody rebooked", "Under 70% of Sprint 1 campaigns with complete tracking",
     "Tracking kit; our person at the counter in week 1; ‘How did you hear about us?’; success fees only on verified sign-ups"],
    ["2", "Team time ran out between exams and low-margin jobs", "Over 4 team hours per campaign; missed deadlines",
     "Rs 2,000 minimum; templates; juniors in set roles; no selling in exam weeks"],
    ["3", "Clients and creators went direct", "On-platform rebookings under 60%", "Sliding fee; owned Formats; non-circumvention; day-30 checks"],
    ["4", "One bad incident: a featured PG fails, a coaching claim draws a notice, a creator is harassed on a visit", "Any near-miss or complaint",
     "Exclusions; PG checklist and wording; two-person visits; labels and claims checked in QC"],
    ["5", "Platform shift: reach drops, partnership ads change, or Meta serves campuses directly", "Local CPM above Rs 500; reach falling for a month",
     "Own the channel; sell service, not reach; keep the Desk, which doesn’t depend on Instagram reach"],
], [10, 52, 44, 64], small=True))

# ---------- 15. team
s += section("15. Team, time and money", 70)
s.append(P(f"The workflow plan budgets about 15 core-team hours a week for Creators Hub and recommends juniors in set roles to fill the gap {c('wf2')}. "
           "Creator Hub needs about 21 to 26 hours a week in October and November (ASSUMPTION), so two juniors join from week 1."))
s.append(table([
    ["Role", "Who", "Does", "Hours a week"],
    ["Creator lead", "Core team", "Recruiting, screening, Studio trials, matching, quality check of drafts and labels", "5 to 6"],
    ["Sales lead", "Core team", "High-ticket pitches, briefs, quotes, rebooking, brand deck", "5 to 6"],
    ["Sales runner", "Junior", "Walk-ins with the lead, society DMs, follow-ups", "4 to 5"],
    ["Ops and tracking", "Junior", "Payments, codes and counter cards, boosts, 14-day reports, the sheet", "4 to 5"],
    ["Studio lead", "Core team (shared with Task 3)", "Studio briefs, the Campus Formats page", "3 to 4"],
], [28, 40, 80, 22], small=True))
s += [Spacer(1, 9),
      table([
          ["Pilot budget (ASSUMPTION)", "Rs"],
          ["Test boost to measure local CPM (week 1)", "300"],
          ["Boost money for the first A/B pairs if founding clients won’t pay it", "1,000"],
          ["Printing: counter cards and QR stickers", "600"],
          ["Founding Creators meet-up and Studio credits", "1,000"],
          ["Buffer", "1,000"],
          ["<b>Total</b>", "<b>3,900</b>"],
      ], [140, 30], small=True),
      Spacer(1, 3),
      P(f"Tools are free: Google Forms and Sheets, a WhatsApp community, Drive, Canva, Instagram Collab posts and Meta Ads Manager. Payment links come "
        f"from the entity’s account at about 2% plus GST {c('razorpay')}. No app until Gate 2 shows what to build.", SMALL)]

# ---------- 16. decisions
s += section("16. Decisions for the team before Wednesday", 60)
s.append(table([
    ["Decision", "Options", "Recommended"],
    ["1. Positioning", "Managed campus content desk; or self-serve marketplace app", "<b>Managed desk</b>, app only after Gate 2"],
    ["2. Launch order", "Desk and high-ticket campaigns first; or cafes first", "<b>Desk first</b>, high-ticket campaigns in Sprint 1, food guide as the cafe product"],
    ["3. Pricing", "Rs 2,000 minimum + boost at cost + success fee; or v1’s Rs 1,500 at 20%", "<b>Rs 2,000 minimum</b> with the founding-client offer until 30 Nov"],
    ["4. Exclusions and PG checklist", "Adopt as written; or edit", "<b>Adopt now</b>, edit after Gate 1"],
    ["5. Owners and money", "Names for the five roles; approve about Rs 3,900", "<b>Name owners this week</b>"],
    ["6. Calendar", "Who confirms DTU’s exam and break dates", "<b>Name one person</b>; dates confirmed by Friday 16 Oct"],
], [36, 70, 64], small=True))

# ---------- 17. ideas
s += section("17. More ideas worth trying", 50)
s += bullets([
    "<b>Campus Creator Index.</b> A monthly public list of DTU and DU creators ranked by verified results, not followers. Creators want on it; brands come to us to use it.",
    f"<b>UGC packs for D2C brands.</b> Creators make videos for brands’ own ad accounts, so no big following is needed. The market rate is Rs 2,500 to 5,500 a video "
    f"{c('ugc')}, and it isn’t limited to brands near campus.",
    "<b>Study-abroad season package.</b> Advisers are paid per student, so a success fee fits naturally. Sell before the main intakes (ASSUMPTION on timing).",
    "<b>Fresher Week bundle (July 2027).</b> PG walkthroughs, the food guide, Gym check and society recruitment reels, sold as one season package to local businesses.",
    f"<b>Build-in-public tie-in.</b> The 25-video roadmap has episode 11 (onboard the first creator batch) and episode 24 (creators sponsored through UniWize) {c('team')}. "
    f"Use the real numbers from the tracking sheet in both.",
    "<b>Creator Skill Nights.</b> Monthly free sessions on hooks, editing and pricing. They grow supply and feed the Studio.",
])

# ---------- appendix A: templates
s += [CondPageBreak(90 * mm), P("Appendix A. Copy-ready templates", H2),
      P("Edit the brackets and send. Keep the promises exactly as written so every message matches the agreement.", SMALL)]
tpl = [
    ("Creator DM", "Hi [name], I’m [your name] from UniWize at DTU. We’re picking 20 Founding Creators for paid campus work: society shoots, edits and "
     "local brand reels. You’d be paid within 48 hours of approval, keep your own style, and never post more than 3 sponsored reels a month. "
     "Can I send the 2-minute form?"),
    ("Society or fest DM", "Hi [name], congrats on [event]. UniWize’s Creative Desk can book you a photographer, editor or reel team from campus for one "
     "fixed price, delivered on time, with a backup if anyone drops out. A Fest Content Squad (photographer, editor, 2 reel makers) starts at "
     "Rs 12,000. Want to see examples?"),
    ("Coaching walk-in pitch", "Students here trust a senior’s honest view more than a poster. Two campus creators will film a real class at your centre, "
     "with a code only their followers get, so you’ll see exactly how many students enquire and join. You pay Rs 2,000 upfront, and Rs 2,000 only "
     "for each student who actually enrols (Rs 1,000 upfront for our first five partners). We never claim ranks or results; we show the class."),
    ("PG walkthrough pitch", "Students pick PGs from photos and brokers, and rooms often look different in person. We film an honest walkthrough of your "
     "PG after a checklist visit, and you pay Rs 2,500 plus Rs 1,500 only for each tenant who signs through our code. That’s far less than a "
     "broker’s fee. If anything on the checklist fails, we don’t film."),
    ("Brief form fields", "Business and contact; offer; goal (enquiries, sign-ups or visits); budget and boost; deadline; must-say and never-say points; "
     "proof for any claim; how staff will log codes; consent to a results report."),
    ("One-page report", "What ran (links); views, reach and local share (Insights recording); boost spend, reach and CPM; codes and QR used; "
     "‘How did you hear about us?’ answers; sign-ups; cost per customer; what we’d change; the rebook offer."),
]
s.append(table([["Template", "Text"]] + [[f"<b>{a}</b>", b] for a, b in tpl], [30, 140]))

# ---------- appendix B: assumptions
s += section("Appendix B. Assumptions to replace with pilot data", 60)
s.append(table([
    ["Assumption", "Value used", "Replace it with"],
    ["Local CPM for a 1-mile pin, ages 18 to 24", "Rs 150 to 400 (most likely Rs 230)", "The week-1 Rs 300 test boost"],
    ["Impressions per person reached", "1.3 to 2.2", "Ads Manager frequency"],
    ["Share of boosted reach that is local", "60 to 95%", "Ads Manager location breakdown"],
    ["Strangers’ response vs a follower’s", "5 to 40% (most likely 20%)", "The A/B pairs"],
    ["Food-guide reel views vs a normal reel", "1 to 2.5x", "The first two food guides"],
    ["Share of a solo reel’s effect each guide slot gets", "20 to 45%", "Per-cafe codes in guide reels"],
    ["Team hours per job", "2.5 to 25 by product (section 6)", "Two weeks of logged hours"],
    ["Client churn", f"50 to 60% a year {c('smb_churn')}", "Pilot rebook rate"],
    ["Active months a year", "9 of 12", "The pilot calendar"],
    ["Client margins and stay lengths by category", "25 to 80%; PG 6 to 10 months", "Ask during briefs"],
    ["Organic campaign inputs (views, local share, visit rate, ticket, margin, repeat visits)", f"As in the quant study {c('quant')}", "Pilot tracking"],
    ["Creator funnel; mix of the first 20", "100, 50, 35, 25, 20; 8/4/4/2/2", "The actual funnel"],
    ["Delhi share of a campaign creator’s audience", "At least 40%", "Results by creator"],
    ["Hours in a working month", "26 days x 8 hours", "Convention"],
    ["Pilot budget", "About Rs 3,900", "Actual spend"],
    ["DTU exam and break dates", f"Exams from about 1 Dec, back about 12 Jan {c('wf2')}", "DTU notices"],
], [62, 58, 50], small=True))

# ---------- sources
s += section("Sources", 40)
s.append(P("Web sources were read between 11 and 12 October 2026. Company figures are as reported; we have not audited them.", SMALL))
unused = [k for k in SOURCES if k not in _order]
if unused:
    raise SystemExit(f"unused sources: {unused}")
s += [Paragraph(f"[{i}] {SOURCES[k]}", SRC) for i, k in enumerate(_order, 1)]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=20 * mm,
                        title="Creator Hub: how we start it (v2)", author="UniWize core team",
                        subject="Task 4 retry: pillars, workflow, creator onboarding, approach and execution")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("ok", OUT, len(_order), "sources")
