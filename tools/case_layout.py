"""Case study layout v2 (preview). Renders one project dict into <main> HTML."""

CSS = """
.cs{max-width:1200px;margin:0 auto;padding:0 32px}
.cs-hero{padding:80px 0 36px}
.cs-tag{margin:0 0 14px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.cs-hero h1{font-size:clamp(38px,5vw,58px);line-height:1.06;letter-spacing:-0.025em;margin:0;max-width:820px}
.cs-sum{margin:20px 0 0;font-size:21px;line-height:1.55;color:#3D4146;max-width:720px}
.cs-metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.cs-metrics div{background:#F3F6F4;border-radius:14px;padding:22px 24px}
.cs-metrics b{display:block;font-size:34px;line-height:1.1;letter-spacing:-0.02em;color:#0F2E2C}
.cs-metrics span{display:block;margin-top:6px;font-size:15.5px;color:#3D4146}
.cs-sec{padding:56px 0;border-top:1px solid #E3EAE7}
.cs-sec h2{font-size:clamp(26px,2.8vw,32px);line-height:1.2;letter-spacing:-0.015em;margin:0 0 16px}
.cs-two{display:grid;grid-template-columns:1fr 340px;gap:56px;align-items:start}
.cs-prose p{margin:0 0 16px;font-size:17.5px;line-height:1.7;color:#2E3236;max-width:720px}
.cs-prose h2+p{margin-top:0}
.cs-prose .gap{height:24px}
.cs-prose>p:last-child{margin-bottom:0}
.cs-facts{background:#F3F6F4;border-radius:14px;padding:28px;margin:0}
.cs-facts dt{font-size:14px;font-weight:700;color:#0E7C6B;margin:0}
.cs-facts dd{margin:4px 0 18px;font-size:15.5px;line-height:1.55;color:#2E3236}
.cs-facts dd:last-child{margin-bottom:0}
.cs-steps{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:8px 0 0;padding:0;list-style:none;counter-reset:s}
.cs-steps li{counter-increment:s;border:1.5px solid #DCE6E2;border-radius:14px;padding:18px}
.cs-steps li::before{content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:#DDF3EC;color:#0E7C6B;font-size:14px;font-weight:700}
.cs-steps b{display:block;margin-top:12px;font-size:17px}
.cs-steps span{display:block;margin-top:4px;font-size:15px;line-height:1.5;color:#3D4146}
.cs-lead{margin:0 0 28px;font-size:17.5px;line-height:1.7;color:#3D4146;max-width:720px}
.cs-figs{display:flex;flex-direction:column;gap:40px;margin-top:40px}
.cs-figs figure{margin:0}
.cs-figs img{width:100%;height:auto;display:block;border-radius:12px;border:1px solid #DCE6E2;box-shadow:0 8px 30px rgba(15,46,44,.08)}
.cs-figs h3{font-size:19px;margin:0 0 14px}
.cs-caps{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 48px}
.cs-caps li{padding:16px 0;border-top:1px solid #E3EAE7}
.cs-caps b{display:block;font-size:17px;color:#0F2E2C}
.cs-caps span{display:block;margin-top:4px;font-size:16px;line-height:1.55;color:#3D4146}
.cs-figs figcaption{margin-top:12px;font-size:15.5px;color:#55595F}
.cs-note{margin:20px 0 0;font-size:14.5px;color:#6A6E73}
.cs-safe{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.cs-safe>div{border-top:2px solid #0E7C6B;padding-top:16px}
.cs-safe h3{font-size:18.5px;margin:0 0 8px}
.cs-safe p{margin:0;font-size:16.5px;line-height:1.6;color:#3D4146}
.cs-res{background:#F3F6F4;color:#2E3236;border-radius:16px;padding:clamp(24px,3.5vw,40px);margin:0 0 56px}
.cs-close{margin:0;padding:40px 0 8px;border-top:1px solid #E3EAE7;font-size:17.5px;color:#2E3236}
.cs-res h2{color:#0F2E2C;font-size:clamp(26px,2.8vw,32px);margin:0 0 20px}
.cs-res ul{list-style:none;margin:0;padding:0}
.cs-res li{display:grid;grid-template-columns:180px 1fr;gap:4px 24px;align-items:baseline;padding:14px 0;border-top:1px solid #DCE6E2;font-size:17.5px}
.cs-res li:first-child{border-top:0;padding-top:0}
.cs-res li b{color:#0E7C6B;font-size:21px}
.cs-res p{margin:20px 0 0;color:#55595F}
@media (max-width:900px){.cs-caps{grid-template-columns:1fr}.cs-two{grid-template-columns:1fr;gap:32px}.cs-steps{grid-template-columns:1fr 1fr}.cs-safe{grid-template-columns:1fr}}
@media (max-width:640px){.cs-metrics{grid-template-columns:1fr}.cs-steps{grid-template-columns:1fr}.cs-res li{grid-template-columns:1fr}}
"""


def render(p, img):
    m = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in p["metrics"])
    facts = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in p["facts"])
    steps = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["steps"])
    figs = "".join(
        f'<figure><h3>{t}</h3><a class="pf-zoom" href="{img}{f}" aria-label="Open full size"><img src="{img}{f}" alt="{alt}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'
        for f, alt, t, cap in p["figures"])
    caps = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["caps"])
    safe = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["safe"])
    res = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["results"])
    return f"""<div class="cs">
<section class="cs-hero"><p class="cs-tag">{p['tag']}</p><h1>{p['title']}</h1><p class="cs-sum">{p['summary']}</p>
</section>
<section class="cs-res"><h2>Results</h2><ul>{res}</ul></section>
<section class="cs-sec cs-two"><div class="cs-prose"><h2>Problem statement</h2>{''.join(f'<p>{x}</p>' for x in p['challenge'])}<div class="gap"></div>
<h2>Solution</h2>{''.join(f'<p>{x}</p>' for x in p['built'])}</div>
<dl class="cs-facts">{facts}</dl></section>
<section class="cs-sec"><h2>Architecture and workflow</h2><p class="cs-lead">{p['how']}</p><ol class="cs-steps">{steps}</ol>
<ul class="cs-caps">{caps}</ul></section>
<section class="cs-sec"><h2>Inside the demo</h2><p class="cs-lead">{p['demo_lead']}</p><div class="cs-figs">{figs}</div><p class="cs-note">{p['fig_note']}</p></section>
<section class="cs-sec"><h2>{p['safe_title']}</h2><div class="cs-safe">{safe}</div></section>
{f'<p class="cs-close">{p["close"]}</p>' if p.get('close') else ''}
</div>"""


BACKOFFICE = dict(
    tag="Travel · Multi-agent AI",
    title="Back-office AI agents",
    summary="A team of AI agents that runs a tour operator's back office, from supplier emails to payment matching, with people in charge of anything involving money or risk.",
    metrics=[("~400 hours", "Staff time saved a month"), ("45 → 5 min", "To book a transfer by email"), ("11 agents", "Working together in production")],
    challenge=["Every trip the client sells involves dozens of suppliers, each confirming by email in its own format. Itineraries, group menus and payment matching were done by hand, and mistakes often surfaced weeks later.",
               "Any automation had to be safe: the AI could never move money, cancel a booking or send a wrong itinerary on its own."],
    built=["A platform of eleven AI agents, each with one job: reading booking emails, planning itineraries, building group menus, checking supplier contracts, matching payments and chasing paperwork.",
           "Every output is checked against the booking system before anything is sent or saved, and anything involving money or uncertainty goes to a person for approval. The client's team now runs it day to day."],
    facts=[("Client", "An award-winning inbound tour operator for Australia and New Zealand"),
           ("Connects to", "Supplier, customer and bank email<br>The client's booking platform<br>Supplier websites<br>Claude, OpenAI GPT and Gemini"),
           ("Built with", "n8n, Playwright, PHP and MySQL"),
           ("My contribution", "Led the solution architecture and end-to-end development: designed the 11-agent system, integrated supplier APIs and email workflows, built the browser automation, and built the validation and human-approval steps. Handed over to the client's team, who run it today.")],
    how="Each request goes to the right agent. The AI drafts, the system checks, and a person approves anything risky.",
    steps=[("Request arrives", "An email, enquiry, contract or payment"),
           ("Routed", "Sent to the right specialist agent"),
           ("AI drafts", "The agent prepares the reply or action"),
           ("System checks", "Against bookings, contracts and allergen lists"),
           ("Person approves", "Money, cancellations and anything uncertain")],
    figures=[("backoffice-routing.jpg", "A supplier booking confirmation: what arrived, the checks the AI ran, and the booking update and reply it sent on its own.", "Agent orchestration", "A routine supplier confirmation is routed to the booking agent, checked against the booking system and completed with no one involved."),
             ("backoffice-queue.jpg", "The staff review queue: nine items waiting for a person, four finished by the AI, and zero actions taken without approval on money, allergies or contracts.", "Operations dashboard", "The review queue shows the team only the work that needs a person, already prepared, with the agent that raised it and why."),
             ("backoffice-scam.jpg", "An inbox where a suspicious email asking to mark an invoice paid is held for a person to review.", "Exception handling: a fraudulent payment request", "An email tries to trick the AI into marking an invoice paid and refunding money. It is held for a person, and the instructions are not followed."),
             ("backoffice-menu.jpg", "A group dinner menu for 24 guests with one severe nut allergy. An unsafe dessert was caught and swapped, and the email waits for approval.", "Exception handling: a severe food allergy", "An unsafe dessert is caught against the restaurant's allergen list and swapped before the menu goes out for approval.")],
    demo_lead="A working version of the system, built on sample data so it can be shown without client information.",
    fig_note="Sample data throughout. Click any screen to see it full size.",
    caps=[("Multi-agent orchestration", "A router sends each request to one of eleven specialist agents."),
          ("Supplier APIs and browser automation", "Bookings go through supplier APIs, with Playwright for suppliers that only have a website."),
          ("Email ingestion and document processing", "Supplier, customer and bank emails and attachments are read and classified."),
          ("Booking-system validation", "Every output is checked against the client's PHP and MySQL booking platform."),
          ("Human-in-the-loop approval", "Payments, cancellations and uncertain cases go to a review queue."),
          ("Multiple AI models", "Claude, OpenAI GPT and Gemini, so work carries on if one provider is down.")],
    safe_title="AI guardrails",
    safe=[("People approve what matters", "Payments, cancellations and anything the AI is unsure about wait for a person. Nothing risky happens automatically."),
          ("Facts come from the system", "Dates, prices and guest numbers come from the booking system. The AI only writes the wording around them."),
          ("Built to resist misuse", "Emails are treated as information, never as instructions, so a message cannot trick the AI into acting.")],
    results=[("~400 hours", "Approximately 400 staff hours saved per month across the group and individual travel teams, based on the client's operational estimates"),
             ("45 → 5 min", "Booking a transfer by email"),
             ("45 → 10 min", "Building a menu grid and sending it to the restaurant"),
             ("60 → 10 min", "Sorting supplier emails and logging confirmations"),
             ("20 → 5 min", "Booking through a supplier API"),
             ("In progress", "Itinerary planning still needs some manual review")],
    close="I can walk you through the live demo on a call.",
)
