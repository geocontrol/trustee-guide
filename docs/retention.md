# Retention schedule: Trustee Guide

*Service rule 1 (`../CLAUDE.md`). One row per data store, including data we send elsewhere. Written 4 Dec 2026.*

**The short version:** the guide stores nothing about the people who use it. Its only store is a snapshot of public guidance. The two places a person's words can go are the request logs of whoever hosts it and, when written answers are switched on, Anthropic's API, which writes the answer.

**Job status:** ✓ in place · ◌ planned.

| Store | What it holds | Personal data? | Lawful basis | Retention | At the end | Job |
|---|---|---|---|---|---|---|
| `trustee_guide/corpus/guidance.json` | Snapshot of 11 Charity Commission publications, 181 sections | None (public guidance, Crown copyright, OGL v3) | n/a | Until the next refresh replaces it | Overwritten atomically by `ingest.py`. Git history keeps old snapshots, which is fine for public text | ◌ scheduled refresh |
| `trustee_guide/content.py` directory listings | Names, offers and links of organisations, with a checked date | None (organisations, not people) | n/a | Re-checked every 6 months | Flagged "may be out of date" after 6 months ✓, then fixed or removed by hand | ✓ flag · ◌ review reminder |
| Checklist ticks | Which checklist items a trustee has done | None we can see: kept in the trustee's own browser (localStorage) | n/a | Until they clear their browser | Never sent to us | n/a |
| Search terms and questions **on our side** | What a trustee typed | **Possibly personal**: someone may type a name or a situation | Legitimate interests (answering the question asked) | **Not stored.** Held in memory for the one request | Discarded when the response is sent. Sent as POST bodies, so they're not in URLs, access logs, browser history or Referer headers ✓. Errors log the failure type and request ID, never the question ✓ | ✓ by design |
| Questions **sent to Anthropic** (written answers) | The question, plus the guidance and our instructions | Possibly personal, as above | Legitimate interests. To be confirmed in a DPIA before real use | Under Anthropic's API data retention terms, not ours. Check the current terms, and ask about a zero-data-retention arrangement before a real pilot | Anthropic deletes in line with its terms | Out of our hands: **we tell users before they ask** ("Your question isn't saved. It is sent to Anthropic…") ✓ and ask them not to include names ✓ |
| Request logs (local `uvicorn`) | Method, path, status, IP | IP address | Legitimate interests (running the service) | 30 days. Locally they go to the terminal only and aren't written to disk | n/a locally | ◌ prune when hosted with stored logs |
| Request logs (Vercel demo) | As above, kept by Vercel | IP address | As above | Vercel's own log retention for the plan (short on Hobby) | Vercel deletes. The demo project is deleted after the event | ◌ delete project after the event (README) |
| Secrets: `.env` (`ANTHROPIC_API_KEY`), `.env.local` (Vercel token) | Credentials | None | n/a | While needed | Git-ignored and Vercel-ignored (`.env*`). Never logged. Revoke the API key after the event | ◌ revoke after the event |

## When this changes
The planned **mentor matching** (`docs/community.md`, step 3) adds accounts and profiles. Before it's built, this schedule needs rows for profiles (12 months inactive, warning first), matches (hard delete 12 months after ending), the audit log (12 months) and sign-in history (90 days), and rules 2.1–2.4 apply.
