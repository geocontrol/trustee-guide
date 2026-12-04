# Trustee Guide: your first 90 days as a trustee

Built at Charity Tools Hack Day #1 (Newspeak House, 4 Dec 2026) for the *Trustee Onboarding Guide* challenge.

New trustees get a pile of Charity Commission printouts and are left to work it out. This turns the Commission's own guidance into a short, searchable guide:

- **Start here:** what a trustee is and the six duties, each in a sentence.
- **One page per duty:** the Commission's 2026 "at a glance" summary, questions to ask at your first board meeting, the full guidance, and related 5-minute guides.
- **First 90 days checklist:** based on the Commission's welcome pack. Ticks are saved in the browser.
- **Ask a question** (`/ask`): a written answer from the guidance only, using Claude (`claude-opus-5-5`). Every point links to the section it came from, with the Commission's own words underneath. If the guidance doesn't cover it, the guide says so and suggests asking your chair. Labelled as AI. Needs an API key; without one it falls back to search.
- **Search** across all 181 sections of guidance. Works offline.
- **Cyber security: the board's job** (`/cyber`): seven questions for the board, the charity and its IT supplier, each with a good answer, a red flag and the Commission's guidance. Plus **We've been attacked** (`/cyber/incident`): the first 24 hours in 8 cited steps. This is the Cyber Resilience Explainer's board layer; see the workspace's `docs/cyber.md`.
- **How it works** (`/how-it-works`): diagrams of where the words come from, how a question is answered, and the planned community steps.
- **Find other trustees** (`/connect`): a small example directory of networks, peer groups and mentoring (Association of Chairs, Young Trustees Movement, WCVA, Reach Volunteering, Trustees' Week), filtered by who it's for. Each entry was checked against the provider's own pages and shows the date. It's flagged "may be out of date" after 6 months. Every duty page has a "Talk it through" box, and the checklist has a "coffee with a trustee from another charity" item. Scope: `docs/community.md`.
- **Citations everywhere:** every quoted passage links to its section, then to GOV.UK, with its "last updated" date.

Anything we wrote ourselves (duty one-liners, questions, checklist wording) is labelled **"Our suggestion"** so it can't be mistaken for Commission guidance. This is guidance, not legal advice, and it covers England and Wales only.

- **Slides** (`/slides`, linked in the menu): an 18-slide walkthrough of both apps, with diagrams and screenshots of the fictional demo data. Arrow keys to move, F for full screen. Built by the hack-day workspace's `slides/build.py`; the same file is in both apps.

## Run it
```bash
uv run uvicorn trustee_guide.main:app --port 8078 --reload
# open http://localhost:8078
```
Duties 4 and 5 link to Supplier Check-Up (sister repo).

**Written answers (optional).** Put your key in `trustee-guide/.env` (git-ignored and Vercel-ignored), as one line: `ANTHROPIC_API_KEY=...`. Or export it, or sign in with `ant auth login`. Then restart the app. Without a key, "Ask a question" shows matching sections from search instead. The request uses `claude-opus-5-5` with server-side refusal fallback on, and caches the guidance part of the prompt. The guide caps itself at 20 questions a minute as a cost guard. Set `SUPPLIER_CHECKUP_URL` if it isn't on `http://localhost:8077/guide`.

## Tests
```bash
uv run pytest -q
```
9 tests. They never call the Claude API: answers are faked, so tests are free and run offline. They check that every section is sent once, every ID our content cites exists, citations can only map to real sections, uncited answers become "ask your chair", model output can't inject HTML, search terms aren't read from URLs, and Ask falls back to search without a key.

## The corpus
`trustee_guide/corpus/guidance.json` is a committed snapshot of CC3, CC3a, the welcome pack, the seven 5-minute guides and *Protect your charity from cyber crime*, taken from the GOV.UK Content API. It has 181 sections and about 22.4k words. Each section has a citation id (`cc3#act-in-your-charitys-best-interests`), a deep link and a last-updated date. To refresh it:
```bash
uv run python -m trustee_guide.ingest            # all-or-nothing: a failed fetch leaves the snapshot alone
uv run python -m trustee_guide.ingest --dry-run
```
On startup the app checks that every section id cited in `content.py` exists in the corpus. If a refresh renames a section, the app fails loudly rather than showing a broken link.

Contains public sector information licensed under the Open Government Licence v3.0.

## Layout
```
trustee_guide/ingest.py    GOV.UK Content API → corpus/guidance.json
trustee_guide/content.py   our content: duty structure, questions to ask, checklist (all cited by id)
trustee_guide/guide.py     corpus loading, citation validation, rendering, search
trustee_guide/qa.py        Q&A: Claude API with citations mapped back to corpus section IDs
tools/diagrams.py          draws the How it works diagrams: python3 -I tools/diagrams.py
trustee_guide/main.py      routes
docs/scope.md              research and scope
docs/community.md          scope: networking, trustee circles and mentoring (next idea)
docs/decisions.md          decision log
docs/retention.md          retention schedule
```

## Licence
- **Our code and our own content** (duty summaries in our words, "questions to ask", the checklist wording and the "Find other trustees" listings): MIT, see `LICENSE`.
- **The Charity Commission guidance** in `trustee_guide/corpus/guidance.json` is Crown copyright, reused under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The MIT licence doesn't apply to it. Anyone reusing it must keep the attribution: "Contains public sector information licensed under the Open Government Licence v3.0."

## Demo deployment (Vercel)
A demo copy runs at **https://trustee-guide.vercel.app**, first deployed 12:03 and last redeployed 16:14, 4 Dec 2026. It is a demo instance, not a live service. **Live demos are given from a laptop**, where written answers are switched on; this copy is a backup and for sharing afterwards.
- **Written answers are off on the demo:** no API key is set there, so "Ask a question" shows matching sections from search. Search and questions use POST there too.
- **Locked:** Vercel Authentication covers every URL (`ssoProtection: all`), so only members of the Vercel team can open it. For anyone else, create a share link (`get_access_to_vercel_url` in the Vercel connector, or the Share button in the dashboard). Links expire after 23 hours.
- **Deploy:** `npx vercel deploy --prod --env SUPPLIER_CHECKUP_URL=`. The empty `SUPPLIER_CHECKUP_URL` hides the link to Supplier Check-Up, which only runs locally.
- **Uploads:** `.vercelignore` keeps `.venv/`, `docs/`, `.env*` and `.vercel/` out. `vercel link` writes a short-lived token to `.env.local`; it's git-ignored and must never be committed.
- **Tear down after the event:** delete the project in the Vercel dashboard (Settings → Delete project), in line with retention rule 1.1.

## Status against the service rules
Rules: `../CLAUDE.md` (hack-day workspace). Status at 13:10, 4 Dec 2026:

| Rule | Status | Note |
|---|---|---|
| 1 Retention schedule | ✓ | `docs/retention.md`: the corpus, directory, checklist ticks (browser only), search terms and questions (not stored), questions sent to Anthropic, request logs, secrets |
| 1.1 Hard deletes | n/a | No user data is stored on the server |
| 1.2 Log pruning | ✓ for our logs | Search terms and questions are sent as POST bodies, so they're not in URLs or access logs. Errors log the failure type and request ID, never the question. **Questions sent to Anthropic** are kept under Anthropic's terms, not ours: users are told before they ask, and asked not to include names |
| 1.3 Media and temp cleanup | n/a | No uploads. The ingester writes a `.tmp` file and renames it atomically |
| 1.4 Data masking | ✓ | No personal data. Checklist ticks stay in the browser (localStorage) |
| 1.5 Cold storage archiving | n/a | — |
| 2.1–2.4 Audit log, login alerts, session timeouts, activity history | n/a for now | No accounts. **They become required** as soon as the planned chair/clerk view or charity-pack upload adds accounts. Q&A follows 1.2: questions aren't stored or logged |
