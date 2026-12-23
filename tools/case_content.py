"""Content for the project case studies (layout v3). Facts come from the existing pages only."""

from case_layout2 import BACKOFFICE

GH = "https://github.com/amanpreet-9120/"

PROJECTS = [dict(BACKOFFICE, cta_title="Have a complex back-office workflow?",
                 cta_text="Let's explore how AI agents could automate it while keeping your team in control.")]

PROJECTS.append(dict(
    slug="vendor-negotiations",
    tag="Automated vendor negotiations · Hospitality",
    title="Hotel rate negotiations that close in days, not weeks",
    sub="An AI agent runs each negotiation round from one chat: it contacts vendors from Outlook, reads every reply and PDF quote, and compares the rates. A person signs off every winning rate.",
    client="An award-winning inbound tour operator for Australia and New Zealand",
    impact=[("3-5 days", "To close a negotiation, down from over two weeks"),
            ("10+", "Vendors compared in each round"),
            ("5", "Outlook mailboxes in production"),
            ("3-4 months", "From start to production")],
    figures=[("vendor-negotiations-batch.jpg", "A rate desk web app. The operations team asks for rates for 24 guests in Queenstown for three nights, and the agent compares hotel quotes as they arrive.",
              "A negotiation round", "Quotes are compared as they arrive, an unclear one is put on hold, and the team confirms the winner."),
             ("vendor-pdf-extraction.jpg", "A hotel's PDF group quotation on the left. On the right, the extracted quote: stay dates, room type, rate as quoted, inclusions, tax, cancellation terms and validity, plus a standardised rate of NZ$235.75 per room per night including GST and breakfast.",
              "From PDF quote to comparable rates", "OCR reads the PDF and the agent fills the same standard fields for every vendor. Rates are then standardised (per room, per night, tax and inclusions accounted for), so every quote is compared like for like.")],
    fig_note="Example screens with sample hotels and rates. Click any screen to see it full size.",
    problem=["Negotiations ran across long email threads and several mailboxes, and quotes arrived as PDF attachments that were compared by hand.",
             "Mistakes with real vendors, like sending the same request twice, were costly."],
    solution="One chat workspace where the operations team starts each round. The agent drafts and sends the requests, reads every reply and PDF quote, compares the rates, and holds anything unclear until the team confirms.",
    built="I built the agent, the n8n send and receive workflows and the Outlook integration, and took it to production in about 3-4 months.",
    stages=[("Team chat", "The operations team starts each round"),
            ("Agent", "Gemini or GPT drafts emails and decides the next step", "ai"),
            ("Send workflow", "n8n sends from the right Outlook mailbox"),
            ("Receive workflow", "Checks 5 mailboxes every minute and reads PDF quotes"),
            ("Team signs off", "Rates compared, winner confirmed by a person", "human")],
    layers=[("Integrations", ["Microsoft Graph", "Outlook (5 mailboxes)", "Client's platform (PHP, MySQL)"]),
            ("AI models", ["Gemini", "OpenAI GPT"]),
            ("Workflows", ["n8n", "OCR for PDF quotes"]),
            ("Data", ["MySQL batches, vendor records and chat memory"])],
    controls=["Trial mode sends every email to a safe mailbox", "Every email checked against those already sent", "Unclear quotes paused until confirmed", "Every step traced, logs kept for 14 days"],
    safe=[("People sign off every rate", "No winning rate is confirmed until a person approves it."),
          ("Trial runs never reach vendors", "In trial mode, every outgoing email goes to a controlled mailbox instead of the vendor."),
          ("No duplicate sends", "Every email is checked against those already sent, and anything with unclear quote details waits for the team.")],
))

PROJECTS.append(dict(
    slug="sales-assistant",
    tag="Sales pipeline assistant · Claude and HubSpot",
    title="A sales assistant inside Claude that keeps HubSpot up to date",
    sub="Reps ask Claude about their pipeline in plain English. An MCP server answers from live HubSpot data and changes nothing until the rep approves.",
    meta=("Used by", "A sales team of 10+ reps, on a private build connected to their HubSpot"),
    impact_note="Time saved was measured from the team's usage. The team runs a private client build; the screens below come from the open-source version, on sample data.",
    impact=[("3-5 hours", "Saved per rep each week, across a team of 10+"),
            ("11 s → 2 s", "To look up an account"),
            ("Weekly", "At-risk deals flagged, with the reason"),
            ("Exact", "Weighted forecasts match the HubSpot deal board")],
    links=[("View the open-source version", GH + "crm-mcp-server")],
    figures=[("sales-assistant-at-risk.jpg", "A rep asks which deals need attention this week. The assistant lists four flagged deals with value, owner and the reason each was flagged.",
              "Deals that need attention", "Each flagged deal comes with the reason, so reps know what to do next."),
             ("sales-assistant-approve.jpg", "A rep asks to move a deal's close date and log a call. The assistant shows the old and new values, then asks permission before changing anything.",
              "Updating a deal", "The change is previewed and only written to HubSpot after the rep approves.")],
    fig_note="Screens use sample data from the open-source version, not client data. Click any screen to see it full size.",
    problem=["Reps spent time digging through the CRM to find which deals needed attention, and logging calls and next steps was manual and often skipped.",
             "Forecasts drifted from what the deal board showed."],
    solution="An assistant reps use inside Claude. Six tools search deals, look up accounts, summarise the pipeline, flag deals at risk, log calls and emails, and update deals, with the sales team's rules applied in code.",
    built="I wrote the Python MCP server, the HubSpot data layer and the business rules, using Claude Code as my coding agent, with a 29-test suite run on every change.",
    stages=[("Rep in Claude", "Web, desktop, mobile or Claude Code"),
            ("MCP server", "Six tools, a sales playbook and a weekly review", "ai"),
            ("Business rules", "Risk, priority and forecast logic in code"),
            ("Rep approves", "Every change previewed before it is written", "human"),
            ("HubSpot", "Deals, companies, contacts and activity")],
    layers=[("Integrations", ["HubSpot CRM API (v3)"]),
            ("AI", ["Claude (desktop, web, mobile, Claude Code)"]),
            ("Protocol", ["MCP over stdio", "Streamable HTTP", "Bearer-token access"]),
            ("Code and data", ["Python", "SQLite sample CRM"])],
    controls=["Tools marked read-only or data-changing", "Preview, then approve, for every update", "Caching and rate-limit retries", "Every tool call logged with time, size and errors", "29 tests through a real MCP client"],
    safe=[("Asks before changing anything", "Claude asks the rep before it changes anything in HubSpot."),
          ("Preview, then approve", "Deal updates are shown first and only written after the rep approves."),
          ("Read-only mode", "A read-only mode lets anyone try it safely, for example when it is shared publicly.")],
))

PROJECTS.append(dict(
    slug="mcp-bigquery",
    tag="BigQuery analytics inside Claude · Analytics SaaS",
    title="Answers from company data in seconds, straight from Claude",
    sub="Users of a business analytics platform ask Claude about their data. An MCP connector hands each question to the platform's AI engine, which plans, checks and writes the SQL for that specific user.",
    client="A business analytics platform",
    impact=[("Seconds", "For answers that used to take a day or more through an analyst"),
            ("Per user", "Each person sees only the data they're allowed to see"),
            ("Cost limit", "Checked before any query runs"),
            ("Live", "In use by the platform's customers")],
    figures=[("bigquery-answer.jpg", "A user asks which regions grew fastest last quarter. The assistant answers with a table of five regions, their revenue and growth.",
              "Asking a business question", "The answer covers only the regions this user is allowed to see."),
             ("bigquery-cost-limit.jpg", "A user asks for every order line since 2019 by day. The assistant explains the query would scan 3.1 TB, over the 200 GB limit, so it was not run, and offers cheaper options.",
              "A question that would cost too much", "It is stopped before running, and cheaper options are offered.")],
    fig_note="Example screens with sample figures. Click any screen to see it full size.",
    problem=["Claude needed a safe way to reach the platform's features and data. Customer figures are sensitive, and access differs per user.",
             "Warehouse queries cost money, and the AI can misread a question."],
    solution="An MCP connector gives Claude a short list of safe actions. Each question goes to the platform's AI engine, which works out the question, plans the query, checks the plan and writes the SQL for the person asking.",
    built="I built the MCP server, the query-planning engine and the per-user access layer.",
    stages=[("Claude", "Desktop or Claude Code"),
            ("MCP server", "A short list of safe actions"),
            ("AI engine", "Understands, plans, checks, then writes the SQL", "ai"),
            ("Data API", "Knows who is asking and what they may see"),
            ("BigQuery", "Query runs within cost limits")],
    layers=[("Integrations", ["Claude over MCP", "Google BigQuery"]),
            ("AI models", ["OpenAI GPT", "Vertex AI Gemini"]),
            ("Engine", ["LangGraph", "FastAPI", "Cloud Run"]),
            ("Data and tracing", ["Postgres", "Qdrant", "LangSmith"])],
    controls=["Per-user access on every request", "Customer figures masked before the model writes", "Cost check before any query runs", "Three safe trial modes", "Every step traced"],
    safe=[("People see only what they're allowed to", "Every data request carries the person asking, so each user sees only their own data."),
          ("Figures masked from the model", "Customer numbers are masked before a model writes, and sensitive answers run on a separate route."),
          ("No surprise query bills", "A query over the cost limit is stopped with a clear message, and cheaper options are offered.")],
))

PROJECTS.append(dict(
    slug="product-discovery",
    tag="Conversational product discovery · E-commerce",
    title="Finding the right product in under 2 minutes, by conversation",
    sub="An AI advisor inside a promotional merchandise platform. Buyers describe what they need, refine it in chat, and the product panel updates instantly.",
    client="A promotional merchandise platform",
    impact=[("Under 2 min", "To find the right product, down from up to 10"),
            ("70,000", "Products searchable in plain English"),
            ("200+", "Suppliers"),
            ("7", "Hard filters always applied")],
    impact_note="Times observed from real buyers using the platform.",
    figures=[("product-discovery-brief.jpg", "A merchandise website with a product advisor chat. The buyer asks for eco-friendly gifts for 200 staff, under 15 dollars each, and matching products appear.",
              "A buyer's brief", "The advisor turns the brief into filters and shows matching products straight away."),
             ("product-discovery-refine.jpg", "The buyer types make it red. A colour filter is added while the other filters stay.",
              "Refining in conversation", "\"Make it red\" changes one filter. Price, quantity, delivery date and eco-friendly stay.")],
    fig_note="Example screens with a sample store and products. Click any screen to see it full size.",
    problem=["70,000 products from 200+ suppliers, and filters alone can't capture a brief like \"eco-friendly gifts for 200 staff, under $15, by March\".",
             "Changing one detail meant resubmitting the form and losing the context."],
    solution="An AI advisor, written in Python, that turns a buyer's brief into a product search. What the buyer wants is kept separate from hard limits like price, quantity and delivery date, so each follow-up refines the same search instead of starting over.",
    built="I built it directly on the model and vector search APIs, without an orchestration framework, for speed and full control.",
    stages=[("Buyer message", "A brief, then follow-ups"),
            ("Intent", "A small, fast model returns the search and filters", "ai"),
            ("Search", "Qdrant semantic search with 7 hard filters"),
            ("Answer", "A larger model, using only the products returned"),
            ("Product panel", "Refreshes instantly, no form to resubmit")],
    layers=[("Integrations", ["Client's PHP / Laravel store"]),
            ("AI models", ["OpenAI GPT (small and large)", "OpenAI embeddings"]),
            ("Search", ["Qdrant vector search"])],
    controls=["Hard limits kept separate from preferences", "Answers only from the products returned", "Every prompt, reply and filter logged"],
    safe=[("Never invent product data", "If a detail isn't in the product record, the advisor says so."),
          ("Hard limits always apply", "Price, quantity, colour and delivery date are applied as filters on every search."),
          ("Everything logged", "Every prompt, reply and filter is logged, so any answer can be checked.")],
))

PROJECTS.append(dict(
    slug="creative-engine",
    tag="Marketing creative engine · Multi-agent AI",
    title="From one brief to finished, on-brand campaign assets in under an hour",
    sub="Five AI agents work like a creative team: they check the brief, learn from past winners, write the copy, design the image and check it before delivery.",
    meta=("Used by", "The client's marketing team, for real campaigns"),
    impact=[("Under 1 hour", "From brief to finished assets, down from several days"),
            ("10-25", "Finished assets from each brief"),
            ("5", "Specialist agents"),
            ("Every asset", "Checked for clarity and size before delivery")],
    figures=[("creative-engine-campaign.jpg", "A creative studio web app. The brief for an autumn sale on the left, and the finished social posts, banners and email headers on the right.",
              "One brief, a full campaign", "12 checked assets in 39 minutes. Two were redone for logo spacing before the team saw them.")],
    fig_note="Example screen with a sample brand. Click the screen to see it full size.",
    problem=["Producing dozens of variations of an asset for one campaign was impractical, and banners, social posts and emails needed heavy designer time.",
             "Logo placement, call-to-action style and layout were inconsistent."],
    solution="The team writes a short brief in plain English. Five agents turn it into finished social, banner and email assets in the exact size each channel needs, grounded in the client's past best performers.",
    built="I built the agent team, the brand memory and the quality-check step.",
    stages=[("Brief", "Plain English, minimal input"),
            ("Input agent", "Checks the brief and fills gaps"),
            ("Research agent", "Finds past winners in the brand memory"),
            ("Creative agent", "Copy plus a precise visual blueprint", "ai"),
            ("Designer and QA", "Generate the image, check clarity and size")],
    layers=[("AI", ["CrewAI agent team", "Gemini (text and image)"]),
            ("Brand memory", ["ChromaDB"]),
            ("Service", ["FastAPI", "Pillow", "OpenCV"]),
            ("Integrations", ["Client's PHP app"])],
    controls=["QA agent checks clarity, logo and exact size", "Failed assets redone automatically", "New work grounded in past winners"],
    controls_title="Quality controls",
    safe_title="Quality controls",
    safe=[("Learn from past winners", "New work is grounded in the client's best-performing assets, so it stays on brand."),
          ("A precise visual blueprint", "The copy agent writes an exact brief for the designer agent, which keeps output consistent."),
          ("Built-in QA", "A final agent checks every asset before delivery, and anything that fails is redone.")],
))

PROJECTS.append(dict(
    slug="front-desk-agents",
    tag="Healthcare · Agentic AI",
    title="Front desk agents for physical therapy clinics",
    sub="Agents turn faxed referrals into draft patient records and answer routine patient texts. Staff approve anything that matters.",
    meta=("Type", "Product build, tested on sample patients with no real health data"),
    impact_title="Results",
    impact=[("0", "Misread fields reached a record. Every field the agent was unsure of was highlighted for a person instead"),
            ("0", "Duplicate records after forced restarts and retries"),
            ("93%", "Of fields read correctly on 60 sample faxes, by OCR alone"),
            ("88%", "Of routine patient messages handled without staff, in trials")],
    demo_title="See it working",
    figures=[("front-desk-review.jpg", "Review screen: the faxed referral on the left, extracted fields on the right, with uncertain fields highlighted.",
              "Reading a poor fax", "A handwritten, poor-quality fax. The agent couldn't read the date of birth, so it left it empty and highlighted it instead of guessing."),
             ("front-desk-inbox.jpg", "Patient messages: the assistant offers three open slots and books the one the patient picks.",
              "Rescheduling by text", "The assistant offers real open slots and books only the one the patient confirms.")],
    fig_note="Sample patients and providers. Click any screen to see it full size.",
    problem=["Front desks re-type faxed referrals into the patient record system, and many of those referrals are poor scans or handwritten.",
             "A system that guesses at a field it cannot read is worse than one that leaves it blank. A wrong date of birth in a patient record is a clinical problem, not a data entry one.",
             "The same questions about opening hours, parking and what to bring take up much of the day.",
             "Anything that touches a patient record needs an approval step and an audit trail behind it."],
    solution="Two paths, both ending with a person. Faxed referrals are read into draft patient records that staff approve or edit before anything is saved. Routine patient texts are answered only from the clinic's own policy documents, and clinical, upset, urgent and billing messages go straight to staff without the agent attempting a reply.",
    built="I built it end to end: the fax reading, the agents, a shared MCP tool server that scopes and audits every tool call, and the staff app. Release checks run against hand-checked sample cases, and a failing case blocks the release.",
    stages=[("Fax or text", "Faxed referrals and patient messages"),
            ("Agent reads", "OCR, field checks, policy search, safety rules", "ai"),
            ("Shared tools", "One MCP server with scoped, audited tools"),
            ("Staff approve", "Drafts approved or edited by a person", "human"),
            ("Record updated", "Each approved action saved exactly once")],
    layers=[("Reading", ["OpenCV", "RapidOCR"]),
            ("AI models", ["Claude", "OpenAI", "AWS Bedrock"]),
            ("Tools", ["MCP (stdio and OAuth HTTP)"]),
            ("App and data", ["Python", "FastAPI", "SQLite"])],
    controls=["Release blocked if a hand-checked case fails", "Each approval saved exactly once", "Logs redacted to record IDs", "Safety rules run before the model"],
    safe=[("Safety rules before the model", "Clinical, upset, urgent and billing messages always go to a person."),
          ("Answers only from policy", "Every time, price and number in a reply must appear in the clinic's documents, or the message goes to staff."),
          ("Uncertain means highlighted", "Fields the agent isn't sure of are highlighted for the reviewer, never guessed."),
          ("Saved exactly once", "An approved action is written once even if the process restarts part-way through, so a retry cannot create a second patient record for the same referral.")],
))

PROJECTS.append(dict(
    slug="voice-receptionist",
    tag="Clinics · Voice AI",
    title="A voice receptionist that answers every call on the first ring",
    sub="A voice agent answers inbound calls, runs patient intake, checks the live calendar and books the appointment, handing off to staff when needed.",
    meta=("Type", "Product build, configurable per clinic"),
    impact_title="What it does",
    impact=[("24/7", "Calls answered on the first ring"),
            ("Live calendar", "Checks availability and books the slot"),
            ("Emergencies", "Callers told to contact emergency services right away"),
            ("Hand-offs", "Calls it can't resolve go to staff with a summary")],
    figures=[("voice-receptionist-dashboard.jpg", "A clinic's live call dashboard. A list of the day's calls shows bookings, one call sent to staff and one caller told to contact emergency services.",
              "The staff dashboard", "After an evening call: intake, urgency check, booking and confirmation, with nothing left for staff to do.")],
    demo_title="See it working",
    fig_note="Example screen with a sample clinic and callers. Click the screen to see it full size.",
    problem=["Calls outside office hours went to voicemail, and front-desk staff spent much of the day on scheduling calls.",
             "Each receptionist collected intake details differently."],
    solution="A voice agent that answers every call, runs the same intake each time, judges urgency, matches the caller to the right doctor and books the slot. Staff see every call, transcript and booking on a live dashboard.",
    built="I built it as a product, configurable per clinic: doctors, opening hours and triage rules.",
    stages=[("Patient calls", "Any time, any day"),
            ("Vapi", "Phone line, speech to text and voice"),
            ("Claude", "Intake, urgency triage, doctor matching", "ai"),
            ("Booking tools", "Checks the live calendar and books the slot"),
            ("Dashboard", "Booking, transcript and every action, for staff", "human")],
    layers=[("Voice", ["Vapi", "Deepgram"]),
            ("AI model", ["Claude"]),
            ("Integrations", ["Google Calendar API"]),
            ("App", ["FastAPI", "Live staff dashboard"])],
    controls=["Emergency keywords redirect the caller", "Unresolved calls handed to staff with a summary", "Every tool call visible with inputs and outputs"],
    safe=[("Emergency detection", "Emergency keywords send the caller to emergency services immediately."),
          ("Human escalation", "When the agent can't resolve a call, staff get it with a full summary."),
          ("Full visibility", "Every call, transcript and action shows on a live dashboard.")],
))

PROJECTS.append(dict(
    slug="claims-extraction",
    tag="Insurance · Document AI · Open source",
    title="Insurance claim files read, sourced and checked before they reach a carrier",
    sub="A pipeline reads a full property insurance claim file, and code checks every value against its source before a reviewer approves the package. It runs offline or with Claude.",
    meta=("Type", "Open-source project, tested on a sample claim with seven deliberately planted errors"),
    impact_title="Results",
    impact=[("354 / 360", "Values correct. The other 6 are on a scanned form the offline parser can't read, so they were flagged for a person, not guessed"),
            ("0", "Values read wrong"),
            ("6 of 7", "Planted mistakes caught. The one missed is on the unreadable scan"),
            ("0", "False alarms")],
    impact_note="Scored against an answer key on the sample claim, using the offline parser that runs without an API key. In live mode Claude also reads the scan; that mode hasn't been scored on this sample yet.",
    links=[("Try it live", "/claims-extraction-demo/"), ("View the code", GH + "claims-extraction-demo")],
    demo_title="See it working",
    figures=[("claims.jpg", "The claims review page: the documents that arrived, the steps the pipeline took, and seven issues held for a person.",
              "A claim file, checked", "What arrived, what the pipeline did, and the issues it held for a person.")],
    fig_note="Sample claim file. Click the screen to see it full size.",
    problem=["A claim file mixes long estimates, policies, reports, scanned forms, photos and ledgers, and mistakes like wrong line maths or a deductible applied twice are easy to miss by hand.",
             "A wrong number sent to a carrier is costly, so every figure needs a source a person can check."],
    solution="A pipeline where Claude reads every document, every value comes back with the page and exact text it came from, and code checks the maths, dates, limits and deductible. The package stays a draft until a reviewer approves it.",
    built="I built the pipeline, the checks and the scoring against an answer key, so every run is measured.",
    stages=[("Intake", "Read-only from Google Drive or Gmail"),
            ("Read", "Claude reads PDFs, photos and scans", "ai"),
            ("Source every value", "Page and exact text, confirmed by code"),
            ("Check in code", "Maths, duplicates, dates, limits, deductible"),
            ("Reviewer approves", "Blocked while issues are open", "human")],
    layers=[("AI model", ["Claude API (structured outputs)"]),
            ("Integrations", ["Google Drive API", "Gmail API", "MCP tools for Claude Code"]),
            ("Code", ["Python"]),
            ("Output", ["PDF and HTML claim package"])],
    controls=["Every value traced to its page and text", "Checks run in code, not in the model", "Approval blocked while issues are open", "Tests use fakes, never real APIs"],
    safe=[("Source every value", "Anything code can't find on its page is left out of the package."),
          ("Checks in code, not the model", "Line maths, subtotals, dates, limits and the deductible are checked by code."),
          ("Unreadable means flagged", "A page that can't be read is reported for a person instead of guessed.")],
))



# Technology stacks, reviewed: one standard layer order on every page
# (Integrations, AI models, Application, Data, Infrastructure where known), each tool listed once,
# only tools from the original stack lists, and controls that say how, not what (the guardrails say what).
STACKS = {
    "back-office-agents": dict(
        built="I led the solution architecture and end-to-end development. Oskar, the central orchestrator, receives every request and routes it to one of thirteen specialist agents, grouped by area of the business. Their output goes through code checks, and a person approves anything risky.",
        agent_groups=[("Bookings", [("Emily", "Booking emails"), ("Alex", "API bookings"), ("Onyx", "Online bookings"), ("Travis", "Transfers"), ("Holly", "Hotels")]),
                      ("Finance and contracts", [("Connor", "Contracts"), ("Penny", "Payments")]),
                      ("Itineraries and quotes", [("Eva", "Itineraries"), ("Iris", "Import/export"), ("Sally", "Validation")]),
                      ("Operations", [("Reshma", "Menus"), ("Master Email", "Inboxes"), ("Ada", "Ops assistant")])],
        layers=[("Integrations", ["Outlook email (supplier, customer, bank)", "Supplier APIs", "Supplier websites", "Client's booking platform", "Spreadsheet import and export"],
                 "Where requests come in and where results are written back"),
                ("Agent runtime and orchestration", ["Oskar, the central orchestrator", "13 specialist agents", "Python agent runtime", "Job queue and workers"],
                 "Routes every request to the right agent and runs it"),
                ("AI models", ["Claude", "OpenAI GPT", "Gemini", "Automatic fallback across providers"],
                 "Read, reason and draft, with no single provider as a dependency"),
                ("Agent tools", ["Playwright browser automation", "n8n workflow automation and integrations", "Deterministic time solver for itineraries"],
                 "What the agents use to act: book, send and schedule"),
                ("Data and retrieval", ["MySQL booking data", "Qdrant retrieval over reference data"],
                 "The facts agents work from, never invented by a model"),
                ("Validation", ["Schema validation with one repair attempt", "Checks against bookings, allergens and contracts", "Verbatim quote checks", "Staff review queue"],
                 "Every output is checked before anything is sent or saved"),
                ("Observability", ["Trace ID on every model call", "Tokens, latency and cost per call", "Cost ledger", "Redacted logs", "Regression test suite"],
                 "Every step can be traced, costed and tested")],
        controls_title="Reliability and governance",
        controls=["Retries and shared circuit breakers skip a provider that is down", "If every AI provider fails, the work goes to a person", "Itineraries that can't fit real opening hours go to a person, never faked", "Nothing involving money or cancellations happens without approval"]),
    "vendor-negotiations": dict(
        layers=[("Integrations", ["Microsoft Graph", "5 Outlook mailboxes, checked every minute", "Client's platform (PHP)"], "Where requests come in and where results are written back"),
                ("Agent runtime and orchestration", ["n8n send workflow", "n8n receive workflow"], "Runs each negotiation round, from request to comparison"),
                ("AI models", ["Gemini", "OpenAI GPT"], "Draft the emails and decide the next step, switchable per deployment"),
                ("Document reading", ["OCR for PDF quotes", "Standard quote fields: dates, room type, rate, inclusions, tax, terms", "Rates standardised per room, per night"], "Turns every PDF quote into rates that can be compared like for like"),
                ("Data and retrieval", ["MySQL: batches, vendor records, chat memory"], "Keeps every round, vendor and conversation"),
                ("Observability", ["Trace ID on every step", "14-day log retention"], "Every step of every round can be traced")],
        controls_title="Reliability and governance",
        controls=["Trial-mode redirect for all outgoing mail", "Before every send, a check that the vendor hasn't already been contacted in this round", "Actions paused when quote details are missing"],
        safe=[("People sign off every rate", "No winning rate is confirmed until a person approves it."),
              ("Unclear quotes wait", "A quote the agent can't read with confidence is put on hold for the team."),
              ("Safe to test", "New versions are tried in a mode where no email can reach a real vendor.")]),
    "sales-assistant": dict(
        layers=[("Integrations", ["HubSpot CRM API (v3)"], "The live CRM the assistant reads and updates"),
                ("Agent interface", ["MCP server", "6 tools", "Sales playbook resource", "Weekly review prompt", "stdio and Streamable HTTP"], "How Claude reaches the CRM"),
                ("Agent runtime and orchestration", ["Python"], "Runs the tools and the sales team's business rules"),
                ("AI models", ["Claude"], "Understands the rep's question and calls the right tool"),
                ("Data and retrieval", ["HubSpot (live)", "SQLite sample CRM"], "Where every answer comes from"),
                ("Deployment", ["Docker image", "Render deploy with a health check", "Public version runs read-only", "Bearer token for private deployments"], "How the server is shipped and run")],
        controls_title="Reliability and governance",
        controls=["Tools tagged read-only or data-changing", "Bearer-token access on the hosted endpoint", "Parallel reads, caching and rate-limit retries", "Tool-call logging: time, size, errors", "29 tests through a real MCP client"]),
    "mcp-bigquery": dict(
        layers=[("Integrations", ["Google BigQuery"], "Where the company data lives"),
                ("Agent interface", ["MCP server", "Named tools: briefing, about, usage"], "A short list of safe actions Claude can call"),
                ("Agent runtime and orchestration", ["Python", "LangGraph", "FastAPI", "sqlglot SQL validation"], "Works out the question, plans, checks and writes the SQL"),
                ("AI models", ["OpenAI GPT", "Vertex AI Gemini, a separate route for sensitive answers"], "Understand the question and write the query and answer"),
                ("Data and retrieval", ["Postgres", "Qdrant"], "Platform data and search"),
                ("Observability", ["LangSmith tracing"], "Every step can be traced"),
                ("Deployment", ["Google Cloud Run", "Private network (VPC)"], "Where the engine runs")],
        controls_title="Reliability and governance",
        controls=["User identity carried on every data request", "Customer figures masked before generation", "Query cost estimated before execution", "Dry-run, plan-only and approval trial modes"]),
    "product-discovery": dict(
        layers=[("Integrations", ["Client's PHP / Laravel store"], "Where buyers ask and products are shown"),
                ("Agent runtime and orchestration", ["Python", "Direct calls to the model and vector APIs"], "No orchestration framework, for speed and full control"),
                ("AI models", ["Small, fast GPT model for intent", "Larger GPT model for answers", "OpenAI embeddings"], "Each step uses the right-sized model"),
                ("Data and retrieval", ["Qdrant vector search", "Index updated on every product change"], "Finds matching products among 70,000")],
        controls_title="Reliability and governance",
        controls=["Intent returned as structured JSON", "7 hard filters applied on every search", "Replies grounded only in returned products", "Every prompt, reply and filter logged"],
        safe=[("Never invent product data", "If a detail isn't in the product record, the advisor says so."),
              ("Hard limits always apply", "Price, quantity, colour and delivery date are applied as filters on every search."),
              ("Change one detail, keep the rest", "A follow-up like \"make it red\" changes one filter and keeps everything else.")]),
    "creative-engine": dict(
        layers=[("Integrations", ["Client's PHP app"], "Where briefs come in and finished assets go back"),
                ("Agent runtime and orchestration", ["CrewAI", "Five agents: input, research, creative, designer, QA", "Python", "FastAPI"], "Runs the five-agent creative team"),
                ("AI models", ["Gemini (text and image)"], "Write the copy and generate the images"),
                ("Data and retrieval", ["ChromaDB brand memory", "Past assets with results", "Brand rules"], "Past winners and brand rules, matched to each brief"),
                ("Validation", ["Pillow size checks", "OpenCV clarity checks"], "Checks every asset before delivery")],
        controls_title="Quality controls",
        controls=["Exact size check per channel", "Image sharpness and clarity check", "Logo placement and spacing check", "Readable text check", "Redo with QA notes, a limited number of times", "Flagged to the team if it still fails"],
        safe_title="How it stays on brand",
        safe=[("Learn from past winners", "New work is grounded in the client's best-performing assets."),
              ("A precise visual blueprint", "The copy agent writes an exact brief for the designer agent, which keeps output consistent."),
              ("Nothing ships unchecked", "Every asset passes the quality checks before the team sees it.")]),
    "front-desk-agents": dict(
        layers=[("Integrations", ["Faxed referral PDFs", "Patient SMS and web chat"], "Where referrals and patient messages come in"),
                ("Agent interface", ["MCP (stdio and OAuth HTTP)"], "One shared tool server for agents and staff"),
                ("Agent runtime and orchestration", ["Python", "FastAPI"], "Runs the agents and the staff app"),
                ("AI models", ["Claude", "OpenAI", "AWS Bedrock"], "Draft records and replies, with the provider swappable"),
                ("Document reading", ["OpenCV", "RapidOCR"], "Cleans up and reads faxed referrals"),
                ("Data and retrieval", ["SQLite"], "Patient records and approvals")],
        controls_title="Reliability and governance",
        controls=["Field validators: provider ID, diagnosis code, dates, insurer ID", "Idempotent approvals: each saved exactly once", "Audit log of every approval", "Redacted logs with record IDs only", "Release gate on hand-checked cases"]),
    "voice-receptionist": dict(
        layers=[("Integrations", ["Phone line", "Google Calendar API"], "Where calls come in and bookings are made"),
                ("Agent runtime and orchestration", ["Python", "FastAPI booking tools"], "The tools the agent calls to check and book"),
                ("AI models", ["Claude"], "Runs intake, urgency triage and doctor matching"),
                ("Voice", ["Vapi: phone line, speech and voice", "Deepgram speech recognition"], "Turns speech into text and replies into speech")],
        controls_title="Reliability and governance",
        controls=["Emergency keyword detection", "Hand-off to staff with a call summary", "Live staff dashboard: every call, transcript and tool call", "Per-clinic configuration: doctors, hours, triage"],
        safe=[("Emergencies first", "Emergency keywords stop the booking and tell the caller to contact emergency services immediately."),
              ("A person when it's unsure", "Any call the agent can't resolve goes to staff, with a full summary."),
              ("Nothing hidden from staff", "Every call, transcript and booking shows on a live dashboard.")]),
    "claims-extraction": dict(
        layers=[("Integrations", ["Google Drive API (read-only)", "Gmail API (read-only)"], "Where claim files are picked up"),
                ("Agent interface", ["MCP tools for Claude Code"], "Run the whole pipeline from Claude Code"),
                ("Agent runtime and orchestration", ["Python"], "Runs the pipeline end to end"),
                ("AI models", ["Claude API", "Structured outputs to a strict JSON schema"], "Reads every document into structured fields"),
                ("Document reading", ["PDFs read as documents", "Photos read as images", "Scans read from the page image", "Offline rule-based parser, no AI"], "Live mode uses Claude Opus 5.5; the offline parser needs no API key and produced the scored results")],
        controls_title="Reliability and governance",
        controls=["Source check on every value: page and exact text", "Rule checks in code: maths, dates, limits, deductible", "Approval blocked while issues are open", "Tests with fake Drive, Gmail and model", "Every run scored against an answer key"]),
}
ARCH = {
    "vendor-negotiations": dict(
        cycle=[("Team asks", "Starts a round from the rate desk chat", "human"),
               ("Agent drafts", "Gemini or GPT writes each vendor request", "ai"),
               ("Send", "n8n checks it hasn't already been sent, then sends from the right mailbox"),
               ("Vendors reply", "By email, often with a PDF quote"),
               ("Receive and read", "n8n checks 5 mailboxes every minute; OCR reads the PDF"),
               ("Compare", "The agent compares rates and holds unclear quotes", "ai"),
               ("Team approves", "A person confirms the winning rate", "human")],
        arch_band="Microsoft Graph for Outlook  ·  MySQL keeps every round, vendor and conversation  ·  trace ID on every step, logs kept 14 days"),
    "sales-assistant": dict(
        arch=[("Where reps work", "Claude", ["Claude Desktop and Claude Code", "Web and mobile", "Plain-English questions"]),
              ("Agent interface", "MCP server", ["6 tools", "Sales playbook resource", "Weekly review prompt", "stdio or Streamable HTTP"], "ai"),
              ("Business rules", "Python", ["Deal risk", "Priority", "Weighted forecast"]),
              ("Data layer", "Reads and writes", ["Parallel reads", "Caching", "Rate-limit retries"]),
              ("CRM", "HubSpot", ["Deals", "Companies", "Contacts", "Activity"])],
        arch_band="Every change is previewed and written only after the rep approves  ·  read-only mode for public sharing  ·  every tool call logged"),
    "mcp-bigquery": dict(
        arch=[("Where users ask", "Claude", ["Claude Desktop", "Claude Code"]),
              ("Agent interface", "MCP server", ["A short list of safe actions"]),
              ("AI engine", "LangGraph on Cloud Run", ["Router", "Planner", "Plan judge", "SQL composer", "SQL validated with sqlglot"], "ai"),
              ("Access layer", "Data API", ["Service key plus the acting user", "Masks customer figures", "Estimates query cost first"], "human"),
              ("Warehouse", "Google BigQuery", ["Runs only within cost limits", "Returns only permitted data"])],
        arch_band="OpenAI GPT, and Vertex AI Gemini for sensitive answers  ·  Postgres and Qdrant  ·  every step traced in LangSmith"),
    "product-discovery": dict(
        arch=[("Buyer", "Chat on the store", ["A brief in plain English", "Follow-ups like \"make it red\""]),
              ("Intent", "Small, fast GPT model", ["Returns search text", "Returns 7 hard filters as JSON"], "ai"),
              ("Search", "Qdrant vector search", ["Semantic search", "Hard filters always applied", "Relevance cut-off", "70,000 products"]),
              ("Answer", "Larger GPT model", ["Uses only the products returned", "Never invents product data"], "ai"),
              ("Store", "Product panel", ["Refreshes instantly", "No form to resubmit"])],
        arch_band="Catalogue indexed into Qdrant on every product change  ·  built directly on the model and vector APIs  ·  every prompt, reply and filter logged"),
    "creative-engine": dict(
        arch=[("Team", "Brief", ["Plain English", "Minimal input"]),
              ("Agent 1", "Input agent", ["Checks the brief", "Fills the gaps"]),
              ("Agent 2", "Research agent", ["Finds similar past winners in ChromaDB", "Same channel only", "Brings the brand rules"]),
              ("Agent 3", "Creative agent", ["Writes the copy", "Writes a precise visual blueprint"], "ai"),
              ("Agents 4 and 5", "Designer and QA agents", ["Generate the image with Gemini", "Check size, clarity, logo and text", "Redo with QA notes, then flag to the team"])],
        arch_band="CrewAI team on Python and FastAPI  ·  called from the client's PHP app  ·  10-25 checked assets per brief"),
    "front-desk-agents": dict(
        arch=[("Comes in", "Faxes and messages", ["Faxed referrals", "Patient SMS and web chat"]),
              ("Document reading", "OpenCV and RapidOCR", ["Cleans up poor faxes", "Validates each field"]),
              ("Agents", "Claude, OpenAI or Bedrock", ["Draft patient records", "Answer from clinic policy only", "Safety rules run first"], "ai"),
              ("Agent interface", "Shared MCP server", ["Scoped, audited tools", "Used by agents and staff"]),
              ("Staff", "Approve or edit", ["Uncertain fields highlighted", "Each approval saved once"], "human")],
        arch_band="Python, FastAPI and SQLite  ·  logs redacted to record IDs  ·  release blocked if a hand-checked case fails"),
    "voice-receptionist": dict(
        arch=[("Caller", "Patient calls", ["Any time, any day"]),
              ("Voice", "Vapi and Deepgram", ["Phone line", "Speech to text", "Voice replies"]),
              ("AI agent", "Claude", ["Patient intake", "Urgency triage", "Doctor matching"], "ai"),
              ("Booking tools", "FastAPI", ["Checks the live calendar", "Books the slot"]),
              ("Staff", "Live dashboard", ["Every call and transcript", "Hand-offs with a summary"], "human")],
        arch_band="Emergency keywords stop the booking and tell the caller to contact emergency services  ·  configurable per clinic"),
    "claims-extraction": dict(
        arch=[("Intake", "Drive and Gmail", ["Google Drive (read-only)", "Gmail attachments (read-only)"]),
              ("Document reading", "Claude or offline parser", ["PDFs, photos and scans", "Structured JSON output"], "ai"),
              ("Source check", "Every value", ["Page and exact text", "Confirmed by code"]),
              ("Rule checks", "In code", ["Line maths and duplicates", "Dates, limits, deductible"]),
              ("Reviewer", "Approves the package", ["Blocked while issues are open"], "human")],
        arch_band="Python pipeline  ·  MCP tools for Claude Code  ·  every run scored against an answer key"),
}

DEEP = {
    "back-office-agents": dict(deep=dict(
        title="Under the hood",
        intro="The code below is from a working version I built for this project, not the client's production code. It follows the same design as the production platform.",
        blocks=[
            dict(type="code", title="Routing and the fallback chain", items=[
                ("How a request is routed", "agents/router.py (shortened)", 'ROUTES = {\n    "booking-intake":    "read and classify an inbound email",\n    "itinerary-planner": "build a day-by-day itinerary for a quote",\n    "pre-validation":    "check a quote before operations",\n    "reconciliation":    "match bank receipts to invoices",\n    "contract-review":   "review a supplier contract",\n    "menu-planner":      "plan a dietary-safe group menu",\n    ...\n}\n\nr = llm.generate_json(LLMRequest(task="router.route",\n                                 schema=SCHEMA, ...)).data\nif r["agent"] == "none" or r["agent"] not in self.agents:\n    return Outcome("No agent matched", status="rejected")\nif "quote_no" in args and not self.repo.quote(args["quote_no"]):\n    return Outcome(f"Unknown quote {args[\'quote_no\']}",\n                   status="rejected")',
                 "The model only chooses an agent from a fixed list, using a JSON schema. Arguments are re-checked against the booking data before anything runs, so a mis-read quote number fails fast."),
                ("How every model call is made", "core/llm.py (shortened)", 'for provider in self.providers:\n    breaker = self.breakers.get(provider.name)\n    if not breaker.allow():          # provider is down: skip it\n        continue\n    try:\n        result, repaired = self._attempt(provider, req)\n    except (ProviderError, ValueError):\n        breaker.record_failure()     # opens after repeated failures\n        continue                     # fall through to the next provider\n    breaker.record_success()\n    return LLMResult(result, provider.name, ...)\n\nraise AllProvidersFailed(last_error)  # the agent hands it to a person',
                 "One chain for every agent: providers in order, a circuit breaker per provider, and a person as the last resort. The chain never invents an answer.")]),
            dict(type="steps", title="Inside one provider attempt", items=[
                ("Circuit check", "Skip the provider if its circuit is open", "chk"),
                ("Call with retries", "Backoff, honouring the provider's Retry-After"),
                ("Parse and validate", "JSON checked against the task's schema"),
                ("One repair attempt", "The validation errors are sent back once", "ai"),
                ("Still invalid?", "Count a failure and try the next provider", "chk")],
                note="After two failures in a row, a provider's circuit opens for 20 seconds, so later requests skip it instead of paying for retries."),
            dict(type="points", title="Tests and deployment", items=[
                ("70 automated tests", "The test suite covers the agents, the router, the fallback chain and the console, and runs without any API key."),
                ("Every call recorded", "Each model call is traced with its provider, tokens, latency and estimated cost, and logs pass through a redaction step for personal data and secrets."),
                ("Deployed with Docker", "It runs as a Docker container behind Caddy, which handles HTTPS certificates automatically."),
                ("Tested before every deploy", "Every push runs the tests, and the deploy only happens if they pass. The web server configuration is validated first.")])])),
    "claims-extraction": dict(deep=dict(
        title="Under the hood",
        intro="Everything below comes from the open-source repository and its saved run on the sample claim.",
        links=[("View the code on GitHub", GH + "claims-extraction-demo"), ("Try it live", "/claims-extraction-demo/")],
        blocks=[
            dict(type="calls", title="Every value carries its source", in_label="What the extractor returns", out_label="What code does with it", items=[
                ("A value from the policy", '{\n  "coverage_a": {\n    "value": 420000.0,\n    "page": 1,\n    "quote": "Coverage A - Dwelling: $420,000.00"\n  }\n}', 'Source check: verified\n  "Coverage A - Dwelling: $420,000.00"\n  is on page 1 of policy.pdf,\n  and it contains 420,000.\n\nIf the quote weren\'t on that page, the value\nwould be left out of the claim package.'),
                ("A planted mistake, caught", 'Estimate, page 2, line 9:\n"9  DRY 1/2  1/2 in. drywall - hung, taped,\n ready for paint  412.00 SF  2.18  35.93  1,025.09"', "Finding F02 (high): Line 9 doesn't add up (Kitchen)\n412 SF x $2.18 + tax $35.93 = $934.09,\nbut the estimate says $1,025.09 ($91.00 more).\n\nChecked by code, not by the model.")],
                note="Real output from the offline run on the sample claim, shortened."),
            dict(type="results", title="The result, explained", cols=("Measure", "What it means", "Result"), rows=[
                ("fields.correct", "Values that match the answer key exactly, out of 360", "354", "r"),
                ("fields.not_read", "Left empty: the values on the scanned proof of loss, which the offline parser can't read", "6", "w"),
                ("fields.wrong", "Values read but wrong, the dangerous kind", "0", "r"),
                ("planted.caught", "Planted mistakes that produced the right finding, out of 7", "6", "r"),
                ("planted.missed", "A different date of loss, written on the unreadable scan", "1", "w"),
                ("false_alarms", "Blocking findings that match no planted mistake", "0", "r"),
                ("source_check.verified", "Quoted values that code found on their stated page, out of 61", "61", "r")],
                note="Taken from evaluation.json in the repository's offline run."),
            dict(type="points", title="How it's tested", items=[
                ("A claim file with known answers", "The sample claim is generated with an answer key and seven planted mistakes, so every run can be scored, not just shown."),
                ("Wrong is worse than empty", "Values left empty are counted apart from values read wrong. Saying \"a person must read this page\" is an honest gap, not a false alarm."),
                ("Findings must match the mistakes", "A planted mistake only counts as caught if the right check fires; any other blocking finding counts as a false alarm."),
                ("Tests never touch real services", "13 automated tests use fakes for Google Drive, Gmail and the model, so they run anywhere without credentials.")]),
            dict(type="compare", title="Offline parser and Claude, side by side", cols=("", "Offline parser", "With Claude"), rows=[
                ("How it reads", "A rule-based parser of the PDF text layer, with no AI", "Claude Opus 5.5 reads each PDF as a document, photos as images and the scan from the page image"),
                ("The scanned proof of loss", "Can't read it, so it flags the page for a person", "Reads it; those values are shown with their page for a person to confirm, since code can't match a scan to text"),
                ("Output", "Every value with its page and exact text", "The same, kept to a strict JSON schema by structured outputs"),
                ("API key needed", "No", "Yes"),
                ("Checks afterwards", "The same source check and rule checks in code", "The same source check and rule checks in code"),
                ("Scored on the sample", "354 / 360 values, 6 of 7 mistakes, 0 false alarms", "Not scored yet")],
                note="In both modes, payments come from a CSV and photo dates from the image metadata, read by code with no AI.")])),
    "creative-engine": dict(deep=dict(
        title="Under the hood",
        intro="How five agents turn one brief into checked, on-brand assets, and what happens when an asset isn't good enough.",
        blocks=[
            dict(type="steps", title="What each agent hands to the next", items=[
                ("Input agent", "A structured brief: product, audience, offer, channels and sizes, with gaps filled"),
                ("Research agent", "The most similar past winners, with notes on what made them work"),
                ("Creative agent", "Headline, body and call to action, plus a visual blueprint: layout, colours, logo position", "ai"),
                ("Designer agent", "One finished image for every channel and size", "ai"),
                ("QA agent", "Passes each asset, or sends it back with notes", "chk")],
                note="The five agents run as a CrewAI team in Python, behind a FastAPI service the client's app calls."),
            dict(type="points", title="How brand memory finds the right past work", items=[
                ("What it stores", "Past campaign images and copy, each with how well it performed, plus the brand's rules for logo, colour and tone."),
                ("Matched to the brief", "The new brief is compared with past campaigns by similarity in ChromaDB."),
                ("Same channel only", "Only winners from the same channel or format are used, so a banner learns from banners."),
                ("Rules come with the examples", "Brand rules are retrieved alongside the past winners, so the blueprint follows them.")]),
            dict(type="points", title="What QA checks", items=[
                ("Exact size", "Every asset is the exact pixel size its channel needs, checked with Pillow."),
                ("Sharp and clear", "Image sharpness and clarity are checked with OpenCV."),
                ("Logo placement", "The logo is in the right place, with the right spacing around it."),
                ("Readable text", "Every line of text can be read.")]),
            dict(type="steps", title="When an asset fails", items=[
                ("QA flags it", "With the reason it failed", "chk"),
                ("Notes go back", "The designer agent gets QA's notes"),
                ("Designer redoes it", "A limited number of attempts", "ai"),
                ("Still failing?", "It goes to the team instead of being delivered", "chk")],
                note="In the example screen above (a sample brand), two of twelve assets were redone for logo spacing before the team saw them.")])),
    "product-discovery": dict(deep=dict(
        title="Under the hood",
        intro="How a buyer's message becomes a filtered product search, and how each follow-up refines it instead of starting over.",
        blocks=[
            dict(type="steps", title="Retrieval pipeline", items=[
                ("Buyer message", "A brief, or a follow-up like \"make it red\""),
                ("Intent", "A small, fast GPT model returns the search text and filters as JSON", "ai"),
                ("Keep the context", "New filters replace only what changed; the rest stay", "chk"),
                ("Embed", "The search text is embedded with OpenAI embeddings"),
                ("Search", "Qdrant finds similar products, with the hard filters applied"),
                ("Answer", "A larger GPT model replies using only the products returned", "ai"),
                ("Product panel", "Refreshes instantly, with the active filters shown")]),
            dict(type="calls", title="How a follow-up keeps earlier filters", in_label="Search after the first brief", out_label="After the buyer types \"make it red\"", items=[
                ("One change, everything else kept", '{\n  "search": "eco-friendly staff gifts people will use",\n  "filters": {\n    "eco_friendly": true,\n    "max_unit_price": 15,\n    "quantity": 200,\n    "deliver_by": "28 Mar"\n  }\n}\n→ 46 products', '{\n  "search": "eco-friendly staff gifts people will use",\n  "filters": {\n    "eco_friendly": true,\n    "max_unit_price": 15,\n    "quantity": 200,\n    "deliver_by": "28 Mar",\n    "colour": "red"          ← the only change\n  }\n}\n→ 14 products')],
                note="Simplified example matching the screens above, with sample products. What the buyer wants (the search text) is kept separate from hard limits (the filters), so a follow-up changes one without losing the other."),
            dict(type="points", title="How the catalogue is indexed", items=[
                ("What gets embedded", "Each product's name and description, its materials and features, and its supplier details are embedded with OpenAI embeddings and stored in Qdrant."),
                ("Always in sync", "The index updates whenever a product changes, so new stock, prices and supplier details are searchable straight away.")]),
            dict(type="points", title="When results or product data fall short", items=[
                ("A relevance cut-off", "Results below a similarity score are dropped before the answer is written."),
                ("A second check on relevance", "The answer model leaves out products that don't really fit the brief, even if they scored well."),
                ("Honest when nothing fits", "If nothing matches, the advisor says so and suggests which filter to loosen, instead of showing poor matches."),
                ("Missing details are marked, never invented", "If a product doesn't record a detail, such as colour, it is shown marked as not recorded. Products that clearly fall outside the limits never appear.")])])),
    "mcp-bigquery": dict(deep=dict(
        title="Under the hood",
        intro="How a plain-English question becomes a query that is checked, permitted and affordable before anything runs.",
        blocks=[
            dict(type="steps", title="From question to SQL", items=[
                ("Router", "Decides how the question should be handled", "ai"),
                ("Planner", "Plans which data and steps are needed", "ai"),
                ("Plan judge", "Checks the plan before any SQL is written", "ai"),
                ("SQL composer", "Writes the SQL from the checked plan", "ai"),
                ("SQL check", "The SQL is parsed and validated with sqlglot", "chk"),
                ("Cost check", "The scan is estimated; over the limit, it stops", "chk"),
                ("Data API", "Runs it with the platform's key plus the acting user"),
                ("BigQuery", "Returns only what that person may see")],
                note="The first four stages are nodes in a LangGraph pipeline, running on Cloud Run inside a private network."),
            dict(type="points", title="Permissions are enforced outside the model", items=[
                ("The AI never decides who sees what", "Every data request goes through the platform's own data API with its service key plus the person asking, so access rules are applied by the platform, not by a model."),
                ("Customer figures are masked", "Customer numbers are masked before a model writes anything, and sensitive answers run on a separate Vertex AI route."),
                ("A private network", "The engine runs on Cloud Run inside a private network (VPC)."),
                ("Every step is traced", "LangSmith records each stage, so any answer can be traced back to its plan and SQL.")]),
            dict(type="calls", title="A query stopped for cost", in_label="The question", out_label="What the user sees", items=[
                ("Full order history export", 'Show me every order line for every customer\nsince 2019, broken down by day.', "Not run: over the cost limit\n\nThis query would scan about 3.1 TB. Your limit is\n200 GB per question, so nothing was charged.\n\nTwo cheaper ways to get what you're likely after:\n  1. Monthly order totals per customer since 2019   38 GB\n  2. Every order line, by day, last 90 days         64 GB")],
                note="Example with sample figures, matching the screen above. Nothing is charged when a query is stopped."),
            dict(type="points", title="Stopping incorrect or unauthorised SQL", items=[
                ("A checked plan before any SQL", "The plan judge reviews each plan before SQL is written, and the plan is shown before anything runs."),
                ("SQL validated before it runs", "Generated SQL is parsed and validated with sqlglot before it runs."),
                ("Only permitted data comes back", "Even a valid query runs as the person asking, through the platform's data API."),
                ("Three safe trial modes", "Dry runs with a stand-in model, plan-only runs that validate SQL without running it, and consent runs where a person approves each query.")])])),
    "sales-assistant": dict(deep=dict(
        title="Under the hood",
        intro="The tools, calls and read/write rules below come straight from the open-source version of this assistant.",
        links=[("View the code on GitHub", GH + "crm-mcp-server")],
        blocks=[
            dict(type="table", title="The six MCP tools", cols=("Tool", "What it does", "Access"), rows=[("search_deals", "Find deals by company, stage, owner, value, inactivity or close date", "Read-only", "r"),
               ("get_account", "One company: contacts, decision makers, deals and the 10 latest activities", "Read-only", "r"),
               ("get_pipeline_summary", "Totals by stage, open pipeline, weighted forecast and win rate", "Read-only", "r"),
               ("get_deals_needing_attention", "Open deals that need action, ranked, each with plain-English reasons", "Read-only", "r"),
               ("log_activity", "Record a call, email, meeting or note, and set the next step", "Writes", "w"),
               ("update_deal", "Change a deal's stage, value or close date, with a preview first", "Writes · preview first", "d")],
                 note="Alongside the tools, the server offers the sales playbook as a resource (crm://playbook) and a weekly pipeline review as a prompt."),
            dict(type="calls", title="A real call and response", items=[("1. Which deals need attention?", '{\n  "tool": "get_deals_needing_attention",\n  "arguments": { "limit": 2 }\n}', '{\n  "as_of": "2026-12-12",\n  "flagged_deals": 13,\n  "value_at_risk": 417000,\n  "deals": [\n    {\n      "deal_id": 24,\n      "company": "Meridian Hotels",\n      "value": 72000,\n      "stage": "proposal",\n      "owner": "Sofia Alvarez",\n      "priority": "high",\n      "reasons": [\n        "No activity for 15 days (limit for \'proposal\' is 10)",\n        "Expected close date passed 4 days ago",\n        "No next step scheduled"\n      ]\n    },\n    ...\n  ]\n}'),
               ("2. Move a deal to negotiation", '{\n  "tool": "update_deal",\n  "arguments": { "deal_id": 24, "stage": "negotiation" }\n}', '{\n  "status": "preview",\n  "deal_id": 24,\n  "company": "Meridian Hotels",\n  "changes": {\n    "stage": { "from": "proposal", "to": "negotiation" }\n  },\n  "forecast_impact": 18000,\n  "next": "Show this to the user. If they approve, call\n           update_deal again with confirm=true."\n}')],
                 note="Real responses from the server's built-in sample CRM, shortened. The second call changes nothing: it returns a preview, including the effect on the weighted forecast."),
            dict(type="points", title="How reads and writes are kept apart", items=[("Every tool is labelled", "Each tool carries MCP annotations. Four are marked read-only; the two that change data are marked as writes, and update_deal also as destructive, so Claude can ask the rep before using them."),
                    ("Preview, then confirm", "update_deal is two-step by design. Without confirm=true it only returns a preview of the change; it writes to the CRM only when called again after the rep approves."),
                    ("A server-side read-only switch", "With CRM_READ_ONLY=1, both write tools refuse to run on the server, whatever the client asks. It's how the public version is shared safely."),
                    ("Inputs are checked in code", "Write tools reject past dates, next steps on closed deals, empty or overlong notes, and changes that would reopen a won or lost deal.")])]))
}
for _p in PROJECTS:
    _p.update(STACKS.get(_p["slug"], {}))
    _p.update(DEEP.get(_p["slug"], {}))
    _p.update(ARCH.get(_p["slug"], {}))

from case_content_oss import OSS  # noqa: E402
PROJECTS.extend(OSS)

for _p in PROJECTS:
    if _p.get("slug") == "creative-engine":
        _p["solution"] = (_p["solution"] + " The same pattern works for paid social: the brief can come from last week's "
                          "winning ads, and every asset is checked before anyone sees it.")
        _p["applies"] = [
            ("E-commerce and DTC brands", "Many ad variations from one brief, in the brand's voice and grounded in past winners."),
            ("Performance marketing teams", "Fresh creatives every week without waiting days for a designer, each checked for size and clarity before it ships."),
            ("Agencies", "Each client's brand rules saved once, so every asset follows them."),
        ]

_CA = {
    "slug": "conversational-analytics",
    "card": "Conversational analytics",
    "client": "A business analytics platform",
    "tag": "Conversational analytics · Analytics SaaS",
    "title": "Ask your data a question in plain language, and get an answer you can trust",
    "sub": "The AI assistant inside a business analytics platform. People ask about their data in their own words, follow up in the same conversation, and ask why something changed. Every answer comes from the customer's own data.",
    "problem": [
        "Business users want answers from their data without writing queries or waiting for an analyst.",
        "A language model on its own can pick the wrong measure, lose track of a follow-up, or sound sure about a cause it never checked.",
    ],
    "solution": "One assistant answers every turn of the conversation. It understands the question against the customer's own data model, checks its approach before any query runs, and answers with the figures and a chart. For a \"why\" question it tests the likely causes against the data and reports only the ones that hold up.",
    "stages": [
        ("Question", "In the user's own words and language"),
        ("Understand", "Mapped to the customer's data model", "ai"),
        ("Check", "The approach is checked before anything runs", "human"),
        ("Query", "Runs on the customer's data"),
        ("Answer", "Figures, a chart, and next questions", "ai"),
    ],
    "impact": [
        ("Live", "In use by the platform's customers"),
        ("Follow-ups", "Questions in the user's own words, with follow-ups that keep the context"),
        ("Tested", "\"Why\" questions are tested against the data before a cause is reported"),
        ("Any schema", "Works on each customer's own data model, in many languages"),
    ],
    "safe": [
        ("Answers come from the data", "Every figure in an answer comes from a query on the customer's data, not from the model."),
        ("Checked before it runs", "The approach to each question is checked first. When a question is unclear, the assistant asks instead of guessing."),
        ("Sensitive data handled carefully", "Customer data stays under the platform's controls, with strict rules on what reaches an AI model."),
    ],
    "controls_title": "Quality and reliability",
    "controls": [
        "Evaluation suites run on every change to the assistant",
        "Real conversations reviewed and turned into test cases",
        "Works in many languages, with no language-specific rules",
        "Automated tests across the whole service",
    ],
    "built": "I built the conversational assistant: how it understands and answers each turn, the investigations behind \"why\" questions, the chat on reports and dashboards, and the evaluation suites that score every change.",
    "layers": [
        ("Agent runtime and orchestration", ["Python", "LangGraph", "FastAPI"], "Runs each turn of the conversation"),
        ("AI models", ["OpenAI GPT", "Google Gemini"], "Understand the question and write the answer"),
        ("Quality", ["Evaluation suites", "Automated tests"], "Every change is measured before it ships"),
        ("Deployment", ["Google Cloud"], "Where the service runs"),
    ],
    "fig_note": "Example screens with sample retail data. Click any screen to see it full size.",
    "figures": [
        ("analytics-chat.jpg",
         "A user asks how weekend sales did by region last month. The assistant answers with the total and a bar chart of four regions, then the user asks why East dropped.",
         "Asking in plain language",
         "Follow-up questions keep the context of the conversation."),
        ("analytics-investigation.jpg",
         "An investigation of why weekend sales dropped in East. Two causes held, two were ruled out and one had not enough data.",
         "Investigating a \"why\" question",
         "Each likely cause is tested against the data before it is reported."),
    ],
}
_i = next(i for i, p in enumerate(PROJECTS) if p["slug"] == "mcp-bigquery")
PROJECTS.insert(_i + 1, _CA)

_CA["client"] = "Visight"
_CA["meta"] = ("Role", 'Senior AI Engineer at <a href="https://visight.com" target="_blank" rel="noopener">Visight</a>, a business analytics platform')
_CA["sub"] = ("The AI assistant inside Visight, a business analytics platform, where I work as Senior AI Engineer. People ask about their data in their own words, "
              "follow up in the same conversation, and ask why something changed. Every answer comes from the customer's own data.")
_CA["impact"][0] = ("Live", "In use by Visight's customers")

# Technical rewrite (approved 2026-12-17). Generic techniques and tools only, no Visight-specific design.
_CA["title"] = "A production analytics agent that turns plain-language questions into checked SQL answers"
_CA["sub"] = ("As Senior AI Engineer at Visight, I build the agent behind its conversational analytics: multi-turn, "
              "multilingual, and grounded in each customer's own semantic model.")
_CA["tag"] = "Conversational analytics · AI agent engineering"
_CA["solution"] = ("One agent handles every turn of the conversation. It maps the question onto the customer's semantic model, "
                   "plans the query and validates the plan and the SQL before anything runs, then answers with the figures and a chart. "
                   "For a \"why\" question it tests the likely causes against the data and reports only the ones that hold up. "
                   "Every change to the agent is scored on evaluation suites before it ships.")
_CA.pop("stages", None)
_CA["arch"] = [
    ("Semantic model", "The customer's data model", ["Tables, measures and relationships", "Read from metadata, not hard-coded"]),
    ("Agent orchestration", "LangGraph", ["Multi-turn state with checkpoints", "Tools the agent can call"], "ai"),
    ("Planning and validation", "Before anything runs", ["Plan checked against the question", "SQL parsed and validated", "Asks when the question is unclear"], "human"),
    ("SQL execution", "On the customer's warehouse", ["Every figure from an executed query"]),
    ("Answer and evaluation", "What the user sees", ["Figures, chart and next questions", "Scored by evaluation suites"], "ai"),
]
_CA["arch_band"] = "Python  ·  LangGraph with Postgres checkpoints  ·  FastAPI  ·  Pydantic  ·  sqlglot for SQL validation  ·  OpenAI and Gemini  ·  Cloud Run"
_CA["impact"] = [
    ("29,000+", "Automated tests in the codebase, run on every change"),
    ("21", "Evaluation suites that score the agent before a change ships"),
    ("Any schema", "One agent across every customer's own semantic model"),
    ("Live", "In use by Visight's customers"),
]
_CA["sections"] = [{
    "title": "Engineering challenges",
    "paras": ["The hard part of conversational analytics is not writing SQL. It is getting the right answer reliably, for any customer's data, across a whole conversation."],
    "cards": [
        ("Schema-agnostic", "One agent works on any customer's data model. It reasons over the semantic model's metadata, with no table or column names hard-coded."),
        ("Grounded answers", "Every figure in an answer comes from an executed query, never from the model."),
        ("Validated before execution", "The plan and the SQL are checked before anything runs. When a question is ambiguous, the agent asks a clarifying question instead of guessing."),
        ("Multi-turn context", "Follow-ups such as \"and only for the North region?\" carry over the state of the conversation."),
        ("Multilingual", "Users ask in their own language, with no language-specific rules or keyword lists."),
        ("Cost and latency", "Prompts are structured to reuse the model's prompt cache, and the first reply streams quickly."),
    ],
}]
_CA["safe"] = [
    ("Answers come from the data", "Every figure comes from a query on the customer's data, not from the model."),
    ("Checked before it runs", "The approach to each question is validated first, and unclear questions get a clarifying question."),
    ("Measured before it ships", "Prompt and code changes are scored on evaluation suites against the current version."),
]
_CA["controls"] = [
    "Evaluation suites run on every change to the agent",
    "Real conversations reviewed and turned into test cases",
    "SQL parsed and validated before execution",
    "A 29,000+ test suite across the service",
]
_CA["layers"] = [
    ("Agent runtime and orchestration", ["Python", "LangGraph", "FastAPI", "Pydantic"], "Runs each turn, with conversation state in Postgres checkpoints"),
    ("AI models", ["OpenAI GPT", "Google Gemini"], "Understand the question and write the answer"),
    ("Data and SQL", ["Semantic models", "sqlglot", "Postgres"], "Map questions to the customer's data and validate every query"),
    ("Quality", ["Evaluation suites", "pytest"], "Every change is measured before it ships"),
    ("Deployment", ["Google Cloud Run", "Cloud Logging and Monitoring", "Secret Manager"], "Where the service runs and how it is watched"),
]
_CA["figures"].append(("analytics-evaluation.jpg",
    "An evaluation run comparing three prompt revisions on seven sample questions. Revision B passes all seven and ships; revision A broke one case.",
    "Measuring every change",
    "Each revision is scored on the same cases before it ships."))

# Visight is a client, not an employer (2026-12-18).
_CA["meta"] = ("Client", '<a href="https://visight.com" target="_blank" rel="noopener">Visight</a>, a business analytics platform')
_CA["sub"] = ("For my client Visight, a business analytics platform, I build the agent behind its conversational analytics: multi-turn, "
              "multilingual, and grounded in each customer's own semantic model.")


PROJECTS.append(dict(
    slug="school-analytics-hub", card="School analytics hub",
    tag="Education and social services · Analytics",
    title="A shared analytics hub where each school sees only its own data",
    sub="A data collaboration of flexible-education schools in Australia reports from one shared model. Each school sees only its own de-identified students, while the network sees the full picture.",
    meta=("Engagement", "Ongoing since January 2026, 200+ hours"),
    impact=[("5+", "Schools on one shared model, where before there was little or no shared reporting"),
            ("6", "Report areas behind a single hub home page"),
            ("Per organisation", "Row-level security, so a school only ever sees its own students"),
            ("De-identified", "Only de-identified data reaches the reports")],
    figures=[("power-bi-attendance.jpg", "An attendance report for one school, showing its own students against the network average.",
              "One school's attendance page", "Staff see only their own students, compared with the network average.")],
    fig_note="Example screen with a made-up school and figures. Student data stays confidential.",
    problem=["Schools shared their data in different shapes and with different gaps, so nothing lined up.",
             "Each organisation could only be allowed to see its own students, which ruled out one report per school.",
             "Leaders needed trends across years, campuses and student groups rather than one-off spreadsheets.",
             "Missing fields quietly weakened every report built on them, and nobody could see where."],
    solution="One shared model that every school feeds into, with security applied per organisation so each school sees only its own students and the network sees the whole picture.",
    built="I built the shared model, the cleaning and shaping of each school's data, the measures, the per-organisation security rules and the report hub.",
    stages=[("School data", "SQL sources from each participating school"),
            ("Power Query", "Cleaning and shaping into one model"),
            ("Data model", "DAX measures for enrolment, attendance and more"),
            ("Row-level security", "Each organisation sees only its own data"),
            ("Dashboard hub", "A home page linking six report areas")],
    layers=[("Platform", ["Power BI Service"]),
            ("Modelling", ["Power Query", "DAX"]),
            ("Sources", ["SQL"]),
            ("Access", ["Row-level security per organisation"])],
    controls=["Security applied per organisation, not per report",
              "Only de-identified data reaches the reports",
              "A data quality page shows blank-field rates by table and quarter"],
    controls_title="Access and data quality",
    safe_title="Key design decisions",
    safe=[("One report, many schools", "Row-level security per organisation lets a single model serve every participating school safely, instead of a separate report each."),
          ("Data quality as a page", "A dedicated page shows blank-field rates by table and quarter, so schools can fix the data at the source rather than discovering gaps in a report."),
          ("A hub, not a maze", "A home page links to six topic pages, each with the same year, campus and group filters, so moving between them does not reset what you were looking at."),
          ("De-identified by design", "Only de-identified data reaches the reports, and access is granted per staff member.")],
))
