from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from . import content, guide

HERE = Path(__file__).resolve().parent

app = FastAPI(title="Trustee Guide")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")
templates.env.filters["md"] = guide.render_text
templates.env.globals.update(
    section_url=guide.section_url,
    source_short=content.SOURCE_SHORT,
    supplier_checkup_url=content.SUPPLIER_CHECKUP_URL,
)
corpus = guide.load()
templates.env.globals["corpus"] = corpus


def render(request: Request, name: str, **ctx):
    return templates.TemplateResponse(request, name, ctx)


@app.get("/")
def home(request: Request):
    return render(request, "home.html", duties=content.DUTIES, about=corpus.get("cc3a#about-charity-trustees"))


@app.get("/duties/{n}")
def duty(request: Request, n: int):
    if not 1 <= n <= len(content.DUTIES):
        raise HTTPException(404)
    d = content.DUTIES[n - 1]
    return render(
        request, "duty.html",
        d=d,
        summary=corpus.get(d["summary"]),
        detail=corpus.get(d["detail"]),
        children=corpus.children(d["detail"]),
        related=[corpus.get(sid) for sid in d["related"]],
        cyber=corpus.get(d["cyber"]) if "cyber" in d else None,
        prev=content.DUTIES[n - 2] if n > 1 else None,
        next=content.DUTIES[n] if n < len(content.DUTIES) else None,
    )


@app.get("/checklist")
def checklist(request: Request):
    total = sum(len(items) for _, items in content.CHECKLIST)
    return render(request, "checklist.html", groups=content.CHECKLIST, total=total)


@app.get("/search")
def search(request: Request, q: str = ""):
    return render(request, "search.html", q=q, results=guide.search(corpus, q) if q.strip() else None)


@app.get("/section/{source}/{anchor}")
def section(request: Request, source: str, anchor: str):
    sid = f"{source}#{anchor}"
    if sid not in corpus.sections:
        raise HTTPException(404)
    prev, nxt = corpus.neighbours(sid)
    return render(request, "section.html", s=corpus.get(sid), src=corpus.sources[source], prev=prev, next=nxt)


@app.get("/connect")
def connect(request: Request, who: str = ""):
    audiences = dict(content.AUDIENCES)
    if who and who not in audiences:
        raise HTTPException(404)
    today = date.today()
    entries = [
        {**e, "age_days": (today - date.fromisoformat(e["checked"])).days}
        for e in content.DIRECTORY if not who or who in e["audiences"]
    ]
    return render(request, "connect.html", entries=entries, who=who, audiences=content.AUDIENCES,
                  stale_after=content.STALE_AFTER_DAYS)


@app.get("/sources")
def sources(request: Request):
    return render(request, "sources.html")
