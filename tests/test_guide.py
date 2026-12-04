"""No test here calls the Claude API: answers are faked, so tests are free and offline."""
import sys
from pathlib import Path
from types import SimpleNamespace as N

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fastapi.testclient import TestClient  # noqa: E402

from trustee_guide import content, guide, qa  # noqa: E402
from trustee_guide.main import app  # noqa: E402

corpus = guide.load()
DOCS, INDEX = qa.build_documents(corpus)


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(qa, "enabled", lambda: False)  # never spend money in tests
    return TestClient(app)


def cite(doc, block, text="quoted words"):
    return N(type="content_block_location", document_index=doc, start_block_index=block,
             end_block_index=block + 1, cited_text=text)


def msg(*blocks):
    return N(content=list(blocks), stop_reason="end_turn")


# ---------- the corpus and our citations

def test_every_section_is_sent_once_and_every_id_is_real():
    sent = [sid for doc in INDEX for sid in doc]
    assert len(sent) == len(set(sent)) == len(corpus.sections)
    assert DOCS[-1]["cache_control"] == {"type": "ephemeral"}


def test_all_our_content_cites_real_sections():
    guide.validate(corpus)  # raises if any cited id is missing
    for item in [*content.CYBER_BOARD, *content.CYBER_INCIDENT]:
        assert item["refs"] and all(sid in corpus.sections for sid in item["refs"])


# ---------- Q&A: only cited answers from real sections are shown

def test_citations_map_back_to_corpus_sections():
    a = qa.to_answer(msg(N(type="text", text="Trustees can claim expenses.", citations=[cite(0, 5)])), corpus, INDEX)
    assert a.status == "answered" and a.citations[0].section_id == INDEX[0][5]


def test_citations_outside_the_corpus_are_dropped():
    a = qa.to_answer(msg(N(type="text", text="Made up.", citations=[cite(99, 0), cite(0, 9999)])), corpus, INDEX)
    assert a.status == "not_covered"  # nothing valid left, so nothing is shown


def test_uncited_or_not_covered_answers_become_ask_your_chair():
    assert qa.to_answer(msg(N(type="text", text="A confident guess.", citations=None)), corpus, INDEX).status == "not_covered"
    assert qa.to_answer(msg(N(type="text", text=qa.NOT_COVERED, citations=None)), corpus, INDEX).status == "not_covered"


def test_model_output_cannot_inject_html():
    a = qa.to_answer(msg(N(type="text", text="<script>alert(1)</script> **Bold**", citations=[cite(0, 0)])), corpus, INDEX)
    html = str(a.html())
    assert "<script>" not in html and "&lt;script&gt;" in html and "<strong>Bold</strong>" in html


# ---------- privacy: questions and searches stay out of URLs

def test_search_terms_are_not_taken_from_the_url(client):
    assert "1 section" not in client.get("/search?q=expenses").text
    assert "sections from" in client.post("/search", data={"q": "expenses"}).text


def test_ask_without_a_key_falls_back_to_search(client):
    page = client.post("/ask", data={"q": "Can I claim expenses?"}).text
    assert "couldn't write an answer" in page and "Sections that might help" in page


def test_pages_load(client):
    for url in ("/", "/ask", "/cyber", "/cyber/incident", "/checklist", "/connect", "/how-it-works", "/duties/4"):
        assert client.get(url).status_code == 200, url
