"""Ask a question, get an answer from the Charity Commission guidance, with citations.

How it stays honest:
- Claude sees only our corpus: one citable block per guidance section.
- Every claim in the answer must carry a citation. Citations come back as block
  positions, which we map to section IDs ourselves, so a citation can only ever
  point at a section that really exists in the corpus.
- If the guidance doesn't cover the question, or the answer comes back with no
  citations, we don't show it. We say "ask your chair" and offer keyword search.

Privacy (service rule 1.2): questions may contain personal details, so they are
never stored or logged here. They are sent to Anthropic's API to be answered; see
docs/retention.md for what that means.
"""
import os
import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

from markupsafe import Markup

from .guide import Corpus, render_text

MODEL = "claude-opus-5-5"
MAX_QUESTION = 500
NOT_COVERED = "NOT_COVERED"
RATE_LIMIT_PER_MIN = 20
# Shown on /ask so nobody has to type in a demo. The last one should get "ask your chair".
EXAMPLES = [
    "Can I be paid for being a trustee?",
    "What should we do if our charity's email is hacked?",
    "What happens if I miss board meetings?",
    "What colour should our charity's logo be?",
]  # whole app: a cost guard for a public demo, not per person

SYSTEM = f"""You answer questions from new charity trustees in England and Wales.

Use ONLY the Charity Commission guidance in the documents provided. Do not use anything else you know, even if you are confident it is true.

- Answer in plain English, in 2 to 5 short paragraphs or a short list. Write for a volunteer who is new to being a trustee.
- Support every factual sentence with a citation from the documents.
- If the documents do not answer the question, or only touch on it, reply with exactly {NOT_COVERED} and nothing else. Do not guess, and do not answer from general knowledge.
- If the question asks for legal, financial or safeguarding advice about a specific situation, explain what the guidance says in general, and end by saying the trustee should talk to their chair, and take professional advice or contact the Charity Commission where the guidance says so.
- Never ask for, or repeat back, names or personal details."""


@dataclass
class Citation:
    n: int
    section_id: str
    title: str
    source_title: str
    quote: str


@dataclass
class Answer:
    status: str  # answered | not_covered | unavailable
    parts: list[tuple[str, list[int]]] = field(default_factory=list)  # (text, citation numbers)
    citations: list[Citation] = field(default_factory=list)
    note: str = ""

    def html(self) -> Markup:
        """Claude writes light markdown; render it with the guide's own renderer, then
        turn citation markers into numbered links. render_text escapes everything,
        so model output can't inject HTML."""
        text = "".join(t + "".join(f"[[c{n}]]" for n in nums) for t, nums in self.parts)
        out = re.sub(r"\[\[c(\d+)\]\]",
                     r'<sup><a class="cn" href="#c\1" aria-label="source \1">[\1]</a></sup>', str(render_text(text)))
        return Markup(out)


def _load_dotenv() -> None:
    """Read ANTHROPIC_API_KEY from trustee-guide/.env if it isn't already set.
    The file is gitignored and vercelignored (.env*). Only that one key is read."""
    if os.environ.get("ANTHROPIC_API_KEY"):
        return
    path = Path(__file__).resolve().parent.parent / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        key, _, value = line.strip().partition("=")
        if key.strip() == "ANTHROPIC_API_KEY" and value.strip():
            os.environ["ANTHROPIC_API_KEY"] = value.strip().strip('"').strip("'")


_load_dotenv()


def enabled() -> bool:
    return bool(os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"))


class _Limiter:
    def __init__(self, per_min: int):
        self.per_min, self.calls, self.lock = per_min, [], threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()
            self.calls = [t for t in self.calls if now - t < 60]
            if len(self.calls) >= self.per_min:
                return False
            self.calls.append(now)
            return True


_limiter = _Limiter(RATE_LIMIT_PER_MIN)


def build_documents(corpus: Corpus) -> tuple[list[dict], list[list[str]]]:
    """One custom-content document per guidance publication, one block per section.

    Returns the document blocks and index[doc][block] -> section id, which is how
    citations are mapped back to the corpus. The list is built in corpus order, so
    the request prefix is byte-identical every time and the prompt cache holds.
    """
    docs, index = [], []
    for src in corpus.raw["sources"]:
        sections = [s for s in corpus.raw["sections"] if s["source"] == src["key"]]
        if not sections:
            continue
        docs.append({
            "type": "document",
            "source": {"type": "content", "content": [
                {"type": "text", "text": f"{s['title']}\n\n{s['text']}"} for s in sections
            ]},
            "title": src["title"],
            "context": "Charity Commission for England and Wales guidance. Crown copyright, Open Government Licence v3.0.",
            "citations": {"enabled": True},
        })
        index.append([s["id"] for s in sections])
    # cache the whole corpus: every question shares it (~28k tokens)
    docs[-1]["cache_control"] = {"type": "ephemeral"}
    return docs, index


_docs_cache: dict[int, tuple[list[dict], list[list[str]]]] = {}


def ask(corpus: Corpus, question: str) -> Answer:
    question = question.strip()[:MAX_QUESTION]
    if not enabled():
        return Answer("unavailable", note="The question-answering service isn't switched on here.")
    if not _limiter.allow():
        return Answer("unavailable", note="Lots of people are asking at once. Please try again in a minute.")

    import anthropic  # imported late so the guide still starts without the SDK configured

    docs, index = _docs_cache.setdefault(id(corpus), build_documents(corpus))
    client = anthropic.Anthropic()
    try:
        # Server-side fallback: if Opus 5.5 declines, the API retries on a suitable model.
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=16000,
            system=SYSTEM,
            output_config={"effort": "medium"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            messages=[{"role": "user", "content": [*docs, {"type": "text", "text": question}]}],
        ) as stream:
            msg = stream.get_final_message()
    except anthropic.AuthenticationError:
        return Answer("unavailable", note="The service's API key isn't valid.")
    except anthropic.RateLimitError:
        return Answer("unavailable", note="The service is busy. Please try again in a minute.")
    except (anthropic.APIStatusError, anthropic.APIConnectionError) as e:
        # log the kind of failure and request id only, never the question (R1.2)
        print(f"qa: {type(e).__name__} request_id={getattr(e, 'request_id', None)}")
        return Answer("unavailable", note="The service couldn't be reached.")

    if msg.stop_reason == "refusal":
        return Answer("not_covered")
    return to_answer(msg, corpus, index)


def to_answer(msg, corpus: Corpus, index: list[list[str]]) -> Answer:
    text_blocks = [b for b in msg.content if b.type == "text"]
    full = "".join(b.text for b in text_blocks).strip()
    if not full or full.startswith(NOT_COVERED):
        return Answer("not_covered")

    ans = Answer("answered")
    seen: dict[tuple[str, str], int] = {}
    for b in text_blocks:
        nums = []
        for c in b.citations or []:
            if c.type != "content_block_location":
                continue
            try:  # validate against the corpus: the block must exist in the index we sent
                sid = index[c.document_index][c.start_block_index]
            except IndexError:
                continue
            key = (sid, c.cited_text.strip())
            if key not in seen:
                s = corpus.get(sid)
                seen[key] = len(ans.citations) + 1
                ans.citations.append(Citation(seen[key], sid, s["title"], corpus.sources[s["source"]]["title"],
                                              c.cited_text.strip().removeprefix(s["title"]).strip()))
            if seen[key] not in nums:
                nums.append(seen[key])
        ans.parts.append((b.text, nums))
    if not ans.citations:
        # an answer that cites nothing isn't from the guidance: don't show it
        return Answer("not_covered")
    return ans
