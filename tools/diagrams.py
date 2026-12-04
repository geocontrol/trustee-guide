"""Draw the Trustee Guide's "How it works" diagrams as standalone SVG files.

Standard library only. Writes trustee_guide/static/diagrams/*.svg. The drawing
helpers are copied from supplier-checkup/tools/diagrams.py so the two projects'
diagrams look the same.

Solid boxes are built. Dashed boxes tagged PLANNED are designed but not built.
Inlined in /how-it-works they follow the page's light and dark colours.

Re-run after editing:  python3 -I tools/diagrams.py
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "trustee_guide" / "static" / "diagrams"

STYLE = """
.dg{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:14px}
.dg text{fill:var(--ink,#1d2433)}
.dg .bg{fill:var(--surface,#fff)}
.dg .t-muted{fill:var(--muted,#5d6475);font-size:12.5px}
.dg .t-head{font-weight:700;font-size:15px}
.dg .t-inv{fill:var(--brand-ink,#fff);font-weight:600}
.dg .t-strong{font-weight:600}
.dg .lbl{fill:var(--muted,#5d6475);font-size:12.5px;font-weight:600;paint-order:stroke;stroke:var(--surface,#fff);stroke-width:4px;stroke-linejoin:round}
.dg .box{fill:var(--surface,#fff);stroke:var(--brand,#1f5f5b);stroke-width:1.5}
.dg .box.planned{stroke:var(--muted,#5d6475);stroke-dasharray:6 4}
.dg .box.ok{fill:var(--ok-bg,#e6f4ec);stroke:var(--ok,#1e7a46)}
.dg .box.warn{fill:var(--warn-bg,#fdf3dc);stroke:var(--warn,#8a5a00)}
.dg .box.bad{fill:var(--bad-bg,#fbe7e5);stroke:var(--bad,#a3271f)}
.dg .box.fill{fill:var(--brand,#1f5f5b);stroke:none}
.dg .box.quiet{fill:var(--bg,#f7f6f2);stroke:var(--line,#e2dfd6)}
.dg .lane{fill:var(--accent,#e9f2f1)}
.dg .lane.alt{fill:var(--bg,#f7f6f2)}
.dg .edge{fill:none;stroke:var(--muted,#5d6475);stroke-width:1.6}
.dg .edge.tangle{stroke-width:1.1;opacity:.6}
.dg .rule{stroke:var(--line,#e2dfd6);stroke-width:1.5;stroke-dasharray:4 4}
.dg .head{fill:var(--muted,#5d6475)}
.dg .tag{fill:var(--warn-bg,#fdf3dc);stroke:var(--warn,#8a5a00);stroke-width:1}
.dg .tag-t{fill:var(--warn,#8a5a00);font-size:10.5px;font-weight:700;letter-spacing:.06em}
.dg .ok-t{fill:var(--ok,#1e7a46);font-weight:600}
.dg .warn-t{fill:var(--warn,#8a5a00);font-weight:600}
.dg .bad-t{fill:var(--bad,#a3271f);font-weight:600}
"""

LH = 18  # line height for multi-line labels


class Diagram:
    def __init__(self, name: str, w: int, h: int, title: str, desc: str):
        self.name, self.w, self.h, self.title, self.desc = name, w, h, title, desc
        self.parts: list[str] = []

    def text(self, x, y, label, cls="", anchor="middle"):
        lines = label.split("\n")
        y0 = y - (len(lines) - 1) * LH / 2 + 5  # +5 ≈ centre a 14px line on y
        spans = "".join(f'<tspan x="{x}" y="{y0 + i * LH:.1f}">{escape(s)}</tspan>' for i, s in enumerate(lines))
        self.parts.append(f'<text class="{cls}" text-anchor="{anchor}">{spans}</text>')

    def tag(self, x, y):
        self.parts.append(f'<rect class="tag" x="{x - 64}" y="{y - 9}" width="60" height="18" rx="9"/>')
        self.parts.append(f'<text class="tag-t" x="{x - 34}" y="{y + 4}" text-anchor="middle">PLANNED</text>')

    def box(self, x, y, w, h, label, cls="", planned=False, text_cls=""):
        cls = ("box " + cls + (" planned" if planned else "")).strip()
        self.parts.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>')
        self.text(x + w / 2, y + h / 2, label, text_cls)
        if planned:
            self.tag(x + w, y)

    def diamond(self, cx, cy, w, h, label, planned=False):
        pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
        self.parts.append(f'<polygon class="box{" planned" if planned else ""}" points="{pts}"/>')
        self.text(cx, cy, label)
        if planned:
            self.tag(cx + w / 2, cy - h / 2 + 4)

    def arrow(self, *pts, label=None, at=None, cls="edge", head=True):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        end = f' marker-end="url(#ah-{self.name})"' if head else ""
        self.parts.append(f'<path class="{cls}" d="{d}"{end}/>')
        if label:
            x, y = at
            self.text(x, y, label, "lbl")

    def lanes(self, heads: list[str], top=0):
        lw = self.w / len(heads)
        for i, h in enumerate(heads):
            self.parts.append(
                f'<rect class="lane{" alt" if i % 2 else ""}" x="{i * lw}" y="{top}" width="{lw}" height="{self.h - top}"/>')
            self.text(i * lw + lw / 2, top + 26, h, "t-head")

    def svg(self) -> str:
        n = self.name
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" class="dg" viewBox="0 0 {self.w} {self.h}" '
            f'role="img" aria-labelledby="{n}-t {n}-d">'
            f'<title id="{n}-t">{escape(self.title)}</title><desc id="{n}-d">{escape(self.desc)}</desc>'
            f"<style>{STYLE}</style>"
            f'<defs><marker id="ah-{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path class="head" d="M0,0 L10,5 L0,10 z"/></marker></defs>'
            f'<rect class="bg" width="{self.w}" height="{self.h}" rx="12"/>'
            + "".join(self.parts) + "</svg>\n"
        )


# ---------------------------------------------------------------- diagrams

def content_pipeline() -> Diagram:
    d = Diagram("content-pipeline", 960, 330, "From GOV.UK to the guide's pages",
                "The ingest script fetches 11 Charity Commission publications from the GOV.UK Content API and splits "
                "them into 181 citable sections, saved as a snapshot file in the repository. When the app starts it "
                "checks that every section our own content points to still exists. The pages combine our words "
                "(plain summaries, the checklist, the directory) with the Commission's words, quoted with a link "
                "and an updated date. Planned: a scheduled refresh that shows what changed for a person to review.")
    d.box(20, 50, 170, 64, "GOV.UK Content API\n11 publications")
    d.arrow((190, 82), (228, 82))
    d.box(230, 50, 190, 64, "ingest.py splits into\n181 sections with IDs")
    d.arrow((420, 82), (458, 82))
    d.box(460, 50, 200, 64, "corpus/guidance.json\nsnapshot, works offline", "fill", text_cls="t-inv")
    d.arrow((660, 82), (698, 82))
    d.box(700, 50, 240, 64, "On start: every ID our\ncontent cites must exist")
    d.box(230, 160, 190, 64, "Our words: content.py\nsummaries, checklist", "quiet")
    d.arrow((820, 114), (820, 150), (700, 150), (700, 190), (662, 190))
    d.arrow((420, 192), (458, 192))
    d.box(460, 160, 200, 64, "Pages: duties, checklist,\nsections, search, ask", "ok")
    d.text(560, 250, "“Our suggestion” is labelled as ours;", "t-muted")
    d.text(560, 268, "the Commission's words are quoted and linked", "t-muted")
    d.box(20, 160, 170, 64, "Scheduled refresh,\nchanges reviewed", planned=True)
    d.arrow((105, 160), (105, 116), cls="edge tangle")
    d.box(700, 200, 240, 64, "Corpus older than 6\nmonths flagged on pages", planned=True)
    return d


def ask_flow() -> Diagram:
    d = Diagram("ask-flow", 960, 420, "How a question is answered, and when it isn't",
                "A trustee types a question. It is sent in the body of the request, never in the address, and is "
                "never saved. If written answers are switched on, the app sends Claude, Anthropic's AI model, our "
                "rules, the 181 guidance sections as citable blocks, and the question. Claude must cite a section "
                "for every point, or reply NOT_COVERED. The app maps each citation back to a section in our corpus. "
                "If the answer is covered and cited, the trustee sees our AI summary with numbered links and the "
                "Commission's own words underneath. If not, they're told to ask their chair and shown matching "
                "sections from keyword search. If the service is off or fails, they get keyword search straight away.")
    d.box(20, 40, 170, 64, "Trustee asks\na question")
    d.arrow((190, 72), (228, 72), label="POST", at=(209, 58))
    d.box(230, 40, 190, 64, "Not in the URL,\nnever saved or logged", "quiet")
    d.arrow((420, 72), (458, 72))
    d.diamond(560, 72, 200, 76, "Answers\nswitched on?")
    d.arrow((660, 72), (698, 72), label="yes", at=(679, 58))
    d.box(700, 30, 240, 84, "Claude API (Anthropic)\nour rules + 181 sections\n(cached) + the question")
    d.arrow((820, 114), (820, 148))
    d.box(700, 150, 240, 64, "Answer with citations,\nor NOT_COVERED")
    d.arrow((700, 182), (622, 182))
    d.box(400, 150, 220, 64, "App maps each citation\nto a real section ID")
    d.arrow((510, 214), (510, 240))
    d.diamond(510, 280, 220, 80, "Covered and\ncited?")
    d.arrow((620, 280), (698, 280), label="yes", at=(659, 266))
    d.box(700, 250, 240, 100, "AI summary, labelled AI,\nwith numbered links +\nthe Commission's words", "ok")
    d.arrow((400, 280), (322, 280), label="no", at=(361, 266))
    d.box(100, 250, 220, 70, "“The guidance doesn't\ncover that: ask your chair”", "warn")
    d.arrow((210, 320), (210, 348))
    d.box(100, 350, 220, 54, "Matching sections from\nkeyword search", "quiet")
    d.arrow((560, 110), (560, 130), (40, 130), (40, 377), (98, 377), label="no, or the service fails", at=(300, 130))
    d.text(830, 380, "Planned: answers on the Vercel demo", "t-muted")
    d.text(830, 398, "need the key added there (confirm first)", "t-muted")
    return d


def community() -> Diagram:
    d = Diagram("community", 960, 300, "Three steps to trustees meeting trustees",
                "Step 1, built: a directory of networks, peer groups and mentoring, with no personal data. Each "
                "listing has a checked date and flags itself after six months. Step 2, planned: trustee circles, "
                "small peer groups run by partners such as CVSs, who hold the sign-ups, using the guide's duties as "
                "themes. Step 3, planned: mentor matching. This needs accounts, so every security rule applies; "
                "profiles are masked until both sides agree, and match records are deleted 12 months after a match ends.")
    d.lanes(["1. Find your people", "2. Trustee circles", "3. Mentor matching"])
    d.box(30, 60, 260, 64, "Directory: 5 checked\nlistings, filter by who")
    d.box(30, 140, 260, 64, "Each listing: checked date,\nflags itself after 6 months")
    d.box(30, 220, 260, 56, "No accounts, no\npersonal data", "ok")
    d.box(350, 60, 260, 64, "6–8 trustees, different\ncharities, monthly", planned=True)
    d.box(350, 140, 260, 64, "Run by partners (CVSs),\nwho hold the sign-ups", planned=True)
    d.box(350, 220, 260, 56, "Guide's duties as\nthe themes", planned=True)
    d.box(670, 60, 260, 64, "Mentor offers a skill;\nnew trustee asks", planned=True)
    d.box(670, 140, 260, 64, "Masked profiles; both\nagree before contact", planned=True)
    d.box(670, 220, 260, 56, "Accounts: audit, alerts,\ntimeouts (R2.x)", planned=True)
    d.arrow((290, 92), (348, 92), cls="edge tangle")
    d.arrow((610, 92), (668, 92), cls="edge tangle")
    return d


def cyber_layers() -> Diagram:
    d = Diagram("cyber-layers", 960, 350, "Cyber security: who does what, and which tool helps",
                "Three columns. The board asks who is responsible, whether cyber is on the risk register and "
                "whether there is an attack plan; the Trustee Guide's cyber pages cover this (built). Your charity "
                "does the day-to-day: training, checking payment requests, backups; a self check-up in Supplier "
                "Check-Up is planned. Your IT supplier shows evidence such as Cyber Essentials and restore tests; "
                "Supplier Check-Up covers this (built). Planned: a one-page board report that brings the charity's "
                "and the supplier's answers back to the board once a year.")
    d.lanes(["The board", "Your charity", "Your IT supplier"])
    d.box(30, 56, 260, 70, "Who's responsible? On the risk\nregister? Is there an attack plan?")
    d.box(30, 146, 260, 60, "Trustee Guide: the board's\nquestions + first 24 hours", "ok")
    d.box(350, 56, 260, 70, "Training, checking payment\nrequests, tested backups")
    d.box(350, 146, 260, 60, "Self check-up in\nSupplier Check-Up", planned=True)
    d.box(670, 56, 260, 70, "Cyber Essentials, restore\ntests, access, incidents")
    d.box(670, 146, 260, 60, "Supplier Check-Up:\nask once, share the answers", "ok")
    for x in (160, 480, 800):
        d.arrow((x, 126), (x, 144), cls="edge tangle")
    d.box(190, 262, 580, 60, "Board report: one page a year for trustees' papers", planned=True)
    d.arrow((480, 206), (480, 260))
    d.arrow((800, 206), (800, 292), (772, 292))
    d.arrow((190, 292), (160, 292), (160, 208))
    d.text(230, 245, "brings it back to the board", "lbl")
    return d


def incident_flow() -> Diagram:
    d = Diagram("incident-flow", 960, 320, "We've been attacked: the first 24 hours",
                "Straight away, stop the harm and tell the chair. The same day, report it to Report Fraud. "
                "Promptly, decide whether it caused or could cause significant harm or loss; if so, report a serious "
                "incident to the Charity Commission. If personal data was involved, the ICO usually needs telling "
                "within 72 hours. Then tell staff, funders and donors as needed, and review how it happened. Keep a "
                "record of what happened and when, from the start.")
    for x, label in ((95, "Straight away"), (260, "Same day"), (450, "Promptly"), (660, "Within 72 hours"), (865, "Afterwards")):
        d.text(x, 34, label, "t-muted")
    d.box(20, 60, 150, 64, "Stop the harm,\ntell the chair", "warn")
    d.arrow((170, 92), (188, 92))
    d.box(190, 60, 140, 64, "Report it to\nReport Fraud")
    d.arrow((330, 92), (363, 92))
    d.diamond(450, 92, 170, 84, "Significant harm\nor loss?")
    d.arrow((450, 134), (450, 168), label="yes", at=(470, 152))
    d.box(375, 170, 150, 56, "Serious incident\nreport: Commission")
    d.arrow((535, 92), (573, 92))
    d.diamond(660, 92, 170, 84, "Personal data\ninvolved?")
    d.arrow((660, 134), (660, 168), label="yes", at=(680, 152))
    d.box(585, 170, 150, 56, "Tell the ICO\n(UK GDPR)")
    d.arrow((745, 92), (788, 92))
    d.box(790, 60, 150, 64, "Tell people, then\nreview and fix")
    d.parts.append('<rect class="box quiet" x="20" y="252" width="920" height="40" rx="10"/>')
    d.text(480, 272, "Throughout: keep a record of what happened, and when", "t-strong")
    return d


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for make in (content_pipeline, ask_flow, community, cyber_layers, incident_flow):
        d = make()
        (OUT / f"{d.name}.svg").write_text(d.svg(), encoding="utf-8")
        print(f"wrote {d.name}.svg")


if __name__ == "__main__":
    main()
