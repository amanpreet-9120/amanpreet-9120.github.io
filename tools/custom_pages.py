"""Case study pages for projects that have no page on the company site.

Usage: python tools/custom_pages.py
Reuses the head, header and footer of an existing generated project page, so the look matches.
Writes work/<slug>.html (main site) and upwork/work/<slug>.html (no outside links, hidden from search).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD = "'Space Grotesk', sans-serif"
H2 = f"margin:0 0 20px;font-family:{HEAD};font-weight:700;font-size:clamp(30px, 3.6vw, 44px);line-height:1.12;letter-spacing:-0.02em"
SEC = "max-width:1200px;margin:0 auto;padding:48px 32px"
LABEL = "margin:0 0 4px;font-size:13px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#55595F"

PROJECTS = {
"back-office-agents": dict(
  title="Back-office AI agents",
  eyebrow="Case study · Travel · Multi-agent AI · 2026",
  intro="Eleven specialist AI agents on one shared platform that run a tour operator's back office, from booking emails to bank payments, with people in charge of anything risky.",
  result="About 400 staff hours saved a month across two operations teams",
  meta=[("Client", "An award-winning inbound tour operator for Australia and New Zealand that serves thousands of travel agents across India and South-East Asia"),
        ("Stack", "Gemini, OpenAI GPT and Claude with fallback · n8n · Playwright · PHP · MySQL")],
  does=["Eleven agents on one platform: booking-email intake, itineraries, menus, supplier contracts, payment matching, paperwork chasing and more.",
        "Code checks every agent's output against the system of record before anything is sent or saved.",
        "People approve anything involving money, cancellations or uncertainty, from one review queue."],
  apis=["<b>Claude, OpenAI GPT and Gemini:</b> one fallback chain with retries, a circuit breaker and schema checks; if every provider fails, work goes to a person.",
        "<b>Supplier, customer and bank email:</b> read, classified and answered, with untrusted content fenced off.",
        "<b>n8n and Playwright:</b> workflows and supplier-portal booking through browser automation.",
        "<b>The client's PHP and MySQL platform:</b> bookings, quotes, ledger and a job queue with a worker."],
  built=["Designed and built the platform and the agents as AI architect and lead engineer, then handed it over to the client's team, who still run it.",
         "Built a runnable reference version on sample data that shows seven of the agents, so the design can be reviewed without client data.",
         "Every model call is logged with a trace ID, tokens, latency and cost; logs pass through one redaction step."],
  problem=["A tour operator runs on email and spreadsheets: every trip involves dozens of suppliers, each confirming in its own format.",
           "Itineraries were assembled by hand against opening hours, travel times and group sizes.",
           "Quotes went out with capacity or pricing mistakes that surfaced weeks later, and accounts staff matched bank receipts line by line.",
           "The AI must never move money, cancel a booking or send a wrong itinerary on its own."],
  how="Every request goes to the right agent. The model drafts, code checks, and people approve anything risky.",
  steps=[("Request arrives", "A supplier email, a group enquiry, a contract or a bank payment"),
         ("Router", "Sends it to the right specialist agent"),
         ("Agent drafts", "Claude, GPT or Gemini, with automatic fallback"),
         ("Code checks", "Records, allergens, a time solver and verbatim quotes"),
         ("A person approves", "Money, cancellations and anything uncertain")],
  figures=[("backoffice-home.jpg", "The demo's home page: six everyday situations and the client team's measured time savings.", "The reference demo: six everyday situations, each showing what arrived, what the AI did and what came out."),
           ("backoffice-scam.jpg", "An inbox where an email containing instructions aimed at the AI, asking to mark an invoice paid and refund to a bank account, is held for review with the reasons a person needs to look.", "An email tries to trick the AI. It is held for a person, the instructions are not followed, and bank details are removed before the AI reads it."),
           ("backoffice-menu.jpg", "A group dinner menu for 24 guests including one severe nut allergy. The system caught a dessert that may contain nuts, swapped it for a safe dish, and the supplier email waits for approval.", "A severe nut allergy. The check against the restaurant's allergen list caught an unsafe dessert, and the email waits for approval.")],
  fig_note="Screens from the reference demo, on sample data.",
  decisions=[("The model plans, a solver schedules", "The model decides which day and order; a deterministic solver assigns real times from opening hours, durations and travel time. If something can't fit, it goes to a person instead of being faked."),
             ("No single model is a dependency", "Every call goes through one fallback chain across providers, with retries, a circuit breaker and one repair attempt for malformed output. If all fail, the work goes to a person."),
             ("Untrusted input is fenced", "Emails and documents are treated as data, not instructions. An injection detector forces review, and card numbers are masked before any text reaches a model."),
             ("Money moves in confidence tiers", "Exact matches are found by code first. The model only proposes the rest, with a confidence and a reason; anything uncertain goes to an accountant."),
             ("Quotes are checked, not trusted", "The contract agent must quote each term word for word. Any quote that isn't in the contract is thrown away, and risk thresholds live in a rule file, not the prompt."),
             ("The model writes words, the system writes numbers", "Dish counts, dates and amounts come from validated data. The model only writes the wording around them.")],
  results=["About 400 staff hours saved a month across the Group and FIT teams (the client team's estimate)",
           "Booking a transfer by email: 45 minutes down to 5",
           "Building a menu grid and sending it to the restaurant: 45 minutes down to 10",
           "Sorting supplier emails and logging confirmations: 60 minutes down to 10",
           "Booking through a supplier API: 20 minutes down to 5",
           "Not every agent has reached its target: itinerary generation still needs manual correction"],
  links_main=[], links_upwork=[],
  extra="I can walk you through the live demo on a call.",
),
"claims-extraction": dict(
  title="Insurance claim extraction",
  eyebrow="Case study · Insurance · Document AI · Open source",
  intro="Claude reads a property insurance claim file, and code checks every value against its source before anything goes to a carrier.",
  result="354 of 360 values right, none read wrong; 6 of 7 planted mistakes caught with no false alarms",
  meta=[("Type", "Open-source demo on fictional sample data with seven planted mistakes"),
        ("Stack", "Python · Claude API · Google Drive and Gmail APIs · MCP")],
  does=["Reads a full claim file: a multi-page estimate, the policy, the adjuster's report, a scanned hand-filled proof of loss, photos and the payment ledger.",
        "Returns every value with the page and exact text it came from; code confirms the text is really there.",
        "Checks the maths, duplicates, dates of loss, policy limits, the deductible and photo support, then drafts a carrier-ready package for a reviewer."],
  apis=["<b>Claude API:</b> reads PDFs as documents, photos as images and the scan from the page image, with structured outputs to a strict JSON schema.",
        "<b>Google Drive and Gmail APIs:</b> read-only intake that pulls claim files from a folder or from email attachments.",
        "<b>MCP:</b> the same pipeline as tools for Claude Code: import, process, list issues, look up a value with its source, approve.",
        "<b>PDF and HTML output:</b> the claim package, with every figure footnoted to its source."],
  built=["Built the pipeline, the checks and the scoring against an answer key, so every run is measured.",
         "Tests never call the real Claude API or a real Google account: fake Drive and Gmail services and a mocked model transport stand in.",
         "An offline mode runs without an API key, so anyone can try it."],
  problem=["A claim file mixes long estimates, policies, reports, scanned forms, photos and ledgers.",
           "Mistakes like wrong line maths, duplicates, mismatched dates of loss or a deductible applied twice are easy to miss by hand.",
           "A wrong number sent to a carrier is costly, so every figure needs a source a person can check."],
  how="The model reads; code checks; a person decides.",
  steps=[("Intake", "Read-only from a Google Drive folder or Gmail attachments, sorted by document"),
         ("Read", "Claude reads PDFs, photos and the scanned form to a strict schema"),
         ("Source every value", "Page and exact text for each value, confirmed by code"),
         ("Check in code", "Maths, duplicates, dates, policy limits, deductible, photos"),
         ("Reviewer approves", "Blocked while issues are open, unless a reason is recorded")],
  figures=[("claims.jpg", "The claims demo page: the documents that arrived, the steps the pipeline took, and seven issues held for a person, such as a line that doesn't add up and a possible duplicate.", "What arrived, what the pipeline did, and the issues it held for a person.")],
  fig_note="",
  decisions=[("Source every value", "Each value comes back with its page and exact text. Anything code can't find on that page is left out of the package."),
             ("Checks in code, not in the model", "Line maths, room subtotals, cross-document dates, policy period and limits, and the deductible are all checked by code."),
             ("A person decides", "The package stays a draft until a reviewer approves it, and approval is refused while blocking issues are open."),
             ("Scored against known answers", "The sample claim has seven planted mistakes and an answer key, so every run reports accuracy, misses and false alarms."),
             ("Unreadable means flagged, not guessed", "The offline parser can't read the scanned form, so it reports that page for a person instead of guessing.")],
  results=["354 of 360 values read correctly, and none read wrong",
           "6 of 7 planted mistakes caught, with no false alarms",
           "The one miss was on the scanned form, which was flagged for a person rather than guessed",
           "Runs offline without an API key, or live with Claude"],
  links_main=[("/claims-extraction-demo/", "See the live demo"), ("https://github.com/amanpreet-9120/claims-extraction-demo", "View the code")],
  links_upwork=[("/claims-extraction-demo/", "See the live demo")],
  extra="",
),
"retail-forecasting": dict(
  title="15-minute retail sales forecasting",
  eyebrow="Case study · Retail · Machine learning · Open source",
  intro="A LightGBM model that forecasts sales every 15 minutes for each location and department, from point-of-sale data enriched with weather, opening hours and holiday features.",
  result="Benchmarked against a Prophet baseline on held-out data, by absolute percentage error",
  meta=[("Type", "Open-source notebooks; the sales data is not included"),
        ("Stack", "Python · pandas · numpy · LightGBM · Prophet (baseline) · Google Colab")],
  does=["Forecasts sales at 15-minute resolution for each location and department.",
        "Builds a complete, model-ready time series from raw point-of-sale data, filling missing intervals.",
        "Compares the model with a baseline forecast on held-out data, side by side."],
  apis=["<b>Point-of-sale data:</b> 15-minute sales by location, sales type and department.",
        "<b>Hourly weather:</b> joined by postal code and hour.",
        "<b>Holiday calendars and location data:</b> opening hours, holidays with the days around them, and industry."],
  built=["Built the feature pipeline and the model in two notebooks: feature engineering, then forecasting.",
         "Measured against a Prophet baseline on held-out data, using average absolute percentage error.",
         "Published the code with documentation so it can be rerun on new data."],
  problem=["Retail and restaurant sales move with the time of day, the day of the week, the weather and holidays.",
           "Staffing and stock decisions need forecasts at 15-minute resolution, per location and department.",
           "Raw point-of-sale data had gaps, and holidays shift demand on the days around them, not just on the day."],
  how="Raw sales become a complete, enriched dataset, then a model is trained and compared with a baseline.",
  steps=[("Raw sales", "15-minute point-of-sale actuals"),
         ("Fill the gaps", "Every location and department gets a complete series"),
         ("Add context", "Weather, opening hours and holiday windows"),
         ("Train", "A LightGBM regression model"),
         ("Compare", "Against a Prophet baseline on held-out data")],
  figures=[],
  fig_note="",
  decisions=[("Holiday windows, not just holidays", "Days before and after each holiday get their own features, because demand shifts around holidays, not only on them."),
             ("Business-hours flags", "Each interval is marked as inside or outside opening hours, so closed periods don't distort the model."),
             ("Share of the day as a target", "Each interval's share of the day's sales is computed as a modelling target alongside the raw amount."),
             ("Always against a baseline", "The model is judged against a standard Prophet forecast on the same held-out data, not on its own.")],
  results=["A reusable feature pipeline from raw point-of-sale data to a model-ready dataset",
           "Model and baseline errors reported side by side on held-out data",
           "Open-source notebooks that run in Google Colab or locally"],
  links_main=[("https://github.com/amanpreet-9120/time-series-forecasting", "View the code")],
  links_upwork=[],
  extra="",
),
}


def li(items, style="margin-bottom:8px"):
    return "".join(f'<li style="{style}">{i}</li>' for i in items)


def render(p, upwork):
    img = "../../images/work/" if upwork else "../images/work/"
    meta = "".join(
        f'<div style="flex:{"1 1 100%" if k=="Client" else "1 1 320px"};min-width:0"><p style="{LABEL}">{k}</p><p style="margin:0;font-size:16px">{v}</p></div>'
        for k, v in p["meta"])
    hero = (f'<section style="max-width:1200px;margin:0 auto;padding:88px 32px 48px">'
            f'<p style="margin:0 0 16px;font-size:14px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:#0E7C6B">{p["eyebrow"]}</p>'
            f'<h1 style="margin:0;font-family:{HEAD};font-weight:700;font-size:clamp(36px, 5vw, 60px);line-height:1.08;letter-spacing:-0.02em;max-width:900px">{p["title"]}</h1>'
            f'<p style="margin:24px 0 0;font-size:20px;line-height:1.55;color:#3D4146;max-width:760px">{p["intro"]}</p>'
            f'<div style="margin-top:32px;background:#DDF3EC;border-radius:14px;padding:20px 24px;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 20px">'
            f'<p style="margin:0;font-size:13px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:#0E7C6B">Results</p>'
            f'<p style="margin:0;flex:1 1 320px;min-width:0;font-family:{HEAD};font-weight:600;font-size:clamp(18px, 2vw, 22px);line-height:1.35;color:#0F2E2C">{p["result"]}</p></div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:24px 48px;margin-top:40px;padding-top:28px;border-top:1px solid #DCE6E2">{meta}</div></section>')

    def col(t, items):
        return (f'<div style="background:#F3F6F4;border-radius:14px;padding:26px 28px"><h3 style="margin:0;font-family:{HEAD};font-size:19px;letter-spacing:-0.01em">{t}</h3>'
                f'<ul style="margin:12px 0 0;padding-left:20px;color:#3D4146;font-size:15.5px;line-height:1.6">{li(p_items(items), "margin:7px 0")}</ul></div>')
    p_items = lambda x: x
    glance = (f'<section style="max-width:1200px;margin:0 auto;padding:24px 32px 8px"><h2 style="margin:0;font-family:{HEAD};font-weight:700;font-size:clamp(28px,3.4vw,38px);letter-spacing:-0.02em">At a glance</h2>'
              f'<div style="margin-top:24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px">'
              + col("What it does", p["does"]) + col("APIs and systems it connects to", p["apis"]) + col("How I built and tested it", p["built"]) + '</div></section>')
    problem = f'<section style="{SEC}"><h2 style="{H2}">The problem</h2><ul style="margin:0;padding-left:22px;color:#3D4146;max-width:760px">{li(p["problem"])}</ul></section>'
    steps = "".join(
        (f'<div style="flex:1 1 170px;min-width:0;border:1.5px solid #DCE6E2;border-radius:14px;padding:16px 18px;background:#fff">'
         f'<p style="margin:0;font-size:12.5px;font-weight:600;color:#0E7C6B">Step {i}</p>'
         f'<p style="margin:4px 0 0;font-family:{HEAD};font-weight:700;font-size:18px">{t}</p>'
         f'<p style="margin:6px 0 0;font-size:15px;color:#3D4146">{d}</p></div>')
        for i, (t, d) in enumerate(p["steps"], 1))
    figs = "".join(
        (f'<figure style="flex:1 1 100%;min-width:0;max-width:960px;margin:0"><img src="{img}{f}" alt="{alt}" loading="lazy" style="width:100%;height:auto;display:block;border-radius:14px;border:1px solid #DCE6E2">'
         f'<figcaption style="margin-top:10px;font-size:15px;color:#55595F">{cap}</figcaption></figure>')
        for f, alt, cap in p["figures"])
    figblock = (f'<div style="display:flex;flex-wrap:wrap;gap:36px;margin-top:48px">{figs}</div>' if figs else "")
    if p["fig_note"]:
        figblock += f'<p style="margin:14px 0 0;font-size:14px;color:#55595F">{p["fig_note"]}</p>'
    how = (f'<section style="{SEC}"><h2 style="margin:0 0 8px;font-family:{HEAD};font-weight:700;font-size:clamp(30px, 3.6vw, 44px);line-height:1.12;letter-spacing:-0.02em">What I built: how it works</h2>'
           f'<p style="margin:0 0 28px;color:#55595F">{p["how"]}</p><div style="display:flex;flex-wrap:wrap;gap:10px">{steps}</div>{figblock}</section>')
    dec = "".join(
        (f'<div style="flex:1 1 260px;min-width:0;border-top:2px solid #0F2E2C;padding-top:20px"><h3 style="margin:0 0 8px;font-family:{HEAD};font-size:20px;line-height:1.3">{t}</h3>'
         f'<p style="margin:0;color:#3D4146;font-size:16px">{d}</p></div>') for t, d in p["decisions"])
    decisions = f'<section style="{SEC}"><h2 style="margin:0 0 28px;font-family:{HEAD};font-weight:700;font-size:clamp(30px, 3.6vw, 44px);line-height:1.12;letter-spacing:-0.02em">Key design decisions</h2><div style="display:flex;flex-wrap:wrap;gap:48px 32px">{dec}</div></section>'
    links = p["links_upwork"] if upwork else p["links_main"]
    linkhtml = "".join(f'<a href="{h}" style="color:#7DD8B8;font-weight:600;margin-right:24px">{t}</a>' for h, t in links)
    extra = f'<p style="margin:16px 0 0;color:#C9DED7">{p["extra"]}</p>' if p["extra"] else ""
    results = (f'<section style="{SEC}"><div style="background:#0F2E2C;color:#F2F1EC;border-radius:14px;padding:clamp(32px, 5vw, 56px)">'
               f'<h2 style="{H2}">Results</h2><ul style="margin:0;padding-left:22px;font-size:18px;color:#E4E4E0">{li(p["results"], "margin-bottom:10px")}</ul>'
               f'{extra}{"<p style=margin:24px 0 0>" + linkhtml + "</p>" if linkhtml else ""}</div></section>')
    return "\n".join([hero, glance, problem, how, decisions, results])


def page(slug, p, upwork):
    tmpl = (ROOT / ("upwork/work" if upwork else "work") / "vendor-negotiations.html").read_text()
    head, rest = tmpl.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    head = re.sub(r"<title>.*?</title>", f"<title>{p['title']} | Amanpreet Kaur</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{p["intro"]}">', head)
    html = head + "<main>\n" + render(p, upwork) + "\n</main>" + tail
    if upwork:
        assert not re.search(r'href="https?://', html.split("<body")[1]), slug
    assert "langkraft" not in html.lower() and "—" not in html and "–" not in html, slug
    (ROOT / ("upwork/work" if upwork else "work") / f"{slug}.html").write_text(html)


for slug, p in PROJECTS.items():
    page(slug, p, False)
    page(slug, p, True)
    print("built", slug)
