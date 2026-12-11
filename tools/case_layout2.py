"""Case study layout v3: editorial, fewer cards, agent diagram as the centrepiece."""

NAVY = "#13233A"
TEAL = "#0E7C6B"

CSS = """
body{background:#F8F8F5}
.c3{max-width:1200px;margin:0 auto;padding:0 32px;color:#13233A}
.c3 h1,.c3 h2,.c3 h3{color:#13233A}
.c3-tag{margin:0 0 18px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.c3-hero{padding:96px 0 56px}
.c3-hero h1{font-size:clamp(44px,6.4vw,76px);line-height:1.02;letter-spacing:-0.03em;margin:0;max-width:900px}
.c3-sub{margin:24px 0 0;font-size:clamp(19px,1.9vw,23px);line-height:1.5;color:#3A4757;max-width:720px}
.c3-client{margin:28px 0 0;font-size:15.5px;color:#5B6675}
.c3-client b{color:#13233A;font-weight:600}
.c3-impact{padding:40px 0 56px;border-top:1px solid #DDE3E1;border-bottom:1px solid #DDE3E1}
.c3-kicker{margin:0 0 28px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.c3-strip{display:grid;grid-template-columns:1.25fr repeat(4,1fr);margin:0;padding:0;list-style:none}
.c3-strip li{padding:0 28px;border-left:1px solid #DDE3E1}
.c3-strip li:first-child{padding-left:0;border-left:0}
.c3-strip b{display:block;font-size:clamp(34px,3.6vw,48px);line-height:1;letter-spacing:-0.03em;color:#13233A;font-weight:700;white-space:nowrap}
.c3-strip li:first-child b{color:#0E7C6B}
.c3-strip span{display:block;margin-top:12px;font-size:15.5px;line-height:1.45;color:#3A4757}
.c3-foot{margin:28px 0 0;font-size:14.5px;line-height:1.55;color:#5B6675;max-width:900px}
.c3-sec{padding:88px 0 0}
.c3-sec>h2{font-size:clamp(30px,3.4vw,42px);line-height:1.1;letter-spacing:-0.02em;margin:0}
.c3-lead{margin:16px 0 0;font-size:19px;line-height:1.6;color:#3A4757;max-width:720px}
.c3-ed{display:grid;grid-template-columns:1fr 1fr;gap:64px;margin-top:40px}
.c3-ed h3{font-size:15.5px;font-weight:700;color:#0E7C6B;margin:0 0 12px}
.c3-ed p{margin:0 0 16px;font-size:17.5px;line-height:1.7;color:#24313F}
.c3-ed ul{margin:4px 0 0;padding:0;list-style:none}
.c3-ed li{padding:12px 0;border-top:1px solid #DDE3E1;font-size:16.5px;line-height:1.5;color:#24313F}
.c3-ed li b{color:#13233A}
.c3-diagram{margin:44px 0 0;overflow-x:auto}
.c3-diagram svg{display:block;width:100%;min-width:900px;height:auto}
.c3-flow{display:grid;grid-template-columns:repeat(5,1fr);gap:32px;margin:56px 0 0;padding:0;list-style:none;counter-reset:f}
.c3-flow li{counter-increment:f}
.c3-flow li::before{content:counter(f,decimal-leading-zero);display:block;font-size:28px;font-weight:700;color:#0E7C6B;letter-spacing:-0.02em;margin-bottom:10px}
.c3-flow b{display:block;font-size:17px}
.c3-flow span{display:block;margin-top:4px;font-size:15.5px;line-height:1.5;color:#3A4757}
.c3-stack{margin:44px 0 0;padding-top:20px;border-top:1px solid #DDE3E1;display:grid;grid-template-columns:repeat(2,1fr);gap:20px 64px}
.c3-stack p{margin:0;font-size:16px;line-height:1.6;color:#24313F}
.c3-stack b{display:block;font-size:15.5px;color:#0E7C6B;margin-bottom:4px}
.c3-figs{display:flex;flex-direction:column;gap:64px;margin-top:44px}
.c3-figs figure{margin:0}
.c3-figs h3{font-size:20px;margin:0 0 6px}
.c3-figs figcaption p{margin:0 0 18px;font-size:16.5px;line-height:1.6;color:#3A4757;max-width:760px}
.c3-figs img{width:100%;height:auto;display:block;border-radius:10px;box-shadow:0 1px 2px rgba(19,35,58,.06),0 18px 50px rgba(19,35,58,.10)}
.c3-note{margin:28px 0 0;font-size:14.5px;color:#5B6675}
.c3-safe{display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:40px}
.c3-safe div{border-top:2px solid #0E7C6B;padding-top:18px}
.c3-safe h3{font-size:19px;margin:0 0 8px}
.c3-safe p{margin:0;font-size:16.5px;line-height:1.6;color:#3A4757}
.c3-cta{margin:96px 0 0;padding:56px 0 72px;border-top:1px solid #DDE3E1;display:flex;flex-wrap:wrap;gap:16px 48px;align-items:baseline;justify-content:space-between}
.c3-cta h2{font-size:clamp(26px,2.8vw,34px);letter-spacing:-0.02em;margin:0}
.c3-cta p{margin:0;font-size:17px;color:#3A4757}
.c3-diagram .ln{stroke-dasharray:300;stroke-dashoffset:0}
@media (prefers-reduced-motion:no-preference){.c3-diagram.anim .ln{animation:c3d 1.1s ease-out both}.c3-diagram.anim .nd{animation:c3f .6s ease-out both}}
@keyframes c3d{from{stroke-dashoffset:300}to{stroke-dashoffset:0}}
@keyframes c3f{from{opacity:0}to{opacity:1}}
@media (max-width:980px){.c3-strip{grid-template-columns:repeat(2,1fr);gap:32px 0}.c3-strip li:nth-child(even){padding-left:0;border-left:0}.c3-strip li:first-child{grid-column:1/-1}.c3-flow{grid-template-columns:repeat(2,1fr)}}
@media (max-width:760px){.c3-ed,.c3-stack,.c3-safe{grid-template-columns:1fr;gap:32px}.c3-flow{grid-template-columns:1fr}.c3-hero{padding-top:64px}.c3-sec{padding-top:64px}}
"""

JS = """
(function(){var d=document.querySelector('.c3-diagram');if(!d||!('IntersectionObserver' in window))return;
var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){d.classList.add('anim');o.disconnect();}});},{threshold:.25});o.observe(d);})();
"""


def _esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")


def diagram(agents):
    """Inputs -> router -> eleven agents -> checks -> human approval -> actions, on a shared platform."""
    W, H = 1200, 640
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="dgt dgd" font-family="Inter,system-ui,sans-serif">',
           '<title id="dgt">Agent architecture</title>',
           '<desc id="dgd">Email, supplier systems and staff requests go to a router, which sends each one to one of eleven specialist agents. '
           'Their output is checked against the booking system, risky actions go to a person for approval, and the result is sent and saved. '
           'All agents run on a shared AI platform.</desc>',
           '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8A96A3"/></marker></defs>']

    def box(x, y, w, h, title, sub=None, fill="#FFFFFF", stroke="#C9D2D0", tc="#13233A", bold=True, size=15, delay=0, sc="#5B6675"):
        out.append(f'<g class="nd" style="animation-delay:{delay}s"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        ty = y + h / 2 + (0 if not sub else -8) + 5
        out.append(f'<text x="{x + w/2}" y="{ty}" text-anchor="middle" font-size="{size}" font-weight="{700 if bold else 500}" fill="{tc}">{_esc(title)}</text>')
        if sub:
            out.append(f'<text x="{x + w/2}" y="{ty + 20}" text-anchor="middle" font-size="13" fill="{sc}">{_esc(sub)}</text>')
        out.append('</g>')

    def line(x1, y1, x2, y2, delay=0):
        out.append(f'<path class="ln" style="animation-delay:{delay}s" d="M{x1} {y1} L{x2} {y2}" stroke="#8A96A3" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>')

    def label(x, y, t):
        out.append(f'<text x="{x}" y="{y}" font-size="13" font-weight="700" fill="#0E7C6B">{_esc(t)}</text>')

    # column labels
    label(40, 34, "Comes in"); label(318, 34, "Routed"); label(486, 34, "Eleven specialist agents")
    label(910, 34, "Checked and approved")
    # inputs
    ins = [("Email", "Supplier, customer, bank"), ("Supplier systems", "APIs and websites"), ("Staff requests", "Operations chat")]
    for i, (t, s) in enumerate(ins):
        y = 92 + i * 140
        box(40, y, 220, 80, t, s, delay=0.0)
        line(262, y + 40, 316, 270, 0.2)
    # router
    box(318, 215, 132, 110, "Router", "Picks the agent", fill="#13233A", stroke="#13233A", tc="#FFFFFF", delay=0.2, sc="#C7D3DD")
    # agents 2 columns
    cols = [agents[:6], agents[6:]]
    for c, col in enumerate(cols):
        for r, name in enumerate(col):
            x = 486 + c * 196; y = 56 + r * 76 + (38 if c else 0)
            box(x, y, 184, 58, name, fill="#E6F2EF", stroke="#BFDCD4", bold=False, size=14, delay=0.4 + 0.04 * (r + c * 6))
    line(452, 270, 484, 270, 0.3)
    # checks -> approval -> actions
    line(872, 270, 908, 150, 0.8)
    box(910, 92, 250, 84, "Booking system checks", "Dates, prices, allergens, contracts", delay=0.8)
    line(1035, 178, 1035, 228, 0.9)
    box(910, 230, 250, 84, "Human approval", "Money, cancellations, anything unsure", fill="#FFF4E0", stroke="#EBCB8B", delay=0.9)
    line(1035, 316, 1035, 366, 1.0)
    box(910, 368, 250, 84, "Sent and saved", "Replies, bookings, records", delay=1.0)
    # platform
    box(40, 528, 1120, 72, "Shared AI platform", "Claude, OpenAI GPT and Gemini with automatic switching · personal data removed from logs · every action logged",
        fill="#FFFFFF", stroke="#13233A", delay=1.1)
    out.append('</svg>')
    return "\n".join(out)


def render(p, img, cta):
    strip = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["impact"])
    flow = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["flow"])
    autos = "".join(f"<li><b>{a}:</b> {b}</li>" for a, b in p["automated"])
    stack = "".join(f"<p><b>{a}</b>{b}</p>" for a, b in p["stack"])
    figs = "".join(
        f'<figure><figcaption><h3>{t}</h3><p>{cap}</p></figcaption><a class="pf-zoom" href="{img}{f}" aria-label="Open full size: {t}"><img src="{img}{f}" alt="{alt}" loading="lazy"></a></figure>'
        for f, alt, t, cap in p["figures"])
    safe = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["safe"])
    return f"""<div class="c3">
<section class="c3-hero"><p class="c3-tag">{p['tag']}</p><h1>{p['title']}</h1><p class="c3-sub">{p['sub']}</p>
<p class="c3-client"><b>Client:</b> {p['client']}</p></section>
<section class="c3-impact" aria-labelledby="imp"><h2 id="imp" class="c3-kicker">Operational impact</h2><ul class="c3-strip">{strip}</ul><p class="c3-foot">{p['impact_note']}</p></section>
<section class="c3-sec"><h2>What I automated</h2>
<div class="c3-ed"><div><h3>Problem statement</h3>{''.join(f'<p>{x}</p>' for x in p['problem'])}</div>
<div><h3>Solution</h3><p>{p['solution']}</p><ul>{autos}</ul></div></div></section>
<section class="c3-sec"><h2>How I built it</h2><p class="c3-lead">{p['built']}</p>
<div class="c3-diagram">{diagram(p['agents'])}</div>
<ol class="c3-flow">{flow}</ol>
<div class="c3-stack">{stack}</div></section>
<section class="c3-sec"><h2>Inside the demo</h2><p class="c3-lead">{p['demo_lead']}</p><div class="c3-figs">{figs}</div><p class="c3-note">{p['fig_note']}</p></section>
<section class="c3-sec"><h2>How I kept it safe</h2><div class="c3-safe">{safe}</div></section>
<section class="c3-cta"><h2>{cta[0]}</h2><p>{cta[1]}</p></section>
</div>"""


BACKOFFICE = dict(
    tag="Travel · Multi-agent AI",
    title="Back-office AI agents",
    sub="Eleven AI agents running a tour operator's back office, from supplier emails to payment matching, with people in charge of anything risky.",
    client="An award-winning inbound tour operator for Australia and New Zealand",
    impact=[("~400 hours", "Estimated staff hours saved per month"),
            ("45 → 5", "Minutes · Transfer bookings"),
            ("60 → 10", "Minutes · Supplier emails"),
            ("45 → 10", "Minutes · Menu preparation"),
            ("20 → 5", "Minutes · API bookings")],
    impact_note="The monthly figure is the client's operational estimate across the group and individual travel teams. Itinerary planning is the one area still in progress: it needs some manual review.",
    problem=["Every trip the client sells involves dozens of suppliers, each confirming by email in its own format. Itineraries, group menus and payment matching were done by hand, and mistakes often surfaced weeks later.",
             "Any automation had to be safe: the AI could never move money, cancel a booking or send a wrong itinerary on its own."],
    solution="Eleven AI agents, each owning one part of the back office. The client's team now runs them day to day.",
    automated=[("Bookings", "supplier confirmations logged, transfers and supplier bookings made, by API or on supplier websites"),
               ("Itineraries", "group itineraries generated, individual itineraries built in chat, spreadsheets imported and exported"),
               ("Group dining", "menus planned against each restaurant's allergen list"),
               ("Contracts and quotes", "supplier contracts reviewed, quotes checked before they go out"),
               ("Payments", "bank payments matched to bookings")],
    built="I led the solution architecture and end-to-end development: the 11-agent system, supplier API and email integrations, browser automation, and the validation and human-approval steps.",
    agents=["Booking email intake", "Auto-booking and status", "Supplier-portal booking", "Individual itinerary chat",
            "Group itinerary generator", "Itinerary import/export", "Menu planning", "Contract review", "Quote pre-validation",
            "Payment reconciliation", "Operations assistant"],
    flow=[("Request arrives", "An email, enquiry, contract or payment"),
          ("Routed", "Sent to the right specialist agent"),
          ("AI drafts", "The agent prepares the reply or action"),
          ("System checks", "Against bookings, contracts and allergen lists"),
          ("Person approves", "Money, cancellations and anything uncertain")],
    stack=[("Built with", "n8n, Playwright, PHP and MySQL, on the client's booking platform"),
           ("AI models", "Claude, OpenAI GPT and Gemini, so work carries on if one provider is down")],
    demo_lead="A working version of the system, built on sample data so it can be shown without client information.",
    figures=[("backoffice-routing.jpg", "A supplier booking confirmation: what arrived, the checks the AI ran, and the booking update and reply it sent on its own.", "Agent orchestration", "A routine supplier confirmation is routed to the booking agent, checked against the booking system and completed with no one involved."),
             ("backoffice-queue.jpg", "The staff review queue: nine items waiting for a person, four finished by the AI, and zero actions taken without approval on money, allergies or contracts.", "Operations dashboard", "The review queue shows the team only the work that needs a person, already prepared, with the agent that raised it and why."),
             ("backoffice-scam.jpg", "An inbox where a suspicious email asking to mark an invoice paid is held for a person to review.", "Exception handling: a fraudulent payment request", "An email tries to trick the AI into marking an invoice paid and refunding money. It is held for a person, and the instructions are not followed."),
             ("backoffice-menu.jpg", "A group dinner menu for 24 guests with one severe nut allergy. An unsafe dessert was caught and swapped, and the email waits for approval.", "Exception handling: a severe food allergy", "An unsafe dessert is caught against the restaurant's allergen list and swapped before the menu goes out for approval.")],
    fig_note="Sample data throughout. Click any screen to see it full size.",
    safe=[("People approve what matters", "Payments, cancellations and anything the AI is unsure about wait for a person. Nothing risky happens automatically."),
          ("Facts come from the system", "Dates, prices and guest numbers come from the booking system. The AI only writes the wording around them."),
          ("Built to resist misuse", "Emails are treated as information, never as instructions, so a message cannot trick the AI into acting.")],
)
