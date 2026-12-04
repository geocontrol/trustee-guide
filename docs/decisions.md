# Decisions: Trustee Guide

| Time | Decision | Why |
|---|---|---|
| 11:15 | Scope the Trustee Onboarding Guide (`docs/scope.md`) | Strong pitch in the room; source material is open (OGL) and machine-readable; links to Supplier Check-Up via duties 4 and 5 |
| 11:15 | For Q&A: full guidance in the prompt, no vector database | Corpus is ~20–25k words; simpler and easier to trace answers to sources |
| 11:15 | For Q&A: answers only from cited sources, refuses otherwise | Legal-adjacent content; trustees must not mistake it for advice |
| 11:20 | Commit a JSON snapshot of the guidance rather than fetch at runtime | Demo works offline; OGL permits it; refresh with one command |
| 11:20 | Section ids = `<source>#<GOV.UK anchor>` | Stable, human-readable citations that map straight to a deep link |
| 11:20 | Ingestion is all-or-nothing | A partial fetch must never silently shrink the guide |
| 11:27 | Split `<h4 id>` headings into their own sections | GOV.UK nests CC3's duty 1 summary as an h4 inside 2.1 (eligibility); merging it would mis-cite |
| 11:27 | Duty summaries from CC3 §2 "at a glance" (Sep 2026), not CC3a (2018) | Same six duties, current text |
| 11:27 | Label all of our own content "Our suggestion" | Clear line between Commission guidance and hack-team opinion |
| 11:27 | Validate every cited id at startup | A corpus refresh must not silently break citations |
| 11:27 | Checklist ticks in localStorage, no accounts | Per-trustee convenience; no personal data stored server-side |
| 11:37 | Add the Commission's *Protect your charity from cyber crime* as an 11th source | Found while researching CAST. It ties cyber security to duty 4 in the regulator's own words: trustees can delegate it but stay responsible |
| 11:37 | Quote that section in full on duty 4, next to the Supplier Check-Up link | The link between the two projects should come from the regulator, not from us |
| 13:10 | Q&A sends the whole corpus (181 sections, ~28k tokens) as citable documents, cached; no retrieval step | Small enough to fit easily, so Claude sees all the guidance and nothing is missed by a bad search. Caching makes repeat questions cheap |
| 13:10 | Citations come back as block positions, which we map to section IDs ourselves | A citation can only ever point to a section that exists in our snapshot. An answer with no citations isn't shown |
| 13:10 | "Not covered" means "ask your chair" plus keyword results, never a best guess | A wrong confident answer about legal duties is worse than no answer |
| 13:10 | Search and questions sent as POST, never stored or logged | Keeps anything personal out of URLs, logs and browser history (rule 1.2) |
| 13:10 | `claude-opus-5-5`, medium effort, server-side refusal fallback on | Default model; fallback means a declined request is retried on another model rather than failing |
| 13:42 | Cyber Resilience Explainer as a shared content layer, not a third tool. Board and incident questions live here; supplier questions in Supplier Check-Up | Each question belongs to whoever acts on it: board, charity or supplier |
| 13:42 | The ICO 72-hour step is marked as coming from UK data protection law, not the Commission | The Commission's trustee guidance doesn't state it; we must not imply it does |
