"""
Build the portfolio site (static HTML for GitHub Pages).

    python build_site.py      # writes index.html and one page per project into this folder

To add a project: add an entry to PROJECTS (newest first), put its screenshots in img/ and any
downloads in files/, then re-run. Each page is plain HTML; nothing else is needed to host it.
"""
from html import escape as e
from pathlib import Path

HERE = Path(__file__).parent
NAME = "Garrett Haefele"
EMAIL = "garretthaefele@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/garrett-haefele-cma/"
GITHUB = "https://github.com/garretthaefele"

PROJECTS = [
    {
        "slug": "contract-to-cash",
        "title": "Contract-to-Cash",
        "kind": "Agent",
        "tags": ["AI"],
        "tagline": "Usage billing, invoices, AR and collections for an ad marketplace, with an AI agent that reads new contracts and a person who approves them.",
        "stats": [("455", "invoices generated"), ("$28.2M", "billed, 12 months"), ("$884K", "past due surfaced"), ("6 / 6", "billing controls pass")],
        "hero": ("img/c2c-overview.jpg", "The live dashboard: AR aging, DSO trend and monthly billings, headed by the finding."),
        "card": ("img/c2c-collections.jpg", "Collections: a ready-to-send payment email for any past-due invoice."),
        "problem": [
            "Marketplaces that bill on usage with minimum commitments usually run billing out of spreadsheets. Contract terms get keyed in by hand, minimum shortfalls (true-ups) are easy to miss, and collections depend on someone remembering to chase.",
            "I wanted to show the whole order-to-cash loop running on its own, with a person approving only the decisions that need judgment.",
        ],
        "steps": [
            ("Contract agent", "Reads each new order form, pulls the billing terms (rate tiers, monthly minimum, ramp month, payment terms) and quotes the exact sentence each came from. Nothing loads without approval."),
            ("Billing in SQL", "Turns 25,885 daily campaign events into monthly invoices: tiered cost per selection, then a minimum-commitment true-up on its own line."),
            ("PDF invoices", "One per advertiser per month, with usage by campaign and the true-up math shown."),
            ("AR and DSO", "Applies cash, ages every invoice, and computes DSO by advertiser. An Excel ledger recalculates from any as-of date."),
            ("Collections", "Drafts the payment email for any past-due invoice in five tones, from friendly reminder to final notice, with the amount and days late filled in."),
        ],
        "gallery": [
            ("img/c2c-advertisers.jpg", "Every advertiser, sorted largest first, with true-ups and AR status."),
            ("img/c2c-collections.jpg", "Collections: pick a past-due invoice and a tone, get a ready-to-send draft."),
            ("img/c2c-agent.jpg", "Contract agent: a quarterly minimum the system can't bill is blocked for a person, not guessed."),
        ],
        "controls": [
            "Usage billed is re-priced independently from the raw events and must tie.",
            "Every active contract-month gets exactly one invoice; usage without an approved contract is held and flagged.",
            "Every term the agent extracts must cite a quote found word for word in the contract.",
            "If a contract mentions a minimum and none was extracted, approval is blocked. This control exists because an early test run missed one.",
        ],
        "use": "Point the billing SQL at your usage tables, keep the control layer, and the agent becomes the intake for every new order form. The collections drafts and aging view work on any AR ledger.",
        "stack": "Python · DuckDB (SQL) · Claude API · ReportLab · openpyxl · HTML/JS",
        "links": [("Open the live dashboard", "demo/contract-to-cash/index.html", True),
                  ("Sample invoice (PDF)", "files/Sample_Invoice_Halden_Sep2026.pdf", False),
                  ("AR ledger (Excel)", "files/AR_Ledger_2026-12-07.xlsx", False),
                  ("Code on GitHub", f"{GITHUB}/contract-to-cash", False)],
    },
    {
        "slug": "variance-engine",
        "title": "Month-End Variance Engine",
        "kind": "Automation",
        "tags": ["AI", "Corporate FP&A"],
        "tagline": "GL and budget exports in, a reconciled flux report out, with AI-drafted variance commentary for the analyst to review.",
        "stats": [("2,635", "GL lines reconciled"), ("12", "variances flagged"), ("3 / 3", "tie-outs pass"), ("~3 sec", "end-to-end run")],
        "hero": ("img/ve-summary.jpg", "Summary tab: company P&L vs. budget and the flagged variances, every figure a live formula."),
        "problem": [
            "Monthly flux commentary is the most repetitive part of close: pull the GL and budget, map accounts, find what moved, chase owners for the why, then write it up.",
            "The engine does the mechanical part and drafts the words, so the analyst's time goes to the conversations behind the numbers.",
        ],
        "steps": [
            ("Ingest", "Reads a NetSuite-style GL export (title rows, debit/credit columns) and an Adaptive-style budget export as they come out of the systems."),
            ("Map and reconcile", "Maps accounts to the reporting hierarchy and re-reads the raw files to tie line counts and dollars."),
            ("Flag", "Applies a materiality rule ($ and %, configurable) month-to-date and year-to-date, and marks likely timing items."),
            ("Draft commentary", "Claude writes one or two sentences per flagged line from the numbers and the analyst's driver notes, and never invents a driver."),
            ("Report", "A formatted Excel flux pack with reviewer sign-off columns."),
        ],
        "gallery": [("img/ve-detail.jpg", "Flux detail: department by reporting line, with flags, driver notes, draft commentary and status.")],
        "controls": [
            "Independent tie-outs to the source files; the report must read PASS before it goes out.",
            "An unmapped GL account is caught and shown on its own line instead of disappearing.",
            "Lines with no driver note come back marked 'needs analyst input', not filled in.",
        ],
        "use": "Swap the CSVs for your GL and budget exports and keep the thresholds you already use. The commentary step cuts drafting time; the review step stays with your team.",
        "stack": "Python · pandas · Claude API · openpyxl",
        "links": [("Sample flux report (Excel)", "files/Flux_Report_2026-09.xlsx", True),
                  ("Code on GitHub", f"{GITHUB}/variance-engine", False)],
    },
    {
        "slug": "headcount-reconciler",
        "title": "Headcount Reconciler",
        "kind": "Automation",
        "tags": ["Corporate FP&A"],
        "tagline": "HRIS roster against the approved plan by position ID, explaining the personnel variance seat by seat.",
        "stats": [("16", "open reqs found"), ("$226K", "monthly salary not spent"), ("3", "HRIS data errors caught"), ("16", "unit tests")],
        "hero": ("img/hc-bridge.jpg", "Salary bridge: plan to open reqs, starts, unbudgeted hires and rate, to payroll, to the GL."),
        "problem": [
            "Personnel is usually the biggest line in opex, and the hardest to explain. The roster lives in the HRIS, the plan lives in the planning tool, and the variance gets explained by memory.",
            "This matches the two on position ID, the framework I've built at two companies, and turns the variance into a list of seats.",
        ],
        "steps": [
            ("Match", "Joins the roster to the plan on position ID; workers with no ID are kept and flagged, not dropped."),
            ("Classify", "Every position gets one status: on plan, late, early, open req, backfilled, over plan rate, unbudgeted, or data error."),
            ("Price and volume", "Splits each seat's variance into volume (filled or not) and rate (paid more or less than plan), prorated for mid-month starts and exits."),
            ("Bridge to GL", "Plan salaries to payroll to the GL, by department, within 1%."),
            ("Roll-forward", "Beginning headcount + hires − exits = ending, and a check of HRIS status against termination dates."),
        ],
        "gallery": [("img/hc-summary.jpg", "Summary: headcount and salaries by department, and positions by status.")],
        "controls": [
            "Plan ties to the budget exactly; payroll ties to the GL within 1% per department.",
            "Ties to the Variance Engine: Engineering's salary gap, grossed up for benefits and taxes, lands within $1K of the reported personnel variance.",
            "One unit test per status rule.",
        ],
        "use": "Run it at close against your HRIS export and headcount plan. The open-req list and the bridge replace the manual roster-to-plan spreadsheet.",
        "stack": "Python · pandas · pytest · openpyxl",
        "links": [("Sample reconciliation (Excel)", "files/Headcount_Recon_2026-09.xlsx", True),
                  ("Code on GitHub", f"{GITHUB}/headcount-reconciler", False)],
    },
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap">
<link rel="stylesheet" href="style.css">
{extra}
</head>
<body>
<header class="nav"><a class="me" href="index.html">{name}</a>
<nav><a href="index.html#view">My view</a><a href="index.html#projects">Projects</a><a href="index.html#about">About</a><a href="{linkedin}">LinkedIn</a><a href="mailto:{email}">Email</a></nav></header>
"""
FOOT = """<footer class="band deep" style="padding-block:28px"><div class="wrap">
<span>{name} · Corte Madera, CA · <a href="mailto:{email}">{email}</a> · <a href="{linkedin}">LinkedIn</a></span>
<span class="muted">All projects use synthetic data. I design the logic and controls; AI writes the code.</span>
</div></footer>
</body>
</html>
"""


def head(title, desc, search, extra=""):
    return HEAD.format(title=e(title), desc=e(desc), search=e(search), extra=extra, name=NAME, email=EMAIL, linkedin=LINKEDIN)


def foot():
    return FOOT.format(name=NAME, email=EMAIL, linkedin=LINKEDIN)


def frame(src, alt):
    return f'<div class="frame"><div class="bar"><i></i><i></i><i></i></div><img src="{e(src)}" alt="{e(alt)}" loading="lazy"></div>'


TAGS = ["AI", "Corporate FP&A"]


def tagline_html(p):
    return '<p class="tags">' + "".join(f'<span class="tag{" ai" if t == "AI" else ""}">{e(t)}</span>' for t in p["tags"]) + "</p>"


def stats(items):
    return '<div class="stats">' + "".join(f"<div><b>{e(v)}</b><span>{e(l)}</span></div>" for v, l in items) + "</div>"


# ------------------------------------------------------------------ home
def home():
    feature = PROJECTS[0]
    rows = []
    for i, p in enumerate(PROJECTS):
        demo = next((l for l in p["links"] if l[2]), None)
        rows.append(f"""
<article class="proj{' flip' if i % 2 else ''}" data-tags="{e('|'.join(p['tags']))}">
  <a class="shot" href="{p['slug']}.html" aria-label="{e(p['title'])} case study">{frame(*p.get('card', p['hero']))}</a>
  <div>
    {tagline_html(p)}
    <h3><a href="{p['slug']}.html">{e(p['title'])}</a></h3>
    <p>{e(p['tagline'])}</p>
    {stats(p['stats'][:3])}
    <div class="btns"><a class="btn pri" href="{p['slug']}.html">Read the case study</a>{f'<a class="btn" href="{e(demo[1])}">{e(demo[0])}</a>' if demo else ''}</div>
  </div>
</article>""")
    return head(f"{NAME}", "FP&A and strategic finance leader rebuilding everyday finance work with AI and controls.",
                "A finance leader's portfolio of practical AI projects for FP&A: a contract-to-cash billing and collections tool with an AI contract agent, a month-end variance engine, and a headcount reconciler. Each project has a case study, screenshots, a live demo or sample workbook, and code. Also called a finance portfolio, case studies or AI for FP&A examples.",
                extra="""<style>
.hero{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(24px,4vw,56px);align-items:center}
@media(max-width:860px){.hero{grid-template-columns:minmax(0,1fr)}}
.hero h1{font-size:clamp(34px,4.4vw,54px);margin:6px 0 16px;text-wrap:balance}
.hero .lede{font-size:18px;max-width:34em}
.who{font-weight:600;color:var(--mute)}
.ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:2px solid var(--ink)}
@media(max-width:760px){.ways{grid-template-columns:minmax(0,1fr)}}
.ways div{padding:18px 22px 6px 0}
.ways .n{font:600 14px "Space Grotesk",sans-serif;color:var(--hot)}
.ways h3{font-size:22px;margin:4px 0 6px}
.ways p{margin:0 0 10px;color:var(--mute)}
h2{font-size:clamp(26px,3vw,36px);margin:0 0 6px}
.sub{color:var(--mute);margin:0 0 28px;max-width:44em}
.proj{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(20px,3.5vw,48px);align-items:center;padding:34px 0;border-top:1px solid var(--rule)}
.proj.flip .shot{order:2}
@media(max-width:860px){.proj{grid-template-columns:minmax(0,1fr)}.proj.flip .shot{order:0}}
.proj h3{font-size:clamp(24px,2.6vw,32px);margin:2px 0 10px}
.proj h3 a{color:inherit;text-decoration:none}
.shot{display:block}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}
.filters button{min-height:44px;padding:0 16px;border-radius:22px;border:1.5px solid var(--ink);background:transparent;color:var(--ink);font:600 15px Inter,sans-serif;cursor:pointer}
.filters button span{font-weight:500;color:var(--mute);margin-left:4px}
.filters button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.filters button[aria-pressed=true] span{color:inherit;opacity:.7}
.proj[hidden]{display:none}
.pov{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(24px,4vw,56px);align-items:center}
@media(max-width:860px){.pov{grid-template-columns:minmax(0,1fr)}}
.pov h2{color:#fff}
.pov p{max-width:38em;color:#c9dfe7}
.pov .big{font:500 clamp(20px,2vw,24px)/1.4 "Space Grotesk",sans-serif;color:#fff}
.vs{width:100%;border-collapse:collapse;font-size:15px}
.vs th{text-align:left;font:600 15px "Space Grotesk",sans-serif;padding:10px 12px;border-bottom:2px solid #ff4f93;color:#fff}
.vs th:first-child{color:#93b3c0;border-bottom-color:#2c5566}
.vs td{padding:11px 12px;border-bottom:1px solid #1c4a5c;vertical-align:top}
.vs td:first-child{color:#93b3c0}
.vs td:last-child{color:#fff;font-weight:500}
.scroll{overflow-x:auto}
.about{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:clamp(20px,4vw,56px)}
@media(max-width:760px){.about{grid-template-columns:minmax(0,1fr)}}
.about p{max-width:40em}
.cred li{margin-bottom:6px}
</style>""") + f"""
<section class="band" style="padding-top:clamp(24px,3vw,48px)"><div class="wrap hero">
  <div>
    <p class="who">{NAME} · FP&amp;A and strategic finance</p>
    <h1>I rebuild everyday FP&amp;A work with AI, and the controls that make it safe to use.</h1>
    <p class="lede">15+ years in FP&amp;A at Engine, Thumbtack and Gap Inc. These are working tools built on realistic data: billing and collections, month-end flux, and headcount, each with a live demo or sample output.</p>
    <div class="btns"><a class="btn pri" href="#projects">See the projects</a><a class="btn" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="mailto:{EMAIL}">Email me</a></div>
  </div>
  <figure>{frame(feature['hero'][0], feature['hero'][1])}<figcaption>{e(feature['title'])}: {e(feature['hero'][1])}</figcaption></figure>
</div></section>

<section class="band deep" id="view"><div class="wrap pov">
  <div>
    <h2>My view of FP&amp;A</h2>
    <p class="big">FP&amp;A used to report the news: close the month, explain the variance, write the budget commentary. That work still matters, but it's table stakes.</p>
    <p>The finance teams that move a company work inside the business as a true partner. They sit in the operating reviews, own the models that decide where the next dollar and the next hire go, and close the loop between plan and results. That's how a company earns real operating leverage, and how finance becomes a center of excellence instead of a function off to the side.</p>
    <p>Getting there takes a growth mindset, including about tools. AI takes the repetitive work off the team (the reconciliations, first drafts and follow-ups) so analysts spend their time on the conversations that change outcomes. The projects below are how I put that into practice.</p>
  </div>
  <div class="scroll"><table class="vs">
    <thead><tr><th>Reporting the news</th><th>Business partner</th></tr></thead>
    <tbody>
      <tr><td>Explains last month</td><td>Changes the next decision</td></tr>
      <tr><td>Annual budget, then variance reports</td><td>Rolling forecast and a set operating rhythm</td></tr>
      <tr><td>Assembles spreadsheets</td><td>Runs automated, controlled pipelines</td></tr>
      <tr><td>Asks owners for explanations</td><td>Owns the drivers with them</td></tr>
      <tr><td>Sits outside the business</td><td>Embedded with the people who run it</td></tr>
    </tbody>
  </table></div>
</div></section>

<section class="band"><div class="wrap">
  <h2>How I use AI in finance</h2>
  <p class="sub">The question I get most in interviews. The short answer is three levels, and the projects below are built to show each one.</p>
  <div class="ways">
    <div><p class="n">1 · Assistant</p><h3>Drafts and analysis</h3><p>First drafts of variance commentary, models and executive narrative, reviewed by me.</p></div>
    <div><p class="n">2 · Automation</p><h3>Recurring close work, end to end</h3><p>Flux reporting and headcount reconciliation that run in seconds, with tie-outs built in.</p></div>
    <div><p class="n">3 · Agent</p><h3>Reads documents, takes action</h3><p>An agent pulls billing terms from contracts; deterministic checks and a person approve before anything is billed.</p></div>
  </div>
</div></section>

<section class="band" id="projects" style="padding-top:8px"><div class="wrap">
  <h2>Projects</h2>
  <p class="sub">Each one uses synthetic data for a fictional company, so the numbers are realistic and nothing is confidential.</p>
  <div class="filters" role="group" aria-label="Filter projects">{''.join(f'<button data-f="{e(f)}" aria-pressed="{str(f == "All").lower()}">{e(f)} <span>{len(PROJECTS) if f == "All" else sum(f in p["tags"] for p in PROJECTS)}</span></button>' for f in ["All", *TAGS])}</div>
  <div id="plist">{''.join(rows)}</div>
</div></section>

<section class="band" id="about" style="border-top:1px solid var(--rule)"><div class="wrap about">
  <div>
    <h2>About</h2>
    <p>I'm a finance leader with 15+ years in FP&amp;A and strategic finance across marketplaces, high-growth tech and Fortune 500 retail. Most recently I was Director of Corporate FP&amp;A at Engine; before that I helped scale the FP&amp;A function 3x at Thumbtack, and spent five years in corporate FP&amp;A at Gap Inc.</p>
    <p>My work is planning systems and operating rhythm: annual plans, forecasts, headcount governance, board reporting and the systems behind them (I led an Adaptive Planning implementation). This portfolio is where I show how that work changes with AI.</p>
    <p>I design the logic, controls and outputs for each project; AI writes the code.</p>
  </div>
  <div>
    <h3 style="font-size:20px;margin-top:6px">Credentials</h3>
    <ul class="cred"><li>CMA · FMVA · passed CFA Level I</li><li>B.A. Finance, Cal Poly Pomona</li><li>Adaptive Planning, NetSuite, Workday, HiBob, SQL, Excel</li></ul>
    <div class="btns"><a class="btn pri" href="mailto:{EMAIL}">Email me</a><a class="btn" href="{LINKEDIN}">LinkedIn</a></div>
  </div>
</div></section>
<script>
{{
  const btns = document.querySelectorAll('.filters button'), cards = document.querySelectorAll('#plist .proj');
  const apply = f => {{
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === f)));
    let k = 0;
    cards.forEach(c => {{ const show = f === 'All' || c.dataset.tags.split('|').includes(f); c.hidden = !show; if (show) {{ c.classList.toggle('flip', k % 2 === 1); k++; }} }});
  }};
  btns.forEach(b => b.addEventListener('click', () => apply(b.dataset.f)));
}}
</script>
""" + foot()


# ------------------------------------------------------------------ project page
def page(p):
    steps = "".join(f"<li><b>{e(t)}.</b> {e(d)}</li>" for t, d in p["steps"])
    gallery = "".join(f"<figure>{frame(src, cap)}<figcaption>{e(cap)}</figcaption></figure>" for src, cap in p["gallery"])
    links = "".join(f'<a class="btn{" pri" if pri else ""}" href="{e(href)}">{e(label)}</a>' for label, href, pri in p["links"])
    others = [q for q in PROJECTS if q is not p]
    nxt = "".join(f'<a class="other" href="{q["slug"]}.html">{tagline_html(q)}<b>{e(q["title"])}</b><span class="muted">{e(q["tagline"])}</span></a>' for q in others)
    return head(f"{p['title']} · {NAME}", p["tagline"],
                f"Case study page for {p['title']}, a finance automation project: {p['tagline']} It shows the problem, how the tool works, screenshots, the controls built in, and links to a live demo or sample output and the code.",
                extra="""<style>
.top{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(20px,4vw,52px);align-items:start}
@media(max-width:860px){.top{grid-template-columns:minmax(0,1fr)}}
.top h1{font-size:clamp(32px,4vw,50px);margin:6px 0 14px;text-wrap:balance}
.top .lede{font-size:18px}
.back{font-size:14px;text-decoration:none;color:var(--mute)}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,56px)}
@media(max-width:760px){.cols{grid-template-columns:minmax(0,1fr)}}
h2{font-size:24px;margin:0 0 10px}
ol.steps{padding-left:1.2em;margin:0}
ol.steps li{margin-bottom:10px}
ul.ctl{padding-left:1.2em;margin:0}
ul.ctl li{margin-bottom:8px}
.gal{display:grid;gap:28px}
.use{border-left:4px solid var(--hot);padding:4px 0 4px 18px;font-size:18px;max-width:44em}
.others{display:grid;grid-template-columns:repeat(auto-fit,minmax(16em,1fr));gap:14px}
.other{display:block;text-decoration:none;color:inherit;background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:16px}
.other b{display:block;font:600 20px "Space Grotesk",sans-serif;margin:2px 0 4px}
.other .muted{font-size:14px}
</style>""") + f"""
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">
  <a class="back" href="index.html#projects">← All projects</a>
  <div class="top" style="margin-top:12px">
    <div>
      {tagline_html(p)}
      <h1>{e(p['title'])}</h1>
      <p class="lede">{e(p['tagline'])}</p>
      {stats(p['stats'])}
      <div class="btns">{links}</div>
    </div>
    <figure>{frame(p['hero'][0], p['hero'][1])}<figcaption>{e(p['hero'][1])}</figcaption></figure>
  </div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap cols">
  <div><h2>The problem</h2>{''.join(f'<p>{e(x)}</p>' for x in p['problem'])}</div>
  <div><h2>How it works</h2><ol class="steps">{steps}</ol></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <div class="gal">{gallery}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap cols">
  <div><h2>Controls built in</h2><ul class="ctl">{''.join(f'<li>{e(c)}</li>' for c in p['controls'])}</ul></div>
  <div><h2>At your company</h2><p class="use">{e(p['use'])}</p><p class="muted" style="margin-top:18px">Built with {e(p['stack'])}. Synthetic data; I designed the logic and controls, AI wrote the code.</p></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <h2>More projects</h2><div class="others">{nxt}</div>
</div></section>
""" + foot()


if __name__ == "__main__":
    (HERE / "index.html").write_text(home())
    for p in PROJECTS:
        (HERE / f"{p['slug']}.html").write_text(page(p))
    print("built:", ", ".join(["index.html"] + [p["slug"] + ".html" for p in PROJECTS]))
