"""Three-part summary shown near the top of every project page:
what it does, the APIs and systems it connects to, and how it was built and tested."""

SUMMARIES = {
"vendor-negotiations": dict(
 does=["Runs hotel rate negotiations end to end from one chat: finds vendors, drafts and sends requests, reads replies and compares quotes.",
       "Reads PDF quotes automatically and compares 10+ vendors a round, putting unclear quotes on hold until the team confirms.",
       "A person signs off every winning rate before it is confirmed.",
       "Remembers chats, batches and vendor history across sessions."],
 apis=["<b>Microsoft Graph / Outlook:</b> sends from and reads 5 Outlook mailboxes, checking for replies every minute.",
       "<b>Gemini or OpenAI GPT</b> (switchable): understands the request, drafts emails and decides the next step.",
       "<b>n8n:</b> separate send and receive workflows, with OCR for PDF attachments.",
       "<b>The client's PHP and MySQL platform:</b> batches, vendor records and memory."],
 built=["Built the agent, the n8n workflows and the mailbox integration, and took it to production in about 3-4 months.",
        "A trial mode redirects every outgoing email to a safe mailbox, so new versions never reach real vendors.",
        "Every email is checked against those already sent, and every step is logged with a trace ID for 14 days."]),
"sales-assistant": dict(
 does=["Six tools for Claude: search deals, look up an account, summarise the pipeline, flag deals that need attention (with the reason), log a call or email, and update a deal.",
       "Shows any change as a preview first and writes it only after the rep approves. A read-only mode is available for demos.",
       "Applies the sales team's rules in code: when a deal goes stale at each stage, priority, and a forecast weighted by stage.",
       "Ships a written sales playbook and a ready-made weekly pipeline review for Claude, and logs every tool call with its time, size and any error."],
 apis=["<b>HubSpot CRM API (v3):</b> deals, companies, contacts, and calls, emails, meetings and notes on the deal timeline; plus pipelines, properties and owners. Reads run in parallel with caching and rate-limit retries, about 2 seconds per question.",
       "<b>Model Context Protocol:</b> local (stdio) for Claude Desktop and Claude Code, and Streamable HTTP for a hosted endpoint, with optional bearer-token access.",
       "<b>SQLite:</b> a built-in sample CRM, so anyone can try it without a HubSpot account."],
 built=["Wrote the Python server, the HubSpot data layer and the business rules, using Claude Code as my coding agent.",
        "Built a fake HubSpot API so the test suite (29 tests, through a real MCP client) checks both backends answer alike, and ran it on every change.",
        "Tested end to end against a live HubSpot account, then packaged a one-command setup for the Claude desktop app."]),
"mcp-bigquery": dict(
 does=["Lets platform users ask Claude questions about their own company data and get answers in seconds.",
       "Works out the question, plans the query, checks the plan, then writes the SQL.",
       "Each person sees only the data they're allowed to see, and customer figures are masked before any model writes.",
       "Stops any query over the cost limit and suggests cheaper options."],
 apis=["<b>Claude over MCP:</b> a short list of safe actions for Claude Desktop and Claude Code.",
       "<b>Google BigQuery:</b> the data warehouse, with cost limits on every query.",
       "<b>LangGraph on Cloud Run, with FastAPI:</b> the planning engine, using OpenAI GPT and Vertex AI Gemini (a separate route for sensitive answers).",
       "<b>Postgres and Qdrant:</b> platform data and search; <b>LangSmith:</b> tracing of every step."],
 built=["Built the MCP server, the query-planning engine and the per-user access layer.",
        "Three safe trial modes: dry runs with a stand-in model, plan-only runs that check the SQL without running it, and runs where a person approves each query.",
        "Every step is traced, so any answer can be followed back to the query that produced it."]),
"product-discovery": dict(
 does=["An AI advisor that turns a buyer's brief in plain English into a product search across 70,000 products from 200+ suppliers.",
       "Keeps what the buyer wants separate from hard limits (price, quantity, colour, delivery date), so \"make it red\" changes one filter and keeps the rest.",
       "Never invents product details: if something isn't in the product record, it says so.",
       "Updates the product panel instantly, without resubmitting a form."],
 apis=["<b>OpenAI GPT:</b> a small, fast model reads intent and returns the search and filters; a larger model writes the reply.",
       "<b>OpenAI embeddings and Qdrant:</b> semantic search with 7 hard filters always applied.",
       "<b>The client's PHP / Laravel store:</b> product data and the buyer-facing panel."],
 built=["Built directly on the model and vector search APIs, without an orchestration framework, for speed and full control.",
        "Right-sized the models: the fast model for intent, the full model only for the reply.",
        "Every prompt, reply and filter is logged, so any answer can be debugged."]),
"creative-engine": dict(
 does=["Turns one short marketing brief into 10-25 finished, on-brand assets in under an hour: social posts, banners and email headers.",
       "Five agents: one checks the brief, one finds past winners, one writes copy and a visual plan, one designs, one checks quality.",
       "Every asset is checked for image clarity, logo and exact size before delivery; failures are redone."],
 apis=["<b>CrewAI:</b> the five-agent team.",
       "<b>Gemini:</b> text and image generation.",
       "<b>ChromaDB:</b> the client's past best-performing assets.",
       "<b>FastAPI with Pillow and OpenCV:</b> the service the client's PHP app calls, plus sizing and clarity checks."],
 built=["Built the agent team, the brand memory and the quality-check step.",
        "The copy agent writes a precise visual blueprint for the designer agent instead of a vague idea, which keeps output consistent.",
        "Used by the client's team for real campaigns."]),
"front-desk-agents": dict(
 does=["Turns faxed referrals, including handwritten and poor scans, into draft patient records for staff to approve.",
       "Answers routine patient texts about hours, parking and what to bring, only from the clinic's policy documents.",
       "Sends clinical, upset, urgent and billing messages straight to staff.",
       "Every approved action is saved exactly once, with a full audit trail."],
 apis=["<b>OpenCV and RapidOCR:</b> fax clean-up and reading, with field checks for provider ID, diagnosis code, dates and insurer ID.",
       "<b>Claude, OpenAI or AWS Bedrock</b> (pluggable): drafting and replies.",
       "<b>MCP:</b> one shared tool server (stdio and OAuth HTTP) for agents and staff.",
       "<b>FastAPI and SQLite:</b> the staff app, approvals and audit log."],
 built=["Built as a demo with made-up patients: OCR alone read 93% of fields correctly on 60 sample faxes, and every misread field was highlighted.",
        "Hand-checked sample cases run before every release; a failed check blocks it. This caught 2 bad replies from an early version.",
        "Forced restarts and retries were checked to make sure they create no duplicate records, messages or bookings."]),
"voice-receptionist": dict(
 does=["Answers every call to a clinic on the first ring, 24/7.",
       "Runs patient intake, judges urgency and matches the caller to the right doctor.",
       "Checks the live calendar, books the slot and reads the booking back.",
       "Sends emergencies to emergency services straight away, and hands any call it can't resolve to staff with a summary."],
 apis=["<b>Vapi:</b> the phone line, speech to text and voice.",
       "<b>Deepgram:</b> speech recognition.",
       "<b>Claude:</b> intake, triage and doctor matching.",
       "<b>Google Calendar API, via FastAPI booking tools:</b> live availability and bookings; plus a live staff dashboard."],
 built=["Built as a demo product, configurable per clinic: doctors, hours and triage rules.",
        "Every call, transcript and tool call (with inputs and outputs) shows on the live dashboard, so staff can check what it did.",
        "The same pattern works for dental practices, law firms, salons, real estate and auto repair."]),
}

def render(slug):
    s = SUMMARIES[slug]
    def col(title, items):
        lis = "".join(f'<li style="margin:7px 0">{i}</li>' for i in items)
        return (f'<div style="background:#F3F6F4;border-radius:14px;padding:26px 28px">'
                f'<h3 style="margin:0;font-family:\'Space Grotesk\',sans-serif;font-size:19px;letter-spacing:-0.01em">{title}</h3>'
                f'<ul style="margin:12px 0 0;padding-left:20px;color:#3D4146;font-size:15.5px;line-height:1.6">{lis}</ul></div>')
    return ('<section style="max-width:1200px;margin:0 auto;padding:24px 32px 8px">'
            '<h2 style="margin:0;font-family:\'Space Grotesk\',sans-serif;font-weight:700;font-size:clamp(28px,3.4vw,38px);letter-spacing:-0.02em">At a glance</h2>'
            '<div style="margin-top:24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px">'
            + col("What it does", s["does"]) + col("APIs and systems it connects to", s["apis"]) + col("How I built and tested it", s["built"])
            + '</div></section>')
