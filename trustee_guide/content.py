"""The guide's structure and our own content.

Everything quoted on the site comes from the Charity Commission corpus and is
cited by section id. What lives here is ours: the duty structure, the
"questions to ask" and the checklist wording. Templates label it as such, so
nobody mistakes it for Commission guidance. Every id below is checked
against the corpus at startup (see guide.validate).
"""

import os

# Set to an empty string where Supplier Check-Up isn't reachable (e.g. the Vercel demo); the link is then hidden.
SUPPLIER_CHECKUP_URL = os.environ.get("SUPPLIER_CHECKUP_URL", "http://localhost:8077/guide") or None

DUTIES = [
    {
        "n": 1,
        "title": "Carry out your charity's purposes for the public benefit",
        "plain": "Everything the charity does should serve the purposes in its governing document, and benefit the public.",
        "summary": "cc3#ensure-your-charity-is-carrying-out-its-purposes-for-the-public-benefit",
        "detail": "cc3#ensure-your-charity-is-carrying-out-its-purposes-for-the-public-benefit-1",
        "related": ["purposes#focus-on-your-charitys-purposes", "purposes#public-benefit",
                    "purposes#drifting-into-activities-that-your-charity-is-not-set-up-to-do",
                    "campaigning#intro"],
        "ask": [
            "What are our charitable purposes, in plain words? Can I have a copy of the governing document?",
            "How does each of our main activities connect to those purposes?",
            "When did the board last check that we're delivering public benefit, and how?",
        ],
    },
    {
        "n": 2,
        "title": "Comply with your governing document and the law",
        "plain": "Follow your charity's own rules, and the laws that apply to it, not only charity law.",
        "summary": "cc3#comply-with-your-charitys-governing-document-and-the-law",
        "detail": "cc3#comply-with-your-charitys-governing-document-and-the-law-1",
        "related": ["purposes#use-your-charitys-governing-document",
                    "purposes#what-else-your-governing-document-says",
                    "purposes#other-laws-and-regulations", "safeguarding#intro"],
        "ask": [
            "What does our governing document say about meetings, quorum and appointing trustees, and are we following it?",
            "Which other regulators and laws apply to us? For example data protection (ICO), fundraising, employment, Ofsted or CQC.",
            "When was the governing document last reviewed?",
        ],
    },
    {
        "n": 3,
        "title": "Act in your charity's best interests",
        "plain": "Decide what's best for the charity, not for yourself or anyone else, and deal with conflicts of interest openly.",
        "summary": "cc3#act-in-your-charitys-best-interests",
        "detail": "cc3#act-in-your-charitys-best-interests-1",
        "related": ["conflicts#identify-conflicts-of-interest", "conflicts#declare-conflicts-of-interest-step-1",
                    "conflicts#check-that-any-trustee-payments-or-benefits-are-authorised",
                    "decisions#follow-the-principles"],
        "ask": [
            "Do we have a conflicts of interest policy and a register of interests? How do I declare mine?",
            "Does any trustee receive payment or another benefit from the charity, and is it properly authorised?",
            "How do we record our decisions and the reasons behind them?",
        ],
    },
    {
        "n": 4,
        "title": "Manage your charity's resources responsibly",
        "plain": "Look after the charity's money, property, people and data. Understand the risks and don't take undue ones.",
        "summary": "cc3#manage-your-charitys-resources-responsibly",
        "detail": "cc3#s7",
        "related": ["finances#protect-your-charitys-money", "finances#set-a-budget-and-follow-it",
                    "finances#manage-expenses-and-payments-to-trustees", "safeguarding#identify-and-manage-risks",
                    "cyber#reduce-the-risks-to-your-charity", "cyber#howtorespond"],
        # the Commission ties cyber security to this duty explicitly
        "cyber": "cyber#why-your-charity-is-at-risk-from-cyber-crime",
        "ask": [
            "What are our reserves, and do we have a reserves policy?",
            "What financial controls do we have? Who can authorise payments, and do they need two people?",
            "What are our biggest risks, including safeguarding, data and cyber, and who manages each one?",
        ],
        "supplier_checkup": True,
    },
    {
        "n": 5,
        "title": "Act with reasonable care and skill",
        "plain": "Use your skills and experience, take advice when you need it, and give the role the time it needs.",
        "summary": "cc3#act-with-reasonable-care-and-skill",
        "detail": "cc3#act-with-reasonable-care-and-skill-1",
        "related": ["decisions#get-the-information-you-need", "decisions#consider-getting-advice",
                    "decisions#plan-your-meetings", "cyber#guidance-for-small-charities"],
        "ask": [
            "What skills does the board have, and what's missing?",
            "When do we take professional advice, and who decides?",
            "Who looks after our IT and data, and how do we know they're doing it well?",
        ],
        "supplier_checkup": True,
    },
    {
        "n": 6,
        "title": "Ensure your charity is accountable",
        "plain": "Be able to show the charity is following the law and well run, to the regulator, funders and the people it serves.",
        "summary": "cc3#ensure-your-charity-is-accountable",
        "detail": "cc3#ensure-your-charity-is-accountable-1",
        "related": ["reporting#annual-return-report-and-accounts",
                    "reporting#dealing-with-serious-problems-and-reporting-them-to-us",
                    "reporting#charity-register-details-for-trustees-of-registered-charities-only"],
        "ask": [
            "When are our annual return and accounts due, and who prepares them?",
            "Have we had any serious incidents? Were they reported to the Commission?",
            "How do we report back to funders, members and the people we help?",
        ],
    },
]

# First 90 days. Wording is ours; each item cites where the requirement comes from.
CHECKLIST = [
    ("Before your first meeting", [
        ("eligible", "Check you're eligible to be a trustee and sign your charity's eligibility declaration",
         ["cc3#before-you-start---make-sure-you-are-eligible-to-be-a-charity-trustee", "cc3#disqualification"]),
        ("duties", "Read the six duties at a glance (about 10 minutes)",
         ["cc3#trustees-duties-at-a-glance", "welcome#understand-your-trustee-duties"]),
        ("govdoc", "Read your charity's governing document: its purposes, powers and meeting rules",
         ["welcome#understand-your-charitys-purposes", "purposes#use-your-charitys-governing-document"]),
        ("interests", "Declare any interests that could conflict with your role",
         ["conflicts#declare-conflicts-of-interest-step-1", "welcome#put-your-charitys-interests-first"]),
    ]),
    ("In your first month", [
        ("papers", "Read the papers before your first meeting and bring questions",
         ["welcome#attend-trustee-meetings"]),
        ("money", "Understand the budget, latest accounts and financial controls",
         ["welcome#find-out-how-your-charity-works", "finances#protect-your-charitys-money"]),
        ("policies", "Find out the charity's approach to risk, safeguarding, social media and trustee expenses",
         ["welcome#find-out-how-your-charity-works", "safeguarding#intro"]),
    ]),
    ("By 90 days", [
        ("decisions", "Understand how the board makes and records decisions",
         ["decisions#keep-records-from-the-start", "welcome#making-decisions-about-your-charity"]),
        ("reporting", "Know what the charity must send to the Commission, and when",
         ["welcome#what-charities-need-to-send-us", "reporting#annual-return-report-and-accounts"]),
        ("peer", "Have a coffee with a trustee from another charity: ask what they wish they'd known",
         []),
        ("cyber", "Ask who looks after cyber security, and whether there's a plan for an attack",
         ["cyber#why-your-charity-is-at-risk-from-cyber-crime", "cyber#howtorespond"]),
        ("register", "Check the Commission has been told you've joined as a trustee",
         ["welcome#what-charities-need-to-send-us", "reporting#charity-register-details-for-trustees-of-registered-charities-only"]),
        ("it", "Ask who looks after the charity's IT and data, and how the board knows it's done well",
         ["cyber#why-your-charity-is-at-risk-from-cyber-crime", "cc3#s7"]),
        ("cyberplan", "Check the charity has a plan for responding to a cyber attack, and knows who reports it",
         ["cyber#howtorespond", "cyber#how-to-report-cyber-crime"]),
    ]),
]

SOURCE_SHORT = {
    "cc3": "The essential trustee (CC3)",
    "cc3a": "Charity trustee: what's involved (CC3a)",
    "welcome": "Trustee welcome pack",
    "purposes": "5-minute guide: purposes and rules",
    "finances": "5-minute guide: finances",
    "conflicts": "5-minute guide: conflicts of interest",
    "decisions": "5-minute guide: making decisions",
    "reporting": "5-minute guide: what to send the Commission",
    "safeguarding": "5-minute guide: safeguarding",
    "campaigning": "5-minute guide: campaigning",
    "cyber": "Protect your charity from cyber crime",
}


# ---------------------------------------------------------------- connect

# "Find other trustees": networks, peer groups and mentoring run by other
# organisations. Every entry was checked against the provider's own pages on
# the date in `checked`; the wording is our summary, not theirs. Listings older
# than STALE_AFTER_DAYS are flagged "may be out of date". See docs/community.md.
# Not listed: Getting On Board (its site refused automated checks on 4 Dec 2026,
# so nothing could be confirmed).
STALE_AFTER_DAYS = 183

AUDIENCES = [
    ("trustee", "Any trustee"),
    ("chair", "Chairs"),
    ("under30", "Aged 30 and under"),
    ("wales", "In Wales"),
    ("joining", "Thinking of becoming a trustee"),
]

DIRECTORY = [
    {
        "key": "aoc",
        "name": "Association of Chairs",
        "kind": "Mentoring · peer events · community",
        "offer": "Matches first-time chairs with experienced chair mentors: six one-hour sessions over about six months, "
                 "mostly online. Runs peer events online and in person, with chair-only and trustee-only spaces, and a "
                 "members-only online community.",
        "who": "Mentoring is for active first-time chairs. Events and community are for chairs and trustees.",
        "cost": "Membership (individual, whole board or federated). Prices not on the pages checked. Bursaries available.",
        "where": "UK · online and in person",
        "audiences": {"trustee", "chair"},
        "url": "https://associationofchairs.co.uk/community/",
        "links": [("Apply for a mentor (first-time chairs)", "https://associationofchairs.co.uk/community/apply-to-be-a-mentee/")],
        "sources": ["https://associationofchairs.co.uk/community/support-and-mentoring/",
                    "https://associationofchairs.co.uk/community/mentoring-for-chairs/",
                    "https://associationofchairs.co.uk/community/",
                    "https://associationofchairs.co.uk/join-the-association-of-chairs/"],
        "checked": "2026-12-04",
    },
    {
        "key": "ytm",
        "name": "Young Trustees Movement",
        "kind": "Peer community · training with mentoring",
        "offer": "Brings together current and aspiring trustees aged 30 and under. Board Boost is a three-month programme "
                 "of online evening sessions with 1:1 mentoring; the next cohort starts in early February 2027. An online "
                 "Young Trustees' Community Cafe starts on 9 December 2026.",
        "who": "Current and aspiring trustees aged 30 and under.",
        "cost": "Board Boost: £995 per person. Community Cafe cost not stated.",
        "where": "UK · online",
        "audiences": {"under30", "joining"},
        "url": "https://youngtrusteesmovement.org/",
        "links": [("Board Boost", "https://youngtrusteesmovement.org/board-boost/")],
        "sources": ["https://youngtrusteesmovement.org/", "https://youngtrusteesmovement.org/board-boost/"],
        "checked": "2026-12-04",
    },
    {
        "key": "wcva",
        "name": "WCVA Trustee Network",
        "kind": "Network · events",
        "offer": "A chance for trustees to meet peers, stay informed and get discounted training. For 2027 it plans a "
                 "quarterly newsletter, at least one webinar a quarter, and online and in-person networking each quarter. "
                 "It has more than 370 members.",
        "who": "Trustees of voluntary organisations in Wales.",
        "cost": "Free.",
        "where": "Wales · online and in person",
        "audiences": {"trustee", "chair", "wales"},
        "url": "https://wcva.cymru/wcva-trustee-network/",
        "links": [],
        "sources": ["https://wcva.cymru/join-our-trustee-network/"],
        "checked": "2026-12-04",
    },
    {
        "key": "reach",
        "name": "Reach Volunteering",
        "kind": "Trustee recruitment",
        "offer": "An online platform where charities advertise trustee and skills-based volunteer roles, plus a trustee "
                 "search service (TrusteeWorks). It announced a closure in September 2026, then reversed it three weeks "
                 "later with funding to the end of 2028.",
        "who": "People looking for a trustee role, and charities recruiting trustees.",
        "cost": "Not stated on the page checked.",
        "where": "UK · online",
        "audiences": {"joining"},
        "url": "https://reachvolunteering.org.uk/",
        "links": [],
        "sources": ["https://fundraising.co.uk/2026/09/23/reach-volunteering-reverses-closure-after-nine-funders-and-donors-unite-to-fund-it-to-2028/"],
        "checked": "2026-12-04",
    },
    {
        "key": "tweek",
        "name": "Trustees' Week (NCVO)",
        "kind": "Annual week of events",
        "offer": "A yearly week in November of webinars, learning and resources for trustees and the people who recruit "
                 "them, coordinated by NCVO. A good time to find events near you.",
        "who": "All trustees.",
        "cost": "Varies by event.",
        "where": "UK · online and in person",
        "audiences": {"trustee", "chair", "joining"},
        "url": "https://www.ncvo.org.uk/get-involved/trustees-week",
        "links": [],
        "sources": ["https://www.ncvo.org.uk/get-involved/trustees-week"],
        "checked": "2026-12-04",
    },
]


# ---------------------------------------------------------------- cyber: the board's job
# Who acts on each question. This is the Cyber Resilience Explainer's split, shared
# with Supplier Check-Up: board questions live here, "us" questions are the planned
# self check-up, supplier questions are Supplier Check-Up's bank.
CYBER_WHO = {
    "board": ("The board", "Trustees decide and check. This guide."),
    "us": ("Your charity", "Staff, volunteers and trustees do it day to day. A self check-up in Supplier Check-Up is planned."),
    "supplier": ("Your IT supplier", "If someone runs your IT, ask them, with evidence. Supplier Check-Up."),
}

# Our wording ("Our suggestion"), each tied to the Commission sections that back it.
CYBER_BOARD = [
    {"key": "owner", "who": "board",
     "q": "Who on the board is responsible for cyber security, and who does the day-to-day work?",
     "good": "A named trustee keeps an eye on it, and a named person (staff, volunteer or supplier) does the work and reports to the board.",
     "red": "\"The IT company handles all that.\" You can hand over the work, but the board stays responsible.",
     "refs": ["cyber#why-your-charity-is-at-risk-from-cyber-crime"]},
    {"key": "risk", "who": "board",
     "q": "Is cyber crime on our risk register, and when did the board last talk about it?",
     "good": "It's on the register with an owner, and the board reviews it at least once a year.",
     "red": "Nobody can remember it ever being on an agenda.",
     "refs": ["cyber#why-your-charity-is-at-risk-from-cyber-crime", "cyber#reduce-the-risks-to-your-charity"]},
    {"key": "people", "who": "us",
     "q": "What should trustees, staff and volunteers do with a suspicious email, and have they had any training?",
     "good": "Everyone knows who to tell, and has done the NCSC's free 30-minute training or similar.",
     "red": "Volunteers use personal email for charity work, and nobody has had any training.",
     "refs": ["cyber#reduce-the-risks-to-your-charity", "cyber#phishing", "cyber#training-for-small-charities"]},
    {"key": "payments", "who": "us",
     "q": "If someone emails asking to change bank details or make an urgent payment, how do we check it's real?",
     "good": "A call to a number we already hold, and a second person approves.",
     "red": "One person can change payee details on the strength of an email.",
     "refs": ["finances#protect-your-charitys-money", "cyber#impersonation"]},
    {"key": "backup", "who": "us",
     "q": "If we lost our computers or accounts tomorrow, could we keep going? When were our backups last tested?",
     "good": "Backups are kept separately, and someone has actually restored from them in the last year.",
     "red": "\"We back up\", but nobody has ever tried a restore.",
     "refs": ["cyber#guidance-for-small-charities"]},
    {"key": "supplier", "who": "supplier",
     "q": "If a supplier runs our IT, what evidence have we seen that they do it well?",
     "good": "A current Cyber Essentials certificate, a recent restore test, and clear answers on access and incidents.",
     "red": "We've never asked, or we only have their word for it.",
     "refs": ["cyber#why-your-charity-is-at-risk-from-cyber-crime"], "checkup": True},
    {"key": "plan", "who": "board",
     "q": "Do we have a plan for a cyber attack: who reports it, who tells the chair, and who keeps the record?",
     "good": "A one-page plan everyone can find, with names, and it has been practised once.",
     "red": "We'd work it out on the day.",
     "refs": ["cyber#howtorespond"], "incident": True},
]

# "We've been attacked": the first 24 hours. Steps are ours; every one cites the guidance.
CYBER_INCIDENT = [
    {"when": "Straight away", "step": "Act quickly to stop further harm",
     "detail": "Stay calm and follow your plan. Disconnect affected devices, change passwords on affected accounts, and call your IT supplier if you have one.",
     "refs": ["cyber#howtorespond", "reporting#dealing-with-serious-problems-and-reporting-them-to-us"]},
    {"when": "Straight away", "step": "Tell the chair",
     "detail": "Your plan should say who needs to be told. The chair should always know.",
     "refs": ["cyber#howtorespond"]},
    {"when": "From the start", "step": "Keep a record of what happened, and when",
     "detail": "Times, what people saw, what you did. You'll need it for every report below.",
     "refs": ["cyber#howtorespond"]},
    {"when": "Same day", "step": "Report it to Report Fraud",
     "detail": "Report all attacks, even ones that did no harm. You get advice, and other charities learn from it.",
     "refs": ["cyber#how-to-report-cyber-crime"]},
    {"when": "Promptly", "step": "Decide if it's a serious incident for the Charity Commission",
     "detail": "If it caused, or could cause, significant harm or loss to the charity or the people it helps, report it to the Commission promptly. The trustees are responsible, even if someone else files it.",
     "refs": ["reporting#dealing-with-serious-problems-and-reporting-them-to-us", "cyber#how-to-report-cyber-crime"]},
    {"when": "Within 72 hours", "step": "If personal data was involved, consider the ICO",
     "detail": "Under UK data protection law, a personal data breach must be reported to the Information Commissioner's Office within 72 hours of finding out, unless it's unlikely to put anyone at risk. The ICO's own guidance helps you decide.",
     "refs": ["reporting#other-sources-of-help-to-support-trustees"],
     "link": ("ICO: report a breach", "https://ico.org.uk/for-organisations/report-a-breach/"),
     "outside": True},
    {"when": "Within days", "step": "Tell the right people",
     "detail": "Plan what to say, and to whom: staff, volunteers, funders, donors. Contact the police if there's been a suspected crime.",
     "refs": ["reporting#dealing-with-serious-problems-and-reporting-them-to-us"]},
    {"when": "Afterwards", "step": "Find out how it happened, and fix it",
     "detail": "Review what went wrong and what would stop it happening again. Bring it to the next board meeting.",
     "refs": ["cyber#howtorespond", "reporting#dealing-with-serious-problems-and-reporting-them-to-us"]},
]
