"""Content for the UniWize Task 3 v2 deliverables (PDF + companion spreadsheet).

Shared by build_pdf.py and build_xlsx.py so both files say the same thing.
Inline markup (<b>, <i>, <font>) is ReportLab paragraph markup; build_xlsx strips it.
"""

ACC = "#2a78d6"


def R(*nums):
    """Source reference marker, e.g. [1, 5]."""
    return '<font size="6.6" color="#6f6d68">[' + ", ".join(str(n) for n in nums) + "]</font>"


A = '<font color="#9a6700"><b>ASSUMPTION</b></font>'

# ---------------------------------------------------------------- summary
OUTPUTS = [
    ["Output", "Its job", "Who it is for", "Weekly volume"],
    ["<b>Campus feed</b>", "Bring sign-ups and repeat use of each hub",
     "DTU students", "2-3 campus reels, 1-2 carousels, daily Stories"],
    ["<b>Building UniWize</b><br/>(Riyo's 25 episodes)", "Build trust and a following; recruit creators, sponsors and teammates",
     "Early adopters, creators, sponsors, alumni, investors", "1 episode, plus Build Log Stories every 1-2 days"],
    ["<b>Evidence archive</b>", "Raw material for every pitch, sponsor deck, recap and application",
     "Us now; investors, incubators and sponsors later", "About 10 minutes of capture per person per day"],
]

MOVES = [
    f"<b>Make every reel worth sending.</b> Instagram ranks on watch time, likes and sends, and sends weigh more with "
    f"people who don't follow you yet {R(1)}. Our hooks are written to be forwarded to one specific friend.",
    f"<b>Win the first 3 seconds, and measure it.</b> Instagram now reports skip rate, the share of viewers gone within "
    f"3 seconds, plus a retention chart {R(2)}; YouTube shows viewed vs swiped away {R(9)}. These are our weekly hook metrics.",
    f"<b>Post five times a week, not fifteen.</b> In Buffer's study of 2.1M posts, 3-5 posts a week roughly doubled follower "
    f"growth over 1-2, with smaller gains after that {R(5)}. Carousels averaged more views than reels for small accounts in "
    f"2025 (993 vs 580) {R(6)}, so the weekly roundup is a carousel.",
    f"<b>Turn the 25 videos into four linked seasons.</b> Each episode gets a viewer question, a capture-now list (we can't "
    f"film the past) and a plan B if the experiment flops. Instagram's linked Reels chain them into a series {R(8)}.",
    f"<b>Capture daily, decide weekly.</b> A 30-second Build Log, meeting clips and a Numbers Log feed both the series and "
    f"Aditya's every-1-2-days founder updates. Storage is the hidden limit: at 1080p, 15 minutes of team footage a day fills "
    f"a free 15 GB Drive in two to three weeks (our estimate from {R(30)}).",
    f"<b>Distribution is half the job.</b> Collab posts with up to five co-authors {R(10)}, Trial Reels to test hooks on "
    f"non-followers {R(3)}, a WhatsApp Channel for the weekly roundup {R(14)}, LinkedIn from founders' own profiles {R(13)}, "
    f"and YouTube Shorts as a free second copy.",
    f"<b>Count sign-ups, not views.</b> Every post gets its own pre-filled form link, and sign-up asks how people heard about "
    f"us, the same survey Duolingo uses to tie viral videos to new users {R(19)}. A 20-minute weekly review applies fixed "
    f"keep, fix and drop rules.",
    "<b>Staff it from the Creators Hub.</b> Task 4 aims for 20 Founding Creators with at least 10 finished trial reels by "
    "31 October, and each trial is a reel for UniWize. That is 10-20 campus reels at no cash cost. We bank six finished "
    "videos before end-sems.",
]

FIXED_FROM_V1 = (
    f"<b>Fixed from v1.</b> CapCut is banned in India, so the editing app is Instagram's free Edits {R(11)}. "
    f"“Most people watch muted” was overstated: captions stay on every video, but the evidence is mixed {R(16)}. "
    f"A “?src=” tag does nothing on a Google Form, so we use pre-filled links. Trending songs on a brand account are a "
    f"copyright risk {R(17)}. Instagram now allows only five hashtags {R(4)}. Riyo's struck-out slot 6 can hold the Creators "
    f"Hub pilot results."
)

# ---------------------------------------------------------------- 1. research
RESEARCH = [
    ("How Instagram decides who sees a reel", [
        (f"The top three ranking signals are watch time, likes and sends. Mosseri says to track average watch time, likes per "
         f"reach and sends per reach; sends matter slightly more for non-followers {R(1)} (Jan 2025).",
         "Each campus reel has a reason to send it (“send this to the friend who...”). Sends per reach is a weekly metric."),
        (f"Skip rate, the share of viewers who skip within the first 3 seconds, replaced view rate, and a retention chart shows "
         f"where viewers drop {R(2)} (Aug 2025).",
         "The hook is the first 3 seconds, spoken and on screen. We compare skip rate across hooks and re-cut the drop points."),
        (f"Trial Reels show a reel to non-followers first; you share it to followers later, or automatically if it does well "
         f"in 72 hours. Open to professional accounts {R(3)} (Dec 2024).",
         "One hook test a week: same video, two openings, and the winner goes to followers."),
        (f"Hashtags are capped at five per post or reel. Instagram says they no longer drive much discovery and calls generic "
         f"tags like #reels spam signals {R(4)} (Dec 2025).",
         "Two or three specific tags: #DTU, #DelhiCollege, #BuildingUniWize."),
        (f"Accounts that mainly repost others' work lose recommendations. A watermark, a speed change or a screenshot does not "
         f"make content original {R(12)} (Apr 2026).",
         "Original footage only. Memes only with our own twist. No other app's watermark."),
    ]),
    ("Formats and frequency", [
        (f"Posting 3-5 times a week gave about 2x the follower growth of 1-2 times; 6-9 gave 3.7x. Reach per post rose 12% "
         f"and 18% {R(5)} (Buffer, 2.1M posts, Aug 2025).",
         "Target five feed posts a week. More only when creators supply extra reels."),
        (f"In 2025, accounts with 1-5K followers averaged 580 views per reel and 993 per carousel. Engagement rates were 0.52% "
         f"for reels and 0.55% for carousels {R(6)} (Socialinsider, 35M posts).",
         "Carousels are a core format: weekly roundup, numbers, lessons. A reel above about 600 views beats the small-account average."),
        (f"Reels can run 3 minutes since Jan 2025, and Instagram's March 2025 advice was not to go past that {R(7)}.",
         f"Campus reels 15-40 s, episodes 45-90 s. {A}: the retention chart will tell us."),
        (f"Creators can link reels into a series. Viewers get a button to the next part, and older reels can be linked "
         f"too {R(8)} (Aug 2025).",
         "Every episode is linked to the one before; each season is one chain."),
        (f"Captions: in a 2019 Verizon Media and Publicis study, 69% watched video with sound off in public and 80% were more "
         f"likely to finish a video with captions {R(16)}. We found no published Instagram figure on sound-off Reels viewing.",
         "Captions on every video, and design for sound-on too: real voices and real campus audio."),
    ]),
    ("Other platforms, in India", [
        (f"YouTube counts a Shorts view on every play since 31 March 2025; engaged views, people who keep watching, is the "
         f"stricter number. Shorts can run 3 minutes and average 200B daily views worldwide {R(9)}.",
         "Judge Shorts on engaged views and stayed-to-watch, never raw views."),
        (f"LinkedIn has 160-170M members in India, its second-largest market {R(13)}. On company pages in 2025, documents (7.0%) "
         f"and carousels (6.45%) had the highest engagement, while video views per post fell about 36%. A study cited by Ordinal "
         f"found employees' posts got 2.75x the impressions and 5x the engagement of the company page {R(13)}.",
         "Journey posts go out from founders' own profiles. Lead with a carousel or a text post; the video rides along."),
        (f"WhatsApp Channels (India, Sep 2023) are one-way. Followers' numbers stay hidden, forwards carry a link back, and "
         f"updates are kept 30 days {R(14)}.",
         "A UniWize Channel carries “DTU This Week”. Groups only through their admins."),
        (f"Snapchat has 250M+ monthly users in India. 90% of daily users are 13-34, nearly 80% use Lenses daily, and over 85% "
         f"use them during festivals {R(15)} (Jul 2025).",
         "Optional. Our cheapest play is a free Engifest Lens, not daily posting."),
        (f"Instagram has about 530-555M users in India, 36.7% aged 18-24 {R(21)}; YouTube's Indian ad reach is about "
         f"500M {R(22)}. Mosseri says Indian users share more and engage more than many regions {R(23)}.",
         "Instagram is home base, WhatsApp spreads, YouTube is the free copy."),
    ]),
    ("Tools and rules", [
        (f"CapCut is still banned in India {R(11)}. Instagram's Edits app is free, exports without a watermark, and has green "
         f"screen, trending audio and skip-rate insights {R(11)}.",
         "Edits plus Canva is the standard kit."),
        (f"Meta's music guidelines prohibit commercial use of music without a license, business accounts get only licensed "
         f"audio, and Sony Music sued Gymshark over songs in influencer posts {R(17)}.",
         "Voice-led reels and royalty-free tracks. No hit songs in anything promotional or sponsored."),
        (f"ASCI: anything paid, gifted or posted by an employee needs an upfront label (Ad, Sponsored, Collaboration, "
         f"Partnership, Employee, Free gift). Videos up to 15 s show it for 3 s; 15 s to 2 min, for a third of the "
         f"video {R(25)}.",
         "Applies to sponsor reels, and to creators or ambassadors who post about UniWize for credits, perks or featuring."),
        (f"Under the DPDP Act a child is anyone under 18, and processing a child's data needs verifiable parental consent. "
         f"The Rules were notified on 14 Nov 2025 and phase in over 18 months {R(26)}.",
         "Some first-years are 17. Nobody under 18 appears without a parent's OK, and the consent form asks."),
    ]),
    ("What worked for others", [
        (f"The Browser Company (Arc) posted 3-4 founder-led, deliberately amateur videos a month, credited users for features, "
         f"and ran a candid two-part series called “We Might Not Make It” {R(18)}.",
         "Episodes are candid and unpolished on purpose, and bad news gets its own episode."),
        (f"Buffer, Ghost and Pieter Levels published real numbers. Founders stopped when it fed copycats or became pressure, "
         f"and “launch in public” bursts that stop after a week or two rarely pay off {R(18)}.",
         "Share selected numbers on a fixed rhythm (monthly), not everything, and plan for 25 weeks, not two."),
        (f"Campus apps grew with paid ambassadors (Fizz paid about $60 for a 3-hour shift; Partiful $100 a month), founder-led "
         f"street interviews (RecruitU), and brands tied to one face, which hurt BeReal when that person left {R(20)}.",
         "Street interviews become a weekly series, fronted by two or three rotating faces."),
        (f"Duolingo's social team started as one coordinator in 2020, works to a one-week turnaround with few approvals, grew "
         f"TikTok from 50K to 16M+ followers, and ties viral videos to new users with a “how did you hear about us” "
         f"survey {R(19)}.",
         "One content lead with final say and a 24-hour review limit. The same question at our sign-up."),
    ]),
]

# ---------------------------------------------------------------- 2. engine
WORKFLOW = [
    ["Stage", "What happens", "Who", "When", "Tool"],
    ["<b>Capture</b>", "Build Log selfie, meeting clips, number screenshots, B-roll", "Everyone", "Daily, about 10 min each",
     "Phone, shared Drive inbox"],
    ["<b>Log</b>", "One line a day in the Journey Log: what happened, one number, the clip link", "Whoever recorded",
     "Daily, 2 min", "Google Sheet"],
    ["<b>Plan</b>", "Pick next week's posts and the episode from the Story Bank; write hooks", "Content lead and team",
     "Monday, 30 min", "Tracker"],
    ["<b>Make</b>", "Batch shoot, edit, captions, cover. Creators' trial reels slot in here", "Producer-editor, faces, creators",
     "Tue to Thu", "Edits, Canva"],
    ["<b>Check</b>", "The pre-post checklist (4.5); one approver", "Content lead", "Within 24 h", "Checklist"],
    ["<b>Ship and spread</b>", "Post, Story, collab, first-hour replies, Shorts, LinkedIn, WhatsApp Channel", "Distributor",
     "Per the weekly plan", "Meta Business Suite, YouTube Studio"],
    ["<b>Learn</b>", "Scorecard, then keep, fix or drop decisions", "Content lead, numbers owner", "Sunday, 20 min",
     "Scorecard"],
    ["<b>Archive</b>", "Final exports, selects, numbers and consent filed; raw footage purged", "Producer-editor", "Monthly",
     "Drive"],
]

SERIES_B = [
    ["DTU This Week", "Events, Community", "Carousel of 6-8 slides, Story, Channel post", "Every Monday", "Habit",
     "“11 things happening at DTU this week”", "Task 2 weekly card"],
    ["Need 2 More", "Community", "Story callouts; weekly highlight reel, 20-30 s", "Daily once games run", "Action",
     "“Badminton at 7, need 2 intermediates”", "Task 2 share card"],
    ["Street Questions", "All", "Founder-led interview reel, 20-40 s", "Weekly", "Reach and research",
     "“Who are you going to Engifest with?”", "Team proposal (Need Hunters); RecruitU"],
    ["Campus POV", "All", "Skit or POV, 15-30 s", "Weekly", "Sends",
     "“POV: fest in 3 days and no editor”", "Team proposal; v1"],
    ["Creator Spotlight", "Creators", "Collab reel, about 30 s", "Weekly from Nov", "Supply, proof",
     "“This 2nd-year edits better than agencies”", "Team proposal (Meet the Helpers)"],
    ["UniWize Solved It", "All", "Before-and-after reel or carousel", "Every 2 weeks", "Proof",
     "“He needed a photographer in 6 hours”", "Team proposal"],
    ["Senior Recommends", "Sponsors, Creators", "Creator-made reel, labelled if paid", "When a client exists", "Revenue",
     "“Best PG under Rs [X] near DTU”", "Task 4"],
    ["20-Second How-To", "Product", "Screen recording with voice-over", "When a feature ships", "Activation",
     "“Find a badminton partner in 20 seconds”", "Aditya (screen-record idea)"],
]
SERIES_A = [
    ["Building UniWize", "All", "Episode reel, 45-90 s", "Weekly", "Trust, following", "Section 3",
     "Riyo's 25-video plan"],
    ["Build Log", "All", "Raw Story, 15-30 s", "Every 1-2 days", "Warmth",
     "“Day 23: the form broke at 1 a.m.”", "Aditya"],
    ["Day in the Life", "All", "Reel, 45-60 s; founders rotate", "Every 2 weeks", "Relatability",
     "“Running a startup with a 9 a.m. lab”", "Aditya"],
    ["UniWize in Numbers", "All", "Carousel", "Monthly", "Proof",
     "“October in 6 numbers”", "Aditya; Riyo's Ep 24"],
]

WEEK_FEED = [
    ["Day", "Feed post", "Also that day"],
    ["Mon", "DTU This Week (carousel)", "Same card to the WhatsApp Channel and to ambassadors"],
    ["Tue", "Campus reel: Street Questions or Campus POV", "Trial Reel hook test"],
    ["Wed", "Building UniWize episode", "Shorts copy; a founder posts the LinkedIn version on Thursday morning"],
    ["Thu", "Creator Spotlight or UniWize Solved It", "Collab with the creator or society"],
    ["Fri", "Campus reel with weekend energy (a game, an event)", "Need 2 More callouts"],
    ["Sat, Sun", "Stories only", "Sunday scorecard and review"],
]

# ---------------------------------------------------------------- 3. episodes
SEASONS = [
    ["Season", "Episodes", "The question that carries it", "When (provisional)"],
    ["<b>1. Creators Hub</b>", "1-6", "Can student creators sell to students?",
     "Oct to Dec 2026, following Task 4: 20 Founding Creators by 31 Oct, pilot 1-21 Nov, go/no-go 1-7 Dec"],
    ["<b>2. Sponsors Hub</b>", "7-11", "Will businesses pay to reach students?", f"January 2027 ({A})"],
    ["<b>3. Events Hub</b>", "12-18", "Can we end “I didn't know that was happening”?",
     f"February 2027, around Engifest ({A})"],
    ["<b>4. Community Hub</b>", "19-25", "Can strangers become a regular game?", f"March to April 2027 ({A})"],
]

EPISODES = [
    dict(ep="1", season=1, plan="Founders and core team intro",
         q="Who are you, and why should I care?",
         hook="About 3,800 new students join DTU every year and spend a semester figuring out what's on. We're [N] students fixing that, and we'll film all of it.", ref=R(24),
         capture="Each member's 5-second intro; the team at three campus spots; Riyo's notebook page with this plan; “before” shots of an empty Figma file and form",
         flop="Low views are normal for post one: pin it as “Start here” and re-share it once later episodes find viewers", cta="Follow the series; Story poll: which hub do you need most?"),
    dict(ep="2", season=1, plan="Start Creator Hub: design and content",
         q="Why start with creators?",
         hook="We modelled campus influencer ads. A Rs 1,500 reel for a cafe earns its money back only 29% of the time. So we changed the plan.", ref=R(28),
         capture="Screen recording of the model; whiteboard of the creator pillars; the team arguing it out (meeting clip)",
         flop="Can't flop: it is a decision story", cta="Creators: comment CREATOR for the form"),
    dict(ep="3", season=1, plan="Project progress 1",
         q="Are there enough good creators, and what do they charge?",
         hook="We messaged [N] DTU creators. Here's what one reel costs.",
         capture="Outreach screen recordings with names blurred; a rate chart; 2-3 short creator interviews with consent",
         flop="“Only [N] replied: why creators ignore startups, and what we changed”", cta="Apply as a Founding Creator"),
    dict(ep="4", season=1, plan="Project progress 2",
         q="Can they deliver on a deadline?",
         hook="Same brief, [N] creators, 48 hours. The results.",
         capture="The brief; every trial submission (with consent); team scores; the countdown",
         flop="“[N] of [N] missed the deadline: what reliability really means”", cta="Vote for your favourite in Stories"),
    dict(ep="5", season=1, plan="Project completion and launching Creator Hub",
         q="Will a business actually pay?",
         hook="Launch week: [N] Founding Creators, [N] businesses pitched, [N] said yes.",
         capture="Walk-in pitches (owner's OK, or voice-over only); first payment screenshot, blurred; profiles going live",
         flop="“We launched and nobody booked: day 3 of walking into shops”", cta="Businesses: DM CAMPAIGN"),
    dict(ep="6", season=1, plan="Struck out in Riyo's plan (onboarding our first creator; Ep 11 covers it)",
         q="Suggested use: did the pilot work?",
         hook="We ran [N] campaigns with student creators. [X]% of local viewers used the code.",
         capture="Task 4's 14-day client reports; the code redemption sheet; the go/no-go meeting (1-7 Dec)",
         flop="“The numbers said no for cafes. Here's where it did work.”", cta="Brands: DM for the results deck"),
    dict(ep="7", season=2, plan="Start Sponsor Hub: design and content",
         q="Who pays to reach students?",
         hook="We walked into [N] shops near DTU to pitch a student sponsorship.",
         capture="Pitch prep; the one-page offer; walk-ins (permission first); a voice memo after every pitch",
         flop="The rejections become Ep 8", cta="Tag a shop that should sponsor a fest"),
    dict(ep="8", season=2, plan="Project progress 1",
         q="Why do businesses say no?",
         hook="[N] no's. The three reasons, word for word.",
         capture="The objection log from the voice memos; one owner explaining on camera, if willing",
         flop="Can't flop: the no's are the story", cta="Owners: comment what would make you say yes"),
    dict(ep="9", season=2, plan="Project progress 2 and the idea of Event Hub",
         q="What did the first yes take?",
         hook="Our first sponsor said yes. Then a society head told us the real problem.",
         capture="The deal moment (if missed, re-enact with consent and label it); a society head interview",
         flop="“Still no yes after [N] pitches: what we're changing”", cta="Society heads: fill in the event form"),
    dict(ep="10", season=2, plan="Project completion and launching Sponsor Hub",
         q="What does one deal look like, start to finish?",
         hook="From ‘we have no budget’ to a sponsored [event]: one deal, start to finish.",
         capture="Brief, creator match, the live post with its label, redemption count, payout",
         flop="“The deal died at the last step. Here's why.”", cta="Brands: DM SPONSOR (plus a LinkedIn cut for brands)"),
    dict(ep="11", season=2, plan="Onboarding our first batch of creators through Creator Hub",
         q="Who are they, and what have they earned?",
         hook="Meet the first [N] creators on UniWize. Together they've earned Rs [X].",
         capture="The onboarding session; each creator's 5-second intro (a collab post takes five co-authors); payout totals",
         flop="“Only [N] creators stayed active: what we changed in onboarding”", cta="Apply for batch 2"),
    dict(ep="12", season=3, plan="Start Event Hub: design and content",
         q="How broken is event info at DTU?",
         hook="We counted every event posted in our groups last week: [N] events, [N] posters with no date or venue.",
         capture="Counts only, never other people's chats; a poster montage with names blurred; Figma screens",
         flop="“DTU's event info is fine. So why do students still miss events?”", cta="Submit your society's next event"),
    dict(ep="13", season=3, plan="Project progress 1",
         q="How do you know an event is real?",
         hook="Real or fake? Guess before our mod does. 30 seconds.",
         capture="Screen recording of one verification; the mod checklist",
         flop="“A fake event got through. How we fixed the check.”", cta="Submit an event"),
    dict(ep="14", season=3, plan="Project progress 2",
         q="Does listing an event actually bring people?",
         hook="We listed [N] events. [N] RSVPs. [N] actually showed up.",
         capture="RSVP counts; check-in footage at one event (organiser's OK); the organiser's reaction",
         flop="“Nobody came to our first listed event. Here's why.”", cta="See this week's events"),
    dict(ep="15", season=3, plan="Launching Event Hub",
         q="Is it ready for the biggest week of the year?", qnote="(If the launch lines up with Engifest.)",
         hook="Everything at Engifest, in one place.",
         capture="Launch night; fest B-roll with the fest team's permission; the first featured listing",
         flop="“Engifest week broke our form: what we fixed in 48 hours”", cta="Open Events Hub; follow the Channel"),
    dict(ep="16", season=3, plan="Reviews from peers across the campus",
         q="What do students really think?",
         hook="We asked [N] DTU students to rate UniWize out of 10. We kept the harsh ones.",
         capture="Street interviews with signed consent; note each person and their score for Ep 22",
         flop="Can't flop: harsh answers are the point", cta="Comment your rating"),
    dict(ep="17", season=3, plan="Working on their suggestions",
         q="What will you change?",
         hook="Complaint #1: ‘[quote]’. Fair. Here's the fix.",
         capture="The complaint tally; the decision meeting; screen recording of the fix in progress",
         flop="“We can't fix complaint #1 yet. Here's why, honestly.”", cta="Suggest complaint #4"),
    dict(ep="18", season=3, plan="Suggestions implemented, and a talk about Community Hub",
         q="Did you fix it, and what's next?",
         hook="You asked, we shipped: before vs after. And 1 in [N] of you said the same thing: no one to play with.",
         capture="Before-and-after screen recordings; survey numbers on sports",
         flop="“We shipped it and nobody noticed: what that taught us”", cta="Join the Community Hub waitlist"),
    dict(ep="19", season=4, plan="Starting the Community Hub work",
         q="Can strangers become a game?",
         hook="Can we get 10 strangers to a 7 a.m. football game?",
         capture="The callout post; the sign-up count; the morning itself, whatever happens",
         flop="“3 people came: what we learned about no-shows”", cta="Join a game"),
    dict(ep="20", season=4, plan="Project progress 1",
         q="Does skill-level matching work?",
         hook="Beginner vs pro: we matched [N] players by level. Was it fair?",
         capture="Match footage; each player's fairness rating after the game",
         flop="“Our levels were wrong: the new system”", cta="Story poll: rate your level"),
    dict(ep="21", season=4, plan="Project progress 2",
         q="Why do players leave for WhatsApp?",
         hook="Every app like ours dies the same way: the group moves to WhatsApp. Here's our plan.",
         capture="Player interviews on why they use WhatsApp; the fix (share cards, a ladder)",
         flop="Can't flop: the risk is the story", cta="Comment your fix"),
    dict(ep="22", season=4, plan="Another review session from peers",
         q="Did it get better?",
         hook="Same students as Ep 16, [N] weeks later. Did our score go up?",
         capture="Re-interviews with the Ep 16 people; their scores side by side",
         flop="“Our score went down. Here's why.”", cta="Rate us again"),
    dict(ep="23", season=4, plan="Project progress 3",
         q="Can it run a real league?",
         hook="[N] teams, [N] matches, one trophy: the first UniWize league.",
         capture="Fixtures; match footage; the live leaderboard; the winners",
         flop="“Half the teams dropped out: what leagues need”", cta="Register for the next league"),
    dict(ep="24", season=4, plan="Achievements till now (number of creators sponsored through UniWize)",
         q="What has all this added up to?",
         hook="[N] creators paid, Rs [X] earned by students, [N] events, [N] games. Every number.",
         capture="The monthly Numbers Log snapshots since October",
         flop="Small real numbers, shown honestly", cta="Share with someone who should join"),
    dict(ep="25", season=4, plan="Launching Community Hub",
         q="Did they make it?",
         hook="25 episodes ago, this was a page in a notebook.",
         capture="Launch day; a recap montage; the notebook page from Ep 1",
         flop="A smaller launch than we hoped: the honest numbers and what's next", cta="Sign up; watch the full season on YouTube"),
]

BEATS = [
    ["Seconds", "Beat", "What it looks like"],
    ["0-3", "Hook", "The question or number, spoken and on screen"],
    ["3-10", "Where we are", "“Last episode we...” or the counter on screen"],
    ["10-45", "The attempt", "One real moment and one real number"],
    ["45-60+", "Result or twist", "What happened, good or bad"],
    ["Last 5", "Lesson and tease", "“Next episode: ...”"],
]

EP1_SCRIPT = [
    ["Time", "Beat", "Shot", "Spoken line", "On screen"],
    ["0-3 s", "Hook", "Close-up: Riyo's notebook page with the 25-video plan; a hand taps it",
     "“About 3,800 new students join DTU every year.”", "3,800 new students a year"],
    ["3-10 s", "The problem", "Quick cuts: a crowded notice board, a group chat full of posters (names blurred), one student "
     "holding a racket alone", "“We spent our first semester working out what's on, who to play with and who could edit a "
     "fest reel.”", "What's on? Who's playing? Who can edit?"],
    ["10-30 s", "Who we are", "Each member for 5 seconds at a different campus spot",
     "“I'm [name], [year and branch]. I'm building [hub].”", "Name and hub under each face"],
    ["30-42 s", "What UniWize is", "Whiteboard with the four hubs; a hand circles each one",
     "“UniWize is four things: paid work for campus creators, sponsors for your society's events, every event in one "
     "place, and people to play with.”", "Creators · Sponsors · Events · Community"],
    ["42-52 s", "The promise", "The team around a laptop showing the empty Figma file",
     "“We're building it in public. 25 episodes: the wins, the rejections and the real numbers.”",
     "Building UniWize · Ep 01 of 25"],
    ["52-58 s", "Tease and ask", "Riyo closes the notebook",
     "“Next time: why we're starting with creators. Which hub do you need most? Vote in our Story.”",
     "Ep 2: why creators first · Vote in Stories"],
]
EP1_CAPTION = ("We're [N] DTU students building UniWize, and we're filming all of it. Ep 1 of 25. Which hub do you need "
               "most? Vote in our Story. #DTU #BuildingUniWize")

SQ1_SCRIPT = [
    ["Time", "Beat", "Shot", "Spoken line", "On screen"],
    ["0-2 s", "Hook", "A founder with a mic walks up to a group outside the canteen at lunch",
     "“What's one thing DTU should have but doesn't?”", "What's one thing DTU should have but doesn't?"],
    ["2-22 s", "Answers", "Six or seven quick answers, cut tight: the funniest, the most honest, one unexpected",
     "Their answers, unscripted", "Each answer as a caption"],
    ["22-27 s", "Twist", "The founder to camera",
     "“[N] of you said [answer]. That's what we're building.” Only if it is true; otherwise “Noted, DTU.”",
     "[N] of [N] said [answer]"],
    ["27-30 s", "Ask", "Back to the group, laughing", "“What would you add? Comment below.”",
     "Comment yours · Follow for more"],
]
SQ1_CAPTION = "We asked DTU what's missing. [Answer] won. What would you add? #DTU #DelhiCollege #BuildingUniWize"

SHOOT_NOTES = [
    "Film vertical at 1080p and keep faces in the middle, so the same file works for Reels and Shorts.",
    "Carry a printed QR card that opens the consent form. Nobody goes in the edit without it, and under-18s need a "
    "parent's OK.",
    "Ask more people than you need and keep the best six or seven answers.",
    "Shoot B-roll on the same trip: crowds, the canteen, notice boards.",
    "Log every answer in the Journey Log. The tally is free research on which hub students want first.",
]

# ---------------------------------------------------------------- 4. rhythm
WEEK = [
    ["Day", "What happens", "Time", "Output"],
    ["Mon", "30-minute call: last week's scorecard, pick next posts and the episode, write hooks. Post DTU This Week.",
     "30 min call, 45 min carousel", "Scripts, shot list, live carousel"],
    ["Tue", "One shoot block: the episode, two campus reels and B-roll. Post a campus reel.", "2-3 h", "Raw clips in Drive"],
    ["Wed", "Edit day one. Post the episode.", "3 h", "Two finished edits"],
    ["Thu", "Edit day two: covers, captions, content lead review. Post the spotlight or Solved It.", "2-3 h", "Approved videos"],
    ["Fri", "Post the weekend reel. Shorts uploads. Founder LinkedIn post.", "1 h", "Live posts"],
    ["Daily", "Build Log, Story polls, replies in the first hour after each post", "15-20 min", "Stories, replies"],
    ["Sun", "Fill the scorecard; 20-minute review (can be on WhatsApp)", "30 min", "Keep, fix, drop decisions"],
]

ROLES = [
    ["Role", "Owns", "Hours a week", "Backup"],
    ["<b>Content lead</b>", "Calendar, final say, weekly review, the season storyline", "4-5", "Writer"],
    ["<b>Writer</b>", "Hooks, episode scripts, captions, the Story Bank", "3", "Content lead"],
    ["<b>Producer-editor</b>", "Shoot plan, edits, covers, archive; coordinates Founding Creators' trial reels", "6-7",
     "A Founding Creator"],
    ["<b>Distributor</b>", "Posting, collabs, first-hour replies, WhatsApp Channel, DMs and keywords", "3-4", "Writer"],
    ["<b>Faces (2-3, rotating)</b>", "On camera: episodes, Street Questions, Build Log, Day in the Life", "1-2 each", "Each other"],
    ["<b>Numbers owner</b>", "Scorecard, form sources, Numbers Log", "1", "Content lead"],
]

TIME_BUDGET = [
    ["Item", "Per piece", "Per week"],
    ["Episode, 45-90 s (script 30 min, shoot 45, edit 75, cover and checks 20)", "about 2.5-3 h", "3 h"],
    ["Campus reel, skit or street interview", "about 2-2.5 h", "4.5-7 h (2-3 reels)"],
    ["Carousel from a Canva template", "about 45 min", "0.75-1.5 h"],
    ["Stories and replies", "15-20 min a day", "2.5 h"],
    ["LinkedIn posts from founders", "about 45 min", "0.75 h"],
    ["Shorts, Channel and cross-posting", "about 10 min each", "1 h"],
    ["Monday call and Sunday review", "", "about 2.5 person-hours"],
    ["Capture habits (4 people)", "10 min a day each", "about 4 person-hours"],
    ["<b>Total</b>", "", "<b>about 19-22 person-hours</b>; 2-3 fewer while creators supply reels"],
]

CHECKLIST = [
    "The hook is spoken and on screen within the first 2-3 seconds.",
    "Captions are burned in.",
    "One call to action, with that post's own tracked link.",
    "Written consent from everyone identifiable, and a parent's OK for anyone under 18.",
    "No personal data in screenshots: names, numbers and chats blurred.",
    "Every number checked by the person who owns it.",
    "A disclosure label if anything was paid, gifted or discounted.",
    "Music is original or royalty-free for anything promotional.",
    "Cover follows the series template; the episode is linked to the previous one.",
    "Collab invites sent before posting.",
    "The Story asset and pinned comment are ready.",
]

# ---------------------------------------------------------------- 5. distribution
PLATFORMS = [
    ["Platform", "Its role for us", "What goes there", "Rhythm", "Rules"],
    ["<b>Instagram</b>", "Home base; where DTU students are", "All reels, carousels and Stories; collabs; linked episodes",
     "5 feed posts a week, Stories daily", "Professional account; a Trial Reel test weekly; 2-3 hashtags; link sticker in Stories"],
    ["<b>YouTube Shorts</b>", "A free second copy that search can find", "Every reel, re-exported without Instagram's watermark",
     "Same day", "Judge on engaged views; royalty-free audio; a playlist per season"],
    ["<b>YouTube (long)</b>", "The season documentary", "A 6-10 minute recap per season", "Once a season",
     "For sponsors, incubators and recruits"],
    ["<b>LinkedIn</b>", "Sponsors, alumni, recruiters, investors", "Founders' own posts: the episode plus the lesson; carousels for milestones",
     "1-2 a week per founder", "Personal profiles first; the company page reshares"],
    ["<b>WhatsApp Channel</b>", "Reaches students where they already chat", "DTU This Week, game callouts, launches", "2-3 a week",
     "One-way. Groups only through their admins, never spam"],
    ["<b>Snapchat</b>", "Optional", "Build Log snaps from a member who already snaps; an Engifest Lens", "Optional",
     "Low priority until Instagram runs on schedule"],
]

FIRST_HOUR = [
    "<b>Before posting:</b> collab invites sent, the Story asset ready, the pinned comment written, the tracked link tested.",
    "<b>First 10 minutes:</b> share to Story with a poll or question sticker; pin the call-to-action comment.",
    "<b>First hour:</b> reply to every comment, with a question back where it fits. Send the reel to the 5-10 people it is "
    "actually about (the creator, the society, the players), never mass DMs.",
    "<b>Same day:</b> the Shorts upload, the WhatsApp Channel if relevant, and the founder's LinkedIn version next morning.",
    "<b>After 24 hours:</b> check the Trial Reel and share the winner to followers. <b>After 48 hours:</b> log the numbers.",
]

COLLABS = [
    ["Content", "Co-authors (up to five)"],
    ["Building UniWize episodes", "UniWize plus the founders who appear"],
    ["Creator Spotlight", "UniWize plus the creator"],
    ["Society and event content", "UniWize plus the society, or the Engifest team"],
    ["Campus humour", "UniWize plus a DTU meme or confession page that agrees (Task 2)"],
    ["Sponsor reels", "The creator plus the business plus UniWize, labelled per ASCI"],
]

# ---------------------------------------------------------------- 6. measurement
SCORECARD = [
    ["Stage", "Metric", "Where it comes from", "Question it answers"],
    ["Hook", "Skip rate (Instagram); stayed-to-watch (Shorts)", "Insights; YouTube Studio", "Do the first 3 seconds work?"],
    ["Hold", "Average watch time; where the retention chart drops", "Insights", "Is the middle boring?"],
    ["Spread", "Sends per 1,000 reached; saves per 1,000 reached", "Insights", "Will people pass it on?"],
    ["Grow", "Follows per 1,000 reached; profile visits", "Insights", "Is the series building an audience?"],
    ["Act", "Link taps; sign-ups by source; keyword DMs", "Form sources; DM counts", "Did it bring users?"],
    ["Stick", "Sign-ups who did one thing within 7 days (joined a game, RSVPed, applied)", "Hub sheets",
     "Did they come for real?"],
    ["Process", "Posts shipped vs planned; team hours", "Tracker", "Can we keep this up?"],
]

DECISION_RULES = [
    "<b>Double down:</b> the top post by sign-ups gets a follow-up in the same format within 7 days.",
    "<b>Fix, then drop:</b> a series in the bottom three on sends per reach three weeks running is redesigned once, then dropped.",
    "<b>Test hooks weekly:</b> one Trial Reel pair a week; keep a list of winning openings.",
    "<b>Views alone never justify a format.</b> A format earns its slot with sends, follows or sign-ups.",
    "<b>Monthly:</b> a one-page learning memo and a Numbers Log snapshot.",
]

EXPERIMENTS = [
    ["#", "Hypothesis", "Test", "Pass if", "What we do with the answer"],
    ["H1", "Utility beats story for sign-ups: DTU This Week brings more sign-ups per 1,000 reached than the episodes",
     "6 weeks of pre-filled links per post", "Utility at least 2x the episodes",
     "Pass: episodes stay at one a week and utility grows. Fail: the journey gets more slots"],
    ["H2", "Founder-led street interviews beat scripted skits on sends per reach", "3 of each in weeks 2-5",
     "Street interviews at least 1.5x", "Keep the winner as the weekly campus format"],
    ["H3", "Hinglish hooks beat English hooks on skip rate at DTU", "6 Trial Reel pairs: same video, different first line",
     "Hinglish lower in at least 4 of 6", "Sets the default voice for hooks"],
    ["H4", "Collab posts with societies and creators reach at least 2x our solo posts", "Median reach, collab vs solo, over 6 weeks",
     "At least 2x", "Fail: change partners or formats before adding more collabs"],
]

# ---------------------------------------------------------------- 7. calendar
CALENDAR = [
    ["Week", "Content focus", "Episode", "What else is happening"],
    ["12-18 Oct", "Set-up: handle, account type, templates, forms, Drive, tracker, consent form. Start the capture habits. "
     "Shoot Ep 1 and two campus reels", "", "Brainstorm due Wed 14 Oct"],
    ["19-25 Oct", "Launch week: teasers while the account is private, then Ep 1 as the first public post at 5 pm on "
     "Fri 23 Oct; Game Night at 6 is filmed for the weekend reel", "Ep 1",
     "Task 4: creator recruiting starts; Task 2 v2: launch hour"],
    ["26 Oct-1 Nov", "DTU This Week #1 (the first Monday card); Ep 2 (the 29% model); the Founding Creators open call; "
     "first trial reels; first Street Questions", "Ep 2", "Task 4: 20 creators by 31 Oct"],
    ["2-8 Nov", "Ep 3; Diwali content (who's staying back at the hostels: Diwali night games)", "Ep 3",
     "Pilot campaigns from 1 Nov; Diwali Sun 8 Nov " + R(35)],
    ["9-15 Nov", "Ep 4; first Creator Spotlights", "Ep 4", "Pilot running"],
    ["16-22 Nov", "Ep 5 launch; bank six finished videos before exams", "Ep 5", "Pilot ends 21 Nov"],
    ["23 Nov-13 Dec", f"Exam mode: two banked posts a week plus Stories, no shoots. Window {A}: last year's end-terms ran from "
     f"late November into December {R(34)}; confirm when the 2026 date sheet is out", "",
     "Task 4 measures (22-30 Nov) and decides (1-7 Dec): film the decision"],
    ["Mid-Dec to early Jan", "Winter break: Ep 6 (pilot results); edit the Season 1 documentary; plan Season 2; Engifest prep",
     "Ep 6", ""],
    ["January", "Season 2 as the build allows; the “Get a friend for Engifest” campaign (Aditya's idea)", "Ep 7-11",
     "Episodes follow milestones, not dates"],
    ["February", "Engifest, our biggest content moment: Events Hub tie-in, Fest Content Squad (Task 4), an Engifest Lens",
     "Ep 12-15 if Events Hub is ready", "Engifest is usually in February; 1.5 lakh+ attended in 2020 " + R(29)],
]

# ---------------------------------------------------------------- 8. documenting
CAPTURE = [
    ["Habit", "Who", "When", "Takes", "Feeds"],
    ["<b>Build Log selfie:</b> “Day N. Today we... One number... Tomorrow...”", "Whoever did the most that day",
     "Daily", "30 s", "Stories (Aditya's 1-2 day updates); episodes"],
    ["<b>Meeting clip:</b> phone on a stand; the last minute is “what we decided”", "Meeting owner", "Every meeting",
     "1 min", "Episodes; decision records"],
    ["<b>Number screenshot:</b> first sign-up, first payment, analytics, rejection emails", "Whoever sees it",
     "When it happens", "10 s", "Numbers Log; Ep 24"],
    ["<b>Voice memo</b> straight after every pitch or interview", "Whoever pitched", "Right after", "1 min",
     "Ep 8's objection list; sales learning"],
    ["<b>B-roll:</b> campus, screens, whiteboards, late nights", "Producer-editor", "Shoot days", "10 min", "Every episode"],
    ["<b>Decision record:</b> 5 lines (decision, options, why, who, date)", "Content lead", "Big decisions", "5 min",
     "Episodes; the pitch deck story"],
    ["<b>Numbers snapshot</b>", "Numbers owner", "1st of each month", "15 min", "UniWize in Numbers; Ep 24"],
]

JOURNEY_LOG_COLS = ["Date", "Who", "What happened (one line)", "One number", "Good, bad or weird", "Clip link",
                    "Possible episode", "Private? (Y/N)"]
NUMBERS_LOG_COLS = ["Month", "Sign-ups (total)", "Activated sign-ups", "Weekly active users", "Instagram followers",
                    "Creators onboarded", "Creator earnings (Rs)", "Campaigns run", "Events listed", "RSVPs",
                    "Games played", "Sponsors", "Notes"]

DRIVE = [
    ["Folder", "What goes in it"],
    ["/00_Inbox", "Raw dumps from phones, named date_name_topic. Purged monthly once selects are made"],
    ["/Episodes/S1E01 ...", "Script, selected clips, final export, cover"],
    ["/Campus/2026-W43 ...", "Campus feed projects by week"],
    ["/Assets", "Logo, fonts, intro sting, cover and carousel templates, colour codes"],
    ["/Numbers", "Metric screenshots and monthly snapshots"],
    ["/Consent", "Consent form responses and take-down requests"],
    ["/Archive", "Selects only: the footage worth keeping for the season documentary and pitches"],
]

SHARE = [
    "User, creator, event and game counts, monthly",
    "What we tried and why; mistakes and fixes",
    "Creator earnings in total, with the creators' OK",
    "Our own prices and offers",
    "Rejections, with the business anonymised unless they agree",
]
DONT_SHARE = [
    "Clients' sales numbers or private terms",
    "Anyone's personal chats or contact details",
    "Partners before they are announced",
    "Numbers we can't back up",
    "Internal disagreements that name people",
    "Our full creator list or playbook: more useful to a copycat than to viewers",
]

# ---------------------------------------------------------------- 9. rules
RULES = [
    f"<b>Consent.</b> Written OK through a short Google Form from anyone identifiable, and a take-down within 24 hours if they "
    f"ask. Under-18s, which includes some first-years, appear only with a parent's OK {R(26)}.",
    f"<b>Disclosure.</b> If anything was paid, gifted or discounted, the label (Ad, Collaboration, Partnership, Free gift, "
    f"Employee) goes in the first line, plus Instagram's paid-partnership label. On video: up to 15 s, on screen for at least "
    f"3 s; 15 s to 2 min, for at least a third {R(25)}. This covers creators and ambassadors who post about UniWize for "
    f"credits, perks or featuring.",
    f"<b>Music.</b> Voice-led reels; Meta's sound library or other royalty-free tracks; no commercial songs in anything "
    f"promotional or sponsored {R(17)}.",
    f"<b>Originality.</b> No reposting other people's content. Memes only with our own twist. No other app's watermark {R(12)}.",
    "<b>Honesty.</b> Real numbers only; small is fine. Fake numbers kill trust on a campus where everyone talks (Task 2). "
    "Re-enactments are labelled as such.",
    f"<b>Permissions.</b> Ask the society or fest team before filming their event; ask before filming in classrooms, hostels "
    f"or the library; follow any college rules on filming ({A}: check with the Dean of Student Welfare office).",
    "<b>Safety.</b> No live location tags on Stories about individuals. Never film people who decline. Blur crowd faces if "
    "anyone objects.",
]

# ---------------------------------------------------------------- 10. pre-mortem
PREMORTEM = [
    ["#", "Cause of death", "How it happens", "What prevents it"],
    ["1", "<b>Posting stops at end-sems and never restarts</b>",
     "Exams, no shoots, no bank, three silent weeks, motivation drops, “we'll restart after Engifest”",
     "Six banked videos; exam mode; a named backup for every role; creators supply reels; the series follows milestones, so a pause doesn't break it"],
    ["2", "<b>Content eats the build</b>",
     "Content creeps past 30 hours a week, the product slips, and content is the first thing cut",
     "A cap of about 20 person-hours (4.3); creators supply reels; the ratio in 6.3 moves hours to whatever brings users"],
    ["3", "<b>Views, but no users</b>",
     "We chase trends; views come from outside DTU; sign-ups stay flat; the team stops believing in content",
     "Local hooks only; a tracked link per post; sign-ups as metric one; experiment H1"],
    ["4", "<b>The series becomes a diary</b>",
     "“Progress” episodes without stakes; views fall; episodes get skipped; the series dies around Ep 8",
     "A viewer question and a plan B for every episode; linked Reels; skip thin weeks; LinkedIn as the journey's main audience"],
    ["5", "<b>The face leaves</b>",
     f"One founder fronts everything, then gets busy or leaves; BeReal's views fell after its face left {R(20)}",
     "Two or three rotating faces from day one"],
    ["6", "<b>A consent or privacy incident</b>",
     "Someone appears without agreeing, or a screenshot leaks a name", "Consent form, blur rule, 24-hour take-down, the under-18 rule"],
    ["7", "<b>Muted audio or a copyright strike</b>", "Hit songs on promotional reels", "Voice-led reels, royalty-free tracks"],
]

# ---------------------------------------------------------------- 11. tools
TOOLS = [
    ["Need", "Tool", "Cost"],
    ["Edit video and captions", "Instagram Edits (CapCut is banned in India); auto-captions, checked by hand", "Free"],
    ["Covers, carousels, templates", "Canva", "Free plan"],
    ["Schedule", "Meta Business Suite (Instagram, Facebook), YouTube Studio, LinkedIn's scheduler", "Free"],
    ["Store and track", "Google Drive, Sheets and Forms, plus the companion spreadsheet", f"Free to 15 GB; 100 GB about Rs 130 a month {R(31)}"],
    ["Comment-to-DM", "By hand at first, then ManyChat", f"Free up to 1,000 contacts {R(27)}"],
    ["Roundup and fest Lens", "WhatsApp Channel for DTU This Week; Snap's Lens Studio for an Engifest Lens", "Free"],
    ["Microphone", "Wired lav mic, e.g. Boya BY-M1; our first buy if there is any budget", f"About Rs 800 {R(33)}"],
    ["Tripod", "Phone tripod with a clamp", f"A few hundred rupees ({A})"],
]

DECISIONS = [
    "Who is the content lead, with final say, and who is the backup?",
    "Which two or three people are the faces of Building UniWize?",
    "One handle for Instagram, YouTube and LinkedIn (Task 2 v2 suggests @uniwize.dtu), and which professional account "
    "type (see the music rules).",
    "Do the seasons follow Riyo's order (Creators Hub first), or swap to Community and Events first as Tasks 1 and 2 suggest? The series works either way.",
    "Do we use slot 6 for the Creators Hub pilot results?",
    "Hinglish or English as the default voice, or let experiment H3 decide?",
    "Budget: Rs 0, or about Rs 1,500 for a mic and a tripod?",
]

FIRST_WEEK = [
    ["Step", "Owner", "Time"],
    ["Answer the seven decisions above and name the content lead", "Whole team, Wednesday", "30 min"],
    [f"Set up one handle on Instagram, YouTube and LinkedIn and add the bio link list. Professional accounts can't be "
     f"private {R(36)}, so if we run Task 2 v2's private teaser, switch to professional at the 5 pm launch",
     "Distributor", "30 min"],
    ["Build the sign-up form with both source questions, and make pre-filled links for the first ten posts",
     "Numbers owner", "30 min"],
    ["Build the consent form: name, contact, an over-18 check, what they agree to, how to ask for a take-down",
     "Content lead", "20 min"],
    ["Create the Drive folders (8.4) and import the companion spreadsheet into Google Sheets", "Producer-editor", "20 min"],
    ["Make the Canva templates: episode cover, DTU This Week carousel, a 1-second intro sting", "Producer-editor", "2 h"],
    ["Create the WhatsApp Channel; ask five society heads or CRs whether they will forward DTU This Week", "Distributor",
     "45 min"],
    ["Collect this week's events for DTU This Week #1", "Writer", "1 h"],
    ["Start the habits: the first Build Log, a phone on a stand at meetings, the first Journey Log rows", "Everyone",
     "10 min a day"],
    ["Shoot Ep 1 and Street Questions #1 from the worked examples, plus one more campus reel; bank them for launch week",
     "Faces, producer-editor", "3-4 h"],
    ["Fill the October baseline row of the Numbers Log", "Numbers owner", "15 min"],
]

# ---------------------------------------------------------------- appendix
HOOKS = [
    ("DTU This Week", "11 things happening at DTU this week (number 7 is free food)."),
    ("DTU This Week", "Bored this weekend? That's on you. Everything on at DTU."),
    ("DTU This Week", "Events at DTU this week that nobody told you about."),
    ("Need 2 More", "Need 2 people for badminton at 7. Intermediate. Who's in?"),
    ("Need 2 More", "Friends cancelled? 14 people at DTU want to play tonight."),
    ("Need 2 More", "Beginner or intermediate: can you tell from one rally?"),
    ("Street Questions", "Who are you going to Engifest with? Wrong answers only."),
    ("Street Questions", "Rate the canteen's chole bhature out of 10."),
    ("Street Questions", "What's one thing DTU should have but doesn't?"),
    ("Street Questions", "First-years: what did nobody tell you about DTU?"),
    ("Street Questions", "Seniors: which app would you delete first?"),
    ("Campus POV", "POV: fest in 3 days and your society still has no editor."),
    ("Campus POV", "POV: you found out about the event after it ended."),
    ("Campus POV", "POV: your football group has 9 people and you need 10."),
    ("Campus POV", "Things DTU students say vs what they mean."),
    ("Creator Spotlight", "This 2nd-year edits better than most agencies. Watch."),
    ("Creator Spotlight", "She shot a whole fest on her phone. Here's how."),
    ("Creator Spotlight", "What a DTU creator charges for one reel (we asked)."),
    ("UniWize Solved It", "He needed a photographer in 6 hours. Here's what happened."),
    ("UniWize Solved It", "A society had no sponsor 10 days before their event. Then..."),
    ("Senior Recommends", "Best PG under Rs [X] near DTU, according to a 3rd-year."),
    ("Senior Recommends", "The gym near campus that seniors actually use."),
    ("Build Log", "Day 23 of building UniWize: the form broke at 1 a.m."),
    ("Build Log", "We got rejected [N] times this week. Here's the best one."),
    ("Build Log", "This is what Rs 0 marketing looks like."),
    ("Build Log", "We almost dropped this idea. Here's why we didn't."),
    ("Day in the Life", "A day running a startup at DTU, with a 9 a.m. lab."),
    ("UniWize in Numbers", "October at UniWize, in 6 numbers."),
    ("20-Second How-To", "How to find a badminton partner at DTU in 20 seconds."),
    ("20-Second How-To", "List your society's event in 30 seconds. Timer's on."),
]

CAPTION_TEMPLATE = [
    "<b>Line 1:</b> the hook again, in words. If anything was paid or gifted, the disclosure comes first.",
    "<b>Line 2:</b> one sentence of context.",
    "<b>Line 3:</b> one call to action with a keyword, for example “Comment GAME and we'll DM you the link.”",
    "<b>End:</b> two or three tags, for example #DTU #DelhiCollege #BuildingUniWize.",
]
BUILD_LOG_PROMPTS = [
    "What broke today, and how we fixed it",
    "One number that moved, and why",
    "Who we talked to, and the one line we remember",
    "A decision we made, and the option we dropped",
    "A rejection, read out loud with the name removed",
    "What surprised us",
    "What we're worried about this week",
    "What we're testing tomorrow",
]
CTAS = ["Comment GAME / CREATOR / EVENT", "Send this to your badminton friend", "Tag your society's social media head",
        "Form in our Story", "Vote in our Story poll", "Follow for Ep [N+1]", "Join the WhatsApp Channel"]

SOURCES = [
    (1, "Social Media Today, “Instagram shares algorithm insights” (Mosseri on watch time, likes and sends), 22 Jan 2025",
     "https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/"),
    (2, "Social Samosa, “Instagram adds Retention chart and Skip Rate as new performance metrics for reels”, 25 Aug 2025",
     "https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992"),
    (3, "RouteNote, “How to test Reels with non-followers on Instagram” (Trial Reels launch), 11 Dec 2024",
     "https://routenote.com/blog/how-to-test-reels-with-non-followers-on-instagram/"),
    (4, "Social Samosa, “Instagram limits number of hashtags to five per post”, 19 Dec 2025",
     "https://www.socialsamosa.com/news-2/instagram-hashtags-five-per-post-10923075"),
    (5, "Buffer, “How often should you post on Instagram? What data from 2 million posts tells us”, 13 Aug 2025",
     "https://buffer.com/resources/how-often-to-post-on-instagram/"),
    (6, "Socialinsider, “2026 Instagram organic benchmarks” (35M posts, Jan-Dec 2025), 20 Feb 2026",
     "https://www.socialinsider.io/blog/instagram-reels-benchmarks/"),
    (7, "Business Today, “Instagram head announces 3-minute Reels and new profile grid”, 21 Jan 2025; Social Media Today on "
        "Instagram's March 2025 Reels tips",
     "https://www.businesstoday.in/technology/news/story/instagram-head-announces-big-changes-3-minute-reels-and-new-look-for-profile-grid-461527-2025-01-21 ; "
     "https://www.socialmediatoday.com/news/instagram-reels-tips-3-minutes-unfiltered-nyc/741722/"),
    (8, "TechCrunch, “Instagram now lets creators link multiple reels in a series”, 21 Aug 2025",
     "https://techcrunch.com/2025/08/21/instagram-now-lets-creators-link-multiple-reels-in-a-series/"),
    (9, "PPC Land, YouTube Shorts view counting from 31 Mar 2025; PetaPixel, Shorts up to 3 minutes, 4 Oct 2024; AI-AP citing "
        "The Wrap, 200B daily Shorts views (Neal Mohan), 23 Jun 2025; ContentStudio, Shorts analytics guide, Oct 2026",
     "https://ppc.land/youtube-changes-how-shorts-views-are-counted-from-march-31/ ; "
     "https://petapixel.com/2024/10/04/youtube-shorts-expands-video-length-to-three-minutes/ ; "
     "https://www.ai-ap.com/publications/article/35198/trending-youtube-shorts-now-averages-200-billion.html ; "
     "https://contentstudio.io/blog/youtube-shorts-analytics-guide"),
    (10, "Sked Social, “The complete guide to Instagram collaboration posts [2026]”",
     "https://skedsocial.com/blog/instagram-collaboration-feature"),
    (11, "Kripesh Adwani, “How to use CapCut in India (2026)”; Social Samosa, “Instagram officially launches Edits app”, "
         "23 Apr 2025; Later, “Instagram Edits app”, 29 Apr 2025",
     "https://kripeshadwani.com/how-to-use-capcut-in-india/ ; "
     "https://www.socialsamosa.com/news-2/instagram-officially-launches-edits-app-8992677 ; https://later.com/blog/instagram-edits-app/"),
    (12, "TechCrunch, “Instagram restricts reach of content aggregators in new crackdown”, 30 Apr 2026",
     "https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/"),
    (13, "Storyboard18, LinkedIn India membership past 160M; Socialinsider, “2026 LinkedIn benchmarks” (1.3M posts, 2024-25); "
         "Ordinal, “The declining reach of LinkedIn company pages” (cites Refine Labs)",
     "https://www.storyboard18.com/brand-makers/linkedin-taps-indias-ai-savvy-workforce-as-membership-surges-past-160-million-80480.htm ; "
     "https://www.socialinsider.io/blog/linkedin-benchmark/ ; https://www.tryordinal.com/blog/the-declining-reach-of-linkedin-company-pages"),
    (14, "Meta, “WhatsApp Channels: here's everything you need to know”, 13 Sep 2023",
     "https://about.fb.com/news/2023/09/whatsapp-channels-heres-everything-you-need-to-know/"),
    (15, "Snap Newsroom, Snapchat India passes 250 million monthly active users, 2 Jul 2025",
     "https://newsroom.snap.com/india-mau-250m"),
    (16, "Rival IQ, “The 10 best practices for Instagram Reels”, citing a 2019 Verizon Media and Publicis Media study",
     "https://www.rivaliq.com/blog/best-practices-instagram-reels/"),
    (17, "Backstage, “Instagram creator vs business account”; Ambadar, “Using music features on Instagram for promotion can "
         "infringe copyright”, 26 Nov 2021",
     "https://www.backstage.com/magazine/article/instagram-creator-vs-business-account-79992/ ; "
     "https://ambadar.com/insights/copyright/using-music-features-on-instagram-for-promotion-can-infringe-copyright/"),
    (18, "Failory newsletter, “Lights, camera, Arc-tion”, 21 May 2024; Failory, “Building in public”",
     "https://newsletter.failory.com/p/lights-camera-arction ; https://www.failory.com/blog/building-in-public"),
    (19, "The Drum, “Duolingo's TikTok mastermind on its unhinged social strategy”, 25 Feb 2025",
     "https://www.thedrum.com/news/2025/02/25/duolingo-s-tiktok-mastermind-its-unhinged-social-strategy-and-killing-its-mascot"),
    (20, "Allen Yao, “The consumer app growth playbook”, updated 23 Dec 2024; The Ithacan, “Fizz hires IC students to market "
         "app on campus”, 20 Sep 2023",
     "https://allenyaoo.substack.com/p/the-consumer-app-growth-playbook ; "
     "https://theithacan.org/49642/news/fizz-hires-ic-students-to-market-app-on-campus/"),
    (21, "NapoleonCat, Instagram users in India, September 2026", "https://napoleoncat.com/stats/instagram-users-in-india/"),
    (22, "DataReportal, “Digital 2026: India”", "https://datareportal.com/reports/digital-2026-india"),
    (23, "Storyboard18, “Instagram's Adam Mosseri on India setting global benchmarks in social media habits”, 2 May 2025",
     "https://www.storyboard18.com/how-it-works/instagrams-adam-mosseri-on-india-setting-global-benchmarks-in-social-media-habits-64230.htm"),
    (24, "NIRF 2025, Delhi Technological University data sheet (13,189 students; 3,834 sanctioned intake in 2023-24)",
     "https://www.nirfindia.org/nirfpdfcdn/2025/pdf/Overall/IR-O-U-0098.pdf"),
    (25, "Mondaq, “ASCI releases final guidelines for influencer advertising on digital media” (effective 14 Jun 2021)",
     "https://www.mondaq.com/india/social-media/1076110/advertising-standards-council-of-india-asci-releases-final-guidelines-for-influencer-advertising-on-digital-media"),
    (26, "The Week (PTI), “Govt notifies DPDP Rules; implementation in phases over 12-18 months”, 14 Nov 2025; King Stubb and "
         "Kasiva, child data under the DPDP Act",
     "https://www.theweek.in/wire-updates/business/2025/11/14/del148-biz-dpdp-rules-ld-govt.html ; "
     "https://ksandk.com/data-protection-and-data-privacy/child-data-protection-under-dpdp-act-parental-consent-rules/"),
    (27, "Chatarmin, “ManyChat pricing”, updated 25 Sep 2026", "https://chatarmin.com/en/blog/manychat-pricing"),
    (28, "UniWize Creators Hub quantitative feasibility study (internal), Oct 2026", "/mnt/project-files/uniwise/creators-hub/"),
    (29, "Wikipedia, “Engifest”", "https://en.wikipedia.org/wiki/Engifest"),
    (30, "VideoProc, iPhone video size per minute (1080p30: about 60 MB HEVC, 130 MB H.264; 4K30: about 170 MB HEVC)",
     "https://www.videoproc.com/iphone-video-processing/iphone-video-size-per-minute.htm"),
    (31, "91mobiles, Google One storage plans in India (100 GB regular price Rs 130 a month); check the current price",
     "https://www.91mobiles.com/hub/?p=560450"),
    (32, "Y Combinator, “The application video”", "https://www.ycombinator.com/video/"),
    (33, "PriceBefore, Boya BY-M1 price history on Amazon India (Rs 809, Oct 2026)",
     "https://www.pricebefore.com/boya-bym1-omnidirectional-lavalier-condenser-microphone-20ft-audio-cable-black-m3257.html"),
    (34, "DTU Examination Branch, date sheets and notices for the Nov-Dec 2025 end-term exams",
     "https://exam.dtu.ac.in/DateSheet.htm"),
    (35, "timeanddate.com, Diwali 2026 (Sunday 8 November)", "https://www.timeanddate.com/holidays/india/diwali"),
    (36, "BGR, “What switching to a professional Instagram account actually does” (professional accounts can't be "
         "private), 4 Aug 2026", "https://www.bgr.com/2226912/switching-instagram-professional-explained/"),
]

INTERNAL_INPUTS = (
    "Internal inputs: Riyo's 25-video plan (two notebook photos), Aditya Kumar's handwritten answers (9 Oct 2026), the "
    "team proposal (UniWize.pdf), Task 3 v1, and the Task 1, 2 and 4 brainstorm PDFs in uniwise/brainstorm/."
)
