"""Load the guidance corpus, render its light markdown, and search it."""

import json
from datetime import date
import re
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from markupsafe import Markup, escape

from . import content

CORPUS_PATH = Path(__file__).resolve().parent / "corpus" / "guidance.json"
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "can", "do", "does", "for", "from", "how", "i", "if", "in",
    "is", "it", "my", "of", "on", "or", "our", "should", "the", "to", "we", "what", "when", "who", "with", "you",
}


@dataclass
class Corpus:
    raw: dict

    @cached_property
    def sections(self) -> dict[str, dict]:
        return {s["id"]: s for s in self.raw["sections"]}

    @cached_property
    def sources(self) -> dict[str, dict]:
        return {s["key"]: s for s in self.raw["sources"]}

    def get(self, sid: str) -> dict:
        return self.sections[sid]

    def children(self, sid: str) -> list[dict]:
        """Sub-sections (h3/h4) that sit under an h2 section."""
        parent = self.sections[sid]
        return [s for s in self.raw["sections"]
                if s["source"] == parent["source"] and s["parent"] == parent["heading"]]

    def neighbours(self, sid: str) -> tuple[dict | None, dict | None]:
        same = [s for s in self.raw["sections"] if s["source"] == self.sections[sid]["source"]]
        i = next(i for i, s in enumerate(same) if s["id"] == sid)
        return (same[i - 1] if i else None, same[i + 1] if i + 1 < len(same) else None)


def load() -> Corpus:
    corpus = Corpus(json.loads(CORPUS_PATH.read_text(encoding="utf-8")))
    validate(corpus)
    return corpus


def validate(corpus: Corpus) -> None:
    """Every id our content cites must exist, or a refreshed corpus broke a link."""
    cited = []
    for d in content.DUTIES:
        cited += [d["summary"], d["detail"], *d["related"]]
        if "cyber" in d:
            cited.append(d["cyber"])
    for _, items in content.CHECKLIST:
        for _, _, refs in items:
            cited += refs
    for item in [*content.CYBER_BOARD, *content.CYBER_INCIDENT]:
        cited += item["refs"]
    for e in content.DIRECTORY:  # every listing needs a date and https links, or it can't be trusted
        date.fromisoformat(e["checked"])
        for url in [e["url"], *e["sources"], *(u for _, u in e["links"])]:
            if not url.startswith("https://"):
                raise RuntimeError(f"Directory entry {e['key']} has a non-https link: {url}")
    missing = sorted({sid for sid in cited if sid not in corpus.sections})
    if missing:
        raise RuntimeError("Guide content cites sections missing from the corpus: " + ", ".join(missing))


def section_url(sid: str) -> str:
    source, _, anchor = sid.partition("#")
    return f"/section/{source}/{anchor}"


def render_text(text: str) -> Markup:
    """Corpus text is light markdown: paragraphs, "- " list items, whole-line **headings**."""
    out, in_list = [], False
    for line in text.splitlines():
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{_inline(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("**") and line.endswith("**") and len(line) > 4:
            out.append(f"<h4>{escape(line[2:-2])}</h4>")
        elif line.strip():
            out.append(f"<p>{_inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return Markup("\n".join(out))


def _inline(s: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", str(escape(s)))


def terms(query: str) -> list[str]:
    words = re.findall(r"[a-z0-9]+", query.lower())
    return [w for w in words if len(w) > 1 and w not in STOPWORDS]


def search(corpus: Corpus, query: str, limit: int = 20) -> list[dict]:
    qs = terms(query)
    if not qs:
        return []
    results = []
    for s in corpus.raw["sections"]:
        title, text = s["title"].lower(), s["text"].lower()
        hits = {t: 3 * len(re.findall(rf"\b{re.escape(t)}", title)) + len(re.findall(rf"\b{re.escape(t)}", text))
                for t in qs}
        matched = sum(1 for v in hits.values() if v)
        if not matched:
            continue
        # sections matching every term rank above any partial match
        score = matched * 100 + sum(min(v, 10) for v in hits.values())
        results.append({"s": s, "score": score, "snippet": snippet(s["text"], qs)})
    results.sort(key=lambda r: -r["score"])
    return results[:limit]


def snippet(text: str, qs: list[str], width: int = 110) -> Markup:
    flat = text.replace("\n", " ").replace("**", "")
    m = re.search(r"\b(" + "|".join(map(re.escape, qs)) + ")", flat, re.I)
    start = max(0, m.start() - width) if m else 0
    piece = flat[start:start + 2 * width]
    html = str(escape(piece))
    html = re.sub(r"\b(" + "|".join(re.escape(str(escape(q))) for q in qs) + r")",
                  r"<mark>\1</mark>", html, flags=re.I)
    return Markup(("…" if start else "") + html + ("…" if start + 2 * width < len(flat) else ""))
