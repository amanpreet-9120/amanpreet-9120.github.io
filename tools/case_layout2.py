import html
"""Case study layout v3: editorial, fewer cards, agent diagram as the centrepiece."""

NAVY = "#13233A"
TEAL = "#0E7C6B"

CSS = """
body{background:#F8F8F5}
.c3{max-width:1200px;margin:0 auto;padding:0 32px;color:#13233A}
.c3 h1,.c3 h2,.c3 h3{color:#13233A}
.c3-tag{margin:0 0 18px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.c3-hero{padding:96px 0 56px}
.c3-hero h1{font-size:clamp(42px,6vw,72px);line-height:1.04;letter-spacing:-0.03em;margin:0;max-width:980px}
.c3-hero.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:56px;align-items:center}
.c3-hero.split h1{font-size:clamp(36px,3.9vw,54px);line-height:1.06}
.c3-shot{margin:0}
.c3-shot img{display:block;width:100%;height:auto;border-radius:10px;box-shadow:0 18px 44px rgba(15,46,44,.18)}
.c3-shot figcaption{margin-top:12px;font-size:14px;line-height:1.5;color:#55595F}
.c3-shot figcaption b{color:#0F2E2C;font-weight:600}
@media (max-width:1000px){.c3-hero.split{grid-template-columns:1fr;gap:36px}}
.c3-sub{margin:24px 0 0;font-size:clamp(19px,1.9vw,23px);line-height:1.5;color:#3A4757;max-width:720px}
.c3-client{margin:28px 0 0;font-size:15.5px;color:#5B6675}
.c3-client b{color:#13233A;font-weight:600}
.c3-impact{padding:40px 0 56px;border-top:1px solid #DDE3E1;border-bottom:1px solid #DDE3E1}
.c3-kicker{margin:0 0 28px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.c3-imp{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:64px;align-items:center}
.c3-big b{display:block;font-size:clamp(64px,7.6vw,104px);line-height:.95;letter-spacing:-0.04em;color:#0E7C6B;font-weight:700;white-space:nowrap}
.c3-big b small{font-size:.34em;letter-spacing:-0.01em}
.c3-big span{display:block;margin-top:14px;font-size:18px;line-height:1.45;color:#24313F;max-width:340px}
.c3-four{display:grid;grid-template-columns:1fr 1fr;margin:0;padding:0;list-style:none}
.c3-four li{padding:22px 28px;border-left:1px solid #DDE3E1}
.c3-four li:nth-child(n+3){border-top:1px solid #DDE3E1}
.c3-four b{display:block;font-size:clamp(32px,3.4vw,44px);line-height:1;letter-spacing:-0.03em;color:#13233A;font-weight:700;white-space:nowrap}
.c3-four span{display:block;margin-top:10px;font-size:15.5px;color:#3A4757}
.c3-sec>p.c3-k{margin:0 0 10px;font-size:15.5px;font-weight:700;color:#0E7C6B}
.c3-agents{display:grid;grid-template-columns:repeat(3,1fr);gap:0 40px;margin:36px 0 0;padding:0;list-style:none}
.c3-agents li{padding:14px 0;border-top:1px solid #DDE3E1;font-size:16.5px;color:#24313F}
.c3-agents b{color:#0E7C6B;margin-right:10px;font-variant-numeric:tabular-nums}
.c3-figs figure{display:grid;grid-template-columns:minmax(0,8fr) minmax(0,4fr);gap:48px;align-items:center}
.c3-figs figure:nth-child(even){grid-template-columns:minmax(0,4fr) minmax(0,8fr)}
.c3-figs figure:nth-child(even) a{order:2}
.c3-figs figcaption h3{font-size:22px;margin:0 0 10px}
.c3-figs figcaption p{margin:0;font-size:17px;line-height:1.65}
.c3-cta a{display:inline-block;margin-top:20px;padding:14px 22px;border-radius:999px;background:#0E7C6B;color:#fff;font-weight:600;text-decoration:none}
.c3-cta a:hover{background:#0B6457}
.c3-bars ul{list-style:none;margin:0;padding:0}
.c3-bh{display:flex;justify-content:space-between;gap:16px;margin:0 0 6px;font-size:14px;color:#5B6675}
.c3-bh .lg i{display:inline-block;width:12px;height:12px;border-radius:3px;margin:0 6px -1px 14px}
.c3-bars i.b{background:#DDE3E1}.c3-bars i.a{background:#0E7C6B}
.c3-bars li{display:grid;grid-template-columns:150px 1fr 112px 96px;gap:16px;align-items:center;padding:14px 0;border-top:1px solid #E6EAE8}
.c3-bars li:first-child{border-top:0}
.c3-bars .t{font-size:16px;font-weight:600;color:#13233A}
.c3-bars .tr{position:relative;height:14px}
.c3-bars .tr i{position:absolute;left:0;top:0;height:100%;border-radius:4px}
.c3-bars .n{font-size:15.5px;color:#3A4757;white-space:nowrap}.c3-bars .n b{font-size:19px;color:#13233A}
.c3-bars .pc{font-size:15px;font-weight:700;color:#0E7C6B;text-align:right;white-space:nowrap}
.c3-more{margin:40px 0 0;border-top:1px solid #DDE3E1;border-bottom:1px solid #DDE3E1}
.c3-more summary{cursor:pointer;list-style:none;padding:20px 0;font-size:18px;font-weight:700;color:#13233A;display:flex;justify-content:space-between;align-items:center}
.c3-more summary::-webkit-details-marker{display:none}
.c3-more summary::after{content:"+";font-size:26px;font-weight:400;color:#0E7C6B;line-height:1}
.c3-more[open] summary::after{content:"−"}
.c3-more summary:focus-visible{outline:2px solid #0E7C6B;outline-offset:4px}
.c3-alist{list-style:none;margin:0;padding:0 0 24px;display:grid;grid-template-columns:1fr 1fr;gap:0 56px}
.c3-alist li{padding:14px 0;border-top:1px solid #E6EAE8}
.c3-alist b{display:block;font-size:16.5px;color:#13233A}
.c3-alist span{display:block;margin-top:3px;font-size:15.5px;line-height:1.55;color:#3A4757}
.c3-tech{margin:48px 0 0}
.c3-tech h3{font-size:18px;margin:0 0 18px}
.c3-tech p{margin:0;font-size:15.5px;line-height:1.6;color:#24313F}
.c3-tech b{display:block;font-size:15.5px;color:#0E7C6B;margin-bottom:6px}
.c3-arch{display:grid;grid-template-columns:1fr 260px;gap:12px}
.c3-layers{display:flex;flex-direction:column;gap:12px}
.c3-layers .ly{display:grid;grid-template-columns:230px 1fr;align-items:center;gap:20px;background:#FFFFFF;border:1px solid #DDE3E1;border-radius:12px;padding:18px 22px}
.c3-layers .ly.hl{background:#E6F2EF;border-color:#BFDCD4}
.c3-arch .ln2{margin:0;font-size:15.5px;font-weight:700;color:#13233A}
.c3-arch .lyd{display:block;margin-top:4px;font-size:13.5px;font-weight:400;line-height:1.45;color:#5B6675}
.c3-arch ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.c3-arch li{font-size:14.5px;padding:6px 12px;border-radius:999px;background:#F3F6F4;color:#24313F;border:1px solid #E1E7E5}
.c3-layers .ly.hl li{background:#FFFFFF}
.c3-ctrl{background:#FFF8EC;border:1px solid #EBCB8B;border-radius:12px;padding:22px}
.c3-ctrl .ln2{color:#13233A;margin-bottom:14px}
.c3-ctrl ul{flex-direction:column;gap:10px}
.c3-ctrl li{background:transparent;border:0;border-left:2px solid #D9A441;border-radius:0;padding:2px 0 2px 12px;color:#24313F;font-size:14.5px;line-height:1.45}
.c3-stats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr)}
.c3-stats li{padding:8px 28px;border-left:1px solid #DDE3E1}
.c3-stats b{display:block;font-size:clamp(26px,2.6vw,34px);line-height:1.1;letter-spacing:-0.02em;color:#13233A}
.c3-stats span{display:block;margin-top:10px;font-size:15.5px;line-height:1.45;color:#3A4757}
.c3-links{margin:24px 0 0;display:flex;flex-wrap:wrap;gap:12px}
.c3-link{display:inline-block;padding:10px 18px;border-radius:999px;border:1.5px solid #0E7C6B;color:#0E7C6B;font-weight:600;text-decoration:none;font-size:15.5px}
.c3-link:hover{background:#E6F2EF}
.c3-deep h3{font-size:19px;margin:40px 0 14px}
.c3-deep .tbl{overflow-x:auto;border:1px solid #DDE3E1;border-radius:12px;background:#fff}
.c3-deep table{width:100%;border-collapse:collapse;font-size:15px}
.c3-deep th{text-align:left;font-size:13.5px;color:#5B6675;font-weight:600;padding:12px 16px;border-bottom:1px solid #DDE3E1;background:#F7F9F8}
.c3-deep td{padding:12px 16px;border-top:1px solid #EDF1EF;vertical-align:top;color:#24313F;line-height:1.5}
.c3-deep tr:first-child td{border-top:0}
.c3-deep code{font:600 14px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#13233A;white-space:nowrap}
.c3-deep .acc{display:inline-block;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;white-space:nowrap}
.c3-deep .acc.r{background:#E6F2EF;color:#0E7C6B}.c3-deep .acc.w{background:#FFF4E0;color:#8A5A00}.c3-deep .acc.d{background:#FDE8E4;color:#A23B26}
.c3-deep table.cmp td:first-child{width:22%;color:#13233A}
.c3-deep table.cmp td{width:39%}
.c3-deep td.num{font-size:20px;font-weight:800;letter-spacing:-0.01em;white-space:nowrap;text-align:right}
.c3-deep td.num.r{color:#0E7C6B}.c3-deep td.num.w{color:#8A5A00}
.c3-deep .calls{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.c3-deep .calls.code{grid-template-columns:1fr}
.c3-deep .calls.code .call{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:4px 28px;align-items:start}
.c3-deep .calls.code h4,.c3-deep .calls.code .lbl{grid-column:1/-1}
.c3-deep .calls.code .cap{margin:0}
.c3-deep .calls.one{grid-template-columns:1fr;max-width:760px}
.c3-deep .call{background:#fff;border:1px solid #DDE3E1;border-radius:12px;padding:18px 20px;min-width:0}
.c3-deep .call h4{margin:0 0 10px;font-size:16.5px}
.c3-deep .call .cap{margin:12px 0 0;font-size:14.5px;line-height:1.55;color:#3A4757}
.c3-deep .lbl{margin:12px 0 6px;font-size:12.5px;font-weight:700;color:#0E7C6B}
.c3-deep pre{margin:0;background:#F3F6F4;border-radius:8px;padding:12px 14px;font:13px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#13233A;overflow-x:auto;white-space:pre}
.c3-deep .steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:12px;counter-reset:st}
.c3-deep .steps.five{grid-template-columns:repeat(5,1fr)}
.c3-deep .steps li{counter-increment:st;background:#fff;border:1px solid #DDE3E1;border-radius:12px;padding:16px 18px}
.c3-deep .steps li::before{content:counter(st,decimal-leading-zero);display:block;font-size:13px;font-weight:700;color:#0E7C6B;margin-bottom:6px}
.c3-deep .steps li.ai{background:#13233A;border-color:#13233A}.c3-deep .steps li.ai b{color:#fff}.c3-deep .steps li.ai span{color:#C7D3DD}.c3-deep .steps li.ai::before{color:#7FD1BF}
.c3-deep .steps li.chk{background:#FFF4E0;border-color:#EBCB8B}
.c3-deep .steps b{display:block;font-size:16px;color:#13233A}.c3-deep .steps span{display:block;margin-top:4px;font-size:14.5px;line-height:1.5;color:#3A4757}
.c3-deep .sep{display:grid;grid-template-columns:repeat(2,1fr);gap:20px 40px}
.c3-deep .sep div{border-top:2px solid #0E7C6B;padding-top:14px}
.c3-deep .sep h4{margin:0 0 6px;font-size:17px}.c3-deep .sep p{margin:0;font-size:16px;line-height:1.6;color:#3A4757}
.c3-strip{display:grid;grid-template-columns:1.25fr repeat(4,1fr);margin:0;padding:0;list-style:none}
.c3-strip li{padding:0 28px;border-left:1px solid #DDE3E1}
.c3-strip li:first-child{padding-left:0;border-left:0}
.c3-strip b{display:block;font-size:clamp(34px,3.6vw,48px);line-height:1;letter-spacing:-0.03em;color:#13233A;font-weight:700;white-space:nowrap}
.c3-strip li:first-child b{color:#0E7C6B}
.c3-strip span{display:block;margin-top:12px;font-size:15.5px;line-height:1.45;color:#3A4757}
.c3-foot{margin:28px 0 0;font-size:14.5px;line-height:1.55;color:#5B6675;max-width:900px}
.c3-sec{padding:88px 0 0}
.c3-ps{display:grid;grid-template-columns:1fr 1fr;gap:64px}
.c3-ps h2{font-size:clamp(30px,3.4vw,42px);line-height:1.1;letter-spacing:-0.02em;margin:0}
.c3-ps .c3-lead{font-size:18px}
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
.c3-figs figcaption p{color:#3A4757}
.c3-figs img{width:100%;height:auto;display:block;border-radius:10px;box-shadow:0 1px 2px rgba(19,35,58,.06),0 18px 50px rgba(19,35,58,.10)}
.c3-note{margin:28px 0 0;font-size:14.5px;color:#5B6675}
.c3-safe{display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:40px}
.c3-safe div{border-top:2px solid #0E7C6B;padding-top:18px}
.c3-safe h3{font-size:19px;margin:0 0 8px}
.c3-safe p{margin:0;font-size:16.5px;line-height:1.6;color:#3A4757}
.c3-safe.c3-two{grid-template-columns:repeat(2,1fr)}
@media (max-width:760px){.c3-safe.c3-two{grid-template-columns:1fr}}
.c3-cta{margin:104px 0 0;padding:64px 0 80px;border-top:1px solid #DDE3E1}
.c3-cta h2{font-size:clamp(26px,2.8vw,34px);letter-spacing:-0.02em;margin:0}
.c3-cta p{margin:12px 0 0;font-size:18px;line-height:1.6;color:#3A4757;max-width:640px}
.c3-diagram .ln{stroke-dasharray:300;stroke-dashoffset:0}
@media (prefers-reduced-motion:no-preference){.c3-diagram.anim .ln{animation:c3d 1.1s ease-out both}.c3-diagram.anim .nd{animation:c3f .6s ease-out both}}
@keyframes c3d{from{stroke-dashoffset:300}to{stroke-dashoffset:0}}
@keyframes c3f{from{opacity:0}to{opacity:1}}
@media (max-width:980px){.c3-arch{grid-template-columns:1fr}.c3-strip{grid-template-columns:repeat(2,1fr);gap:32px 0}.c3-strip li:nth-child(even){padding-left:0;border-left:0}.c3-strip li:first-child{grid-column:1/-1}.c3-flow{grid-template-columns:repeat(2,1fr)}}
@media (max-width:860px){.c3-deep .calls.code .call{grid-template-columns:1fr}.c3-deep .calls,.c3-deep .sep{grid-template-columns:1fr}.c3-deep .steps,.c3-deep .steps.five{grid-template-columns:1fr 1fr}.c3-stats{grid-template-columns:1fr;gap:20px}.c3-stats li{border-left:0;padding:0}.c3-imp{grid-template-columns:1fr;gap:28px}.c3-four li:nth-child(odd){border-left:0;padding-left:0}.c3-figs figure,.c3-figs figure:nth-child(even){grid-template-columns:1fr;gap:20px}.c3-figs figure:nth-child(even) a{order:0}.c3-figs figure a{order:2}.c3-agents{grid-template-columns:1fr 1fr}}
@media (max-width:760px){.c3-big b{white-space:normal;font-size:clamp(52px,15vw,72px)}.c3-alist{grid-template-columns:1fr}.c3-layers .ly{grid-template-columns:1fr;gap:10px}.c3-bars li{grid-template-columns:1fr auto;gap:8px 12px}.c3-bars .tr{grid-column:1/-1;order:3}.c3-bars .pc{text-align:left}.c3-bh .lg i:first-child{margin-left:0}.c3-ps{grid-template-columns:1fr;gap:48px}.c3-agents{grid-template-columns:1fr}.c3-ed,.c3-stack,.c3-safe{grid-template-columns:1fr;gap:32px}.c3-flow{grid-template-columns:1fr}.c3-hero{padding-top:64px}.c3-sec{padding-top:64px}}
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
           '<desc id="dgd">Email, supplier systems and staff requests go to Oskar, the orchestrator agent, which sends each one to one of thirteen specialist agents. '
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
    label(40, 34, "Comes in"); label(318, 34, "Orchestrator"); label(486, 34, "Thirteen specialist agents")
    label(910, 34, "Checked and approved")
    # inputs
    ins = [("Outlook email", "Supplier, customer, bank"), ("Supplier systems", "APIs and websites"), ("Staff requests", "Operations chat")]
    for i, (t, s) in enumerate(ins):
        y = 92 + i * 140
        box(40, y, 220, 80, t, s, delay=0.0)
        line(262, y + 40, 316, 270, 0.2)
    # router
    box(318, 215, 132, 110, "Oskar", "Routes each request", fill="#13233A", stroke="#13233A", tc="#FFFFFF", delay=0.2, sc="#C7D3DD")
    # agents 2 columns
    cols = [agents[:7], agents[7:]]
    for c, col in enumerate(cols):
        for r, (name, job) in enumerate(col):
            x = 486 + c * 196; y = 50 + r * 66 + (33 if c else 0)
            d = 0.4 + 0.035 * (r + c * 7)
            out.append(f'<g class="nd" style="animation-delay:{d}s"><rect x="{x}" y="{y}" width="184" height="54" rx="10" fill="#E6F2EF" stroke="#BFDCD4" stroke-width="1.5"/>'
                       f'<text x="{x+14}" y="{y+23}" font-size="14.5" font-weight="700" fill="#13233A">{_esc(name)}</text>'
                       f'<text x="{x+14}" y="{y+41}" font-size="12.5" fill="#3A4757">{_esc(job)}</text></g>')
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


def hub_diagram(groups):
    """Central orchestrator with specialist agents grouped around it."""
    W, H = 1200, 760
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="hgt hgd" font-family="Inter,system-ui,sans-serif">',
         '<title id="hgt">Multi-agent architecture with one central orchestrator</title>',
         '<desc id="hgd">Requests from Outlook email, supplier systems and staff chat go to Oskar, the central orchestrator. '
         'Oskar routes each request to one of thirteen specialist agents in four groups: bookings, itineraries and quotes, operations, and finance and contracts. '
         'Agent output goes through booking-system checks, a person approves anything risky, and the result is sent and saved. All agents share one AI platform.</desc>',
         '<defs><marker id="ha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8A96A3"/></marker></defs>']

    def rect(x, y, w, h, fill, stroke, rx=12, dash=""):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>')

    def text(x, y, t, size=14, weight=500, fill="#13233A", anchor="start"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{_esc(t)}</text>')

    def line(x1, y1, x2, y2, both=False, d=0):
        ms = ' marker-start="url(#ha)"' if both else ""
        o.append(f'<path class="ln" style="animation-delay:{d}s" d="M{x1} {y1} L{x2} {y2}" stroke="#8A96A3" stroke-width="1.5" fill="none" marker-end="url(#ha)"{ms}/>')

    # inputs
    for i, (t, sub) in enumerate([("Outlook email", "Supplier, customer, bank"), ("Supplier systems", "APIs and websites"), ("Staff chat", "Operations team")]):
        x = 330 + i * 190
        o.append('<g class="nd">'); rect(x, 30, 160, 64, "#FFFFFF", "#C9D2D0")
        text(x + 80, 57, t, 14.5, 700, anchor="middle"); text(x + 80, 77, sub, 12.5, 500, "#5B6675", "middle"); o.append('</g>')
        line(x + 80, 96, 600, 226, d=0.1)
    # Oskar
    o.append('<g class="nd" style="animation-delay:.15s">'); rect(470, 228, 260, 176, "#13233A", "#13233A", 16)
    text(600, 268, "Central orchestrator", 13, 700, "#7FD1BF", "middle")
    text(600, 304, "Oskar", 30, 700, "#FFFFFF", "middle")
    for k, ln in enumerate(["Reads every request and", "routes it to the right specialist,", "with the context it needs"]):
        text(600, 334 + k * 19, ln, 13.5, 500, "#C7D3DD", "middle")
    o.append('</g>')
    # groups: (title, agents, side, y)
    pos = [("L", 140), ("L", 372), ("R", 140), ("R", 330)]
    for gi, ((gt, agents), (side, gy)) in enumerate(zip(groups, pos)):
        rows = (len(agents) + 1) // 2
        gh = 46 + rows * 52 + 6
        gx = 40 if side == "L" else 830
        d = 0.3 + gi * 0.1
        o.append(f'<g class="nd" style="animation-delay:{d}s">'); rect(gx, gy, 330, gh, "#F3F8F6", "#BFDCD4", 14)
        text(gx + 16, gy + 28, gt, 14, 700, "#0E7C6B")
        for ai, (name, job) in enumerate(agents):
            px = gx + 14 + (ai % 2) * 155; py = gy + 42 + (ai // 2) * 52
            rect(px, py, 147, 44, "#FFFFFF", "#D3E6E0", 10)
            text(px + 12, py + 19, name, 14, 700); text(px + 12, py + 35, job, 12, 500, "#3A4757")
        o.append('</g>')
        cy = gy + gh / 2
        if side == "L": line(468, min(max(cy, 250), 380), 372, cy, both=True, d=d)
        else: line(732, min(max(cy, 250), 380), 828, cy, both=True, d=d)
    # checks chain
    chain = [("Booking system checks", "Records, allergens, contracts", "#FFFFFF", "#C9D2D0"),
             ("Human approval", "Money and cancellations", "#FFF4E0", "#EBCB8B"),
             ("Sent and saved", "Replies, bookings, records", "#FFFFFF", "#C9D2D0")]
    for i, (t, sub, f, st) in enumerate(chain):
        x = 250 + i * 250
        o.append(f'<g class="nd" style="animation-delay:{0.8 + i * 0.1}s">'); rect(x, 560, 210, 70, f, st)
        text(x + 105, 590, t, 14.5, 700, anchor="middle"); text(x + 105, 611, sub, 12.5, 500, "#5B6675", "middle"); o.append('</g>')
        if i < 2: line(x + 212, 595, x + 248, 595, d=0.9 + i * 0.1)
    line(600, 406, 355, 558, d=0.8)
    # platform
    o.append('<g class="nd" style="animation-delay:1.1s">'); rect(40, 664, 1120, 64, "#FFFFFF", "#13233A")
    text(600, 691, "Shared AI platform", 14.5, 700, anchor="middle")
    text(600, 712, "Claude, OpenAI GPT and Gemini · fallback chain with shared circuit breakers · tracing and cost per call · redacted logs", 12.5, 500, "#5B6675", "middle")
    o.append('</g></svg>')
    return "\n".join(o)


def _wrap(t, maxc):
    lines = [""]
    for w_ in t.split():
        if len(lines[-1]) + len(w_) + 1 > maxc: lines.append(w_)
        else: lines[-1] = (lines[-1] + " " + w_).strip()
    return lines


def cycle_diagram(nodes, band, title):
    """A loop: top row left to right, bottom row right to left, then back to the start."""
    W = 1200; top_n = (len(nodes) + 1) // 2; bot = nodes[top_n:]; topr = nodes[:top_n]
    gap = 40; bw = (W - 80 - gap * (top_n - 1)) / top_n; bh = 118
    y1, y2 = 40, 40 + bh + 70; H = y2 + bh + (110 if band else 30)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Workflow: {_esc(title)}" font-family="Inter,system-ui,sans-serif">',
         '<defs><marker id="ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8A96A3"/></marker></defs>']
    def node(x, y, i, nd):
        t, sub = nd[0], nd[1]; kind = nd[2] if len(nd) > 2 else ""
        fill, stroke, tc, sc, nc = "#FFFFFF", "#C9D2D0", "#13233A", "#5B6675", "#0E7C6B"
        if kind == "ai": fill, stroke, tc, sc, nc = "#13233A", "#13233A", "#FFFFFF", "#C7D3DD", "#7FD1BF"
        if kind == "human": fill, stroke = "#FFF4E0", "#EBCB8B"
        o.append(f'<g class="nd" style="animation-delay:{0.1*i}s"><rect x="{x:.0f}" y="{y}" width="{bw:.0f}" height="{bh}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        o.append(f'<text x="{x+16:.0f}" y="{y+26}" font-size="12.5" font-weight="700" fill="{nc}">{i+1:02d}</text>')
        o.append(f'<text x="{x+16:.0f}" y="{y+50}" font-size="15.5" font-weight="700" fill="{tc}">{_esc(t)}</text>')
        for k, ln in enumerate(_wrap(sub, int((bw - 30) / 7.2))[:3]):
            o.append(f'<text x="{x+16:.0f}" y="{y+72+k*17}" font-size="13" fill="{sc}">{_esc(ln)}</text>')
        o.append('</g>')
    def arrow(x1, y1_, x2, y2_, dl, d=0):
        o.append(f'<path class="ln" style="animation-delay:{d}s" d="M{x1:.0f} {y1_:.0f} L{x2:.0f} {y2_:.0f}" stroke="#8A96A3" stroke-width="1.5" fill="none" marker-end="url(#ca)"/>')
    xs = [40 + i * (bw + gap) for i in range(top_n)]
    for i, nd in enumerate(topr):
        node(xs[i], y1, i, nd)
        if i < top_n - 1: arrow(xs[i] + bw + 3, y1 + bh / 2, xs[i + 1] - 3, y1 + bh / 2, 0, 0.1 * i + 0.05)
    # bottom row runs right to left, starting under the last top node
    bx = [xs[top_n - 1 - k] for k in range(len(bot))]
    arrow(xs[top_n - 1] + bw / 2, y1 + bh + 3, bx[0] + bw / 2, y2 - 3, 0, 0.1 * top_n)
    for k, nd in enumerate(bot):
        node(bx[k], y2, top_n + k, nd)
        if k < len(bot) - 1: arrow(bx[k] - 3, y2 + bh / 2, bx[k + 1] + bw + 3, y2 + bh / 2, 0, 0.1 * (top_n + k) + 0.05)
    # loop back
    lx = bx[-1]
    o.append(f'<path class="loop" d="M{lx - 3:.0f} {y2 + bh/2:.0f} L{18} {y2 + bh/2:.0f} L18 {y1 + bh/2:.0f} L{xs[0] - 3:.0f} {y1 + bh/2:.0f}" stroke="#0E7C6B" stroke-width="1.5" stroke-dasharray="5 4" fill="none" marker-end="url(#ca)"/>')
    o.append(f'<text x="{(18 + xs[1])/2 - 10:.0f}" y="{(y1 + y2 + bh)/2 + 5:.0f}" font-size="12.5" font-weight="700" fill="#0E7C6B">Next round</text>')
    if band:
        by = y2 + bh + 36
        o.append(f'<g class="nd"><rect x="40" y="{by}" width="1120" height="56" rx="12" fill="#F3F8F6" stroke="#BFDCD4" stroke-width="1.5"/>')
        o.append(f'<text x="600" y="{by+34}" text-anchor="middle" font-size="13.5" fill="#24313F">{_esc(band)}</text></g>')
    o.append('</svg>')
    return "\n".join(o)


def arch_diagram(cols, band, title):
    """Architecture: labelled component boxes left to right, each listing what it does, with a shared band below."""
    wrap = _wrap
    n = len(cols); W = 1200; gap = 34; bw = (W - 80 - gap * (n - 1)) / n
    def _need(c):
        h = 34 + 21 * len(wrap(c[1], int(bw / 10.2))[:2]) + 10
        for it in c[2]: h += 17 * len(wrap(it, int((bw - 46) / 7.1))) + 7
        return h + 14
    top = 44
    bh = max(150, max(_need(c) for c in cols)); H = top + bh + (120 if band else 30)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Architecture: {_esc(title)}" font-family="Inter,system-ui,sans-serif">',
         '<defs><marker id="aa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8A96A3"/></marker></defs>']
    for i, c in enumerate(cols):
        role, name, items = c[0], c[1], c[2]; kind = c[3] if len(c) > 3 else ""
        x = 40 + i * (bw + gap); d = 0.12 * i
        fill, stroke, tc, ic, rc = "#FFFFFF", "#C9D2D0", "#13233A", "#3A4757", "#0E7C6B"
        if kind == "ai": fill, stroke, tc, ic, rc = "#13233A", "#13233A", "#FFFFFF", "#C7D3DD", "#7FD1BF"
        if kind == "human": fill, stroke = "#FFF4E0", "#EBCB8B"
        o.append(f'<g class="nd" style="animation-delay:{d}s">')
        o.append(f'<text x="{x:.0f}" y="{top-14}" font-size="12.5" font-weight="700" fill="#0E7C6B">{_esc(role)}</text>')
        o.append(f'<rect x="{x:.0f}" y="{top}" width="{bw:.0f}" height="{bh}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        yy = top + 34
        for ln in wrap(name, int(bw / 10.2))[:2]:
            o.append(f'<text x="{x+18:.0f}" y="{yy}" font-size="16.5" font-weight="700" fill="{tc}">{_esc(ln)}</text>'); yy += 21
        yy += 10
        o.append(f'<line x1="{x+18:.0f}" y1="{yy-8}" x2="{x+bw-18:.0f}" y2="{yy-8}" stroke="{"#2E4560" if kind=="ai" else "#E1E7E5"}" stroke-width="1"/>')
        for it in items:
            ls = wrap(it, int((bw - 46) / 7.1))
            o.append(f'<circle cx="{x+22:.0f}" cy="{yy+8}" r="3" fill="{rc}"/>')
            for ln in ls:
                yy += 0
                o.append(f'<text x="{x+32:.0f}" y="{yy+12}" font-size="13" fill="{ic}">{_esc(ln)}</text>'); yy += 17
            yy += 7
        o.append('</g>')
        if i < n - 1:
            o.append(f'<path class="ln" style="animation-delay:{d+0.1}s" d="M{x+bw+3:.0f} {top+bh/2} L{x+bw+gap-3:.0f} {top+bh/2}" stroke="#8A96A3" stroke-width="1.5" fill="none" marker-end="url(#aa)"/>')
    if band:
        by = top + bh + 34
        o.append(f'<g class="nd" style="animation-delay:{0.12*n}s"><rect x="40" y="{by}" width="1120" height="58" rx="12" fill="#F3F8F6" stroke="#BFDCD4" stroke-width="1.5"/>')
        o.append(f'<text x="600" y="{by+35}" text-anchor="middle" font-size="13.5" fill="#24313F">{_esc(band)}</text></g>')
    o.append('</svg>')
    return "\n".join(o)


def flow_diagram(stages, title):
    """Five-ish stages left to right. A stage may be marked 'ai' (navy) or 'human' (amber)."""
    n = len(stages); W = 1200; gap = 36; bw = (W - 80 - gap * (n - 1)) / n; bh = 128; y = 40
    out = [f'<svg viewBox="0 0 {W} 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{_esc(title)}" font-family="Inter,system-ui,sans-serif">',
           '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8A96A3"/></marker></defs>']
    for i, st in enumerate(stages):
        t, sub = st[0], st[1]; kind = st[2] if len(st) > 2 else ""
        x = 40 + i * (bw + gap)
        fill, stroke, tc, sc = "#FFFFFF", "#C9D2D0", "#13233A", "#5B6675"
        if kind == "ai": fill, stroke, tc, sc = "#13233A", "#13233A", "#FFFFFF", "#C7D3DD"
        if kind == "human": fill, stroke = "#FFF4E0", "#EBCB8B"
        d = 0.15 * i
        out.append(f'<g class="nd" style="animation-delay:{d}s"><rect x="{x:.0f}" y="{y}" width="{bw:.0f}" height="{bh}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        out.append(f'<text x="{x+18:.0f}" y="{y+30}" font-size="13" font-weight="700" fill="{"#7FD1BF" if kind=="ai" else "#0E7C6B"}">{i+1:02d}</text>')
        out.append(f'<text x="{x+18:.0f}" y="{y+56}" font-size="16" font-weight="700" fill="{tc}">{_esc(t)}</text>')
        words = sub.split(); lines = [""]; maxc = int(bw / 7.6)
        for w_ in words:
            if len(lines[-1]) + len(w_) + 1 > maxc: lines.append(w_)
            else: lines[-1] = (lines[-1] + " " + w_).strip()
        for k, ln in enumerate(lines[:3]):
            out.append(f'<text x="{x+18:.0f}" y="{y+80+k*18}" font-size="13.5" fill="{sc}">{_esc(ln)}</text>')
        out.append('</g>')
        if i < n - 1:
            out.append(f'<path class="ln" style="animation-delay:{d+0.1}s" d="M{x+bw+4:.0f} {y+bh/2} L{x+bw+gap-4:.0f} {y+bh/2}" stroke="#8A96A3" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>')
    out.append('</svg>')
    return "\n".join(out)


def render(p, img, cta):
    big = p["impact"][0]
    stats = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["impact"][1:])
    mx = max([b for _, b, _ in p.get("bars", [])] or [1])
    bars = "".join(
        f'<li><span class="t">{t}</span><span class="tr" aria-hidden="true"><i class="b" style="width:{b/mx*100:.1f}%"></i><i class="a" style="width:{a_/mx*100:.1f}%"></i></span>'
        f'<span class="n"><b>{b} → {a_}</b> min</span><span class="pc">{round((b-a_)/b*100)}% faster</span></li>'
        for t, b, a_ in p.get("bars", []))
    right = (f'<div class="c3-bars"><p class="c3-bh"><span>Minutes per task</span><span class="lg"><i class="b"></i>Before <i class="a"></i>After</span></p><ul>{bars}</ul></div>'
             if p.get("bars") else f'<ul class="c3-stats">{stats}</ul>')
    note = f'<p class="c3-foot">{p["impact_note"]}</p>' if p.get("impact_note") else ""
    meta = p.get("meta", ("Client", p.get("client", "")))
    links = "".join(f'<a class="c3-link" href="{h}">{l}</a>' for l, h in p.get("links", []))
    links_html = f'<p class="c3-links">{links}</p>' if links else ""
    all_figs = p.get("figures", [])
    hero_fig = ""
    if all_figs:   # the first screenshot sits beside the headline, so visitors see the product straight away
        f, alt, t, cap = all_figs[0]
        hero_fig = (f'<figure class="c3-shot"><a class="pf-zoom" href="{img}{f}" aria-label="Open full size: {t}">'
                    f'<img src="{img}{f}" alt="{alt}"></a><figcaption><b>{t}.</b> {cap}</figcaption></figure>')
    figs = "".join(
        f'<figure><a class="pf-zoom" href="{img}{f}" aria-label="Open full size: {t}"><img src="{img}{f}" alt="{alt}" loading="lazy"></a><figcaption><h3>{t}</h3><p>{cap}</p></figcaption></figure>'
        for f, alt, t, cap in all_figs[1:])
    demo = ""
    if figs:
        lead = f'<p class="c3-lead">{p["demo_lead"]}</p>' if p.get("demo_lead") else ""
        demo = f'<section class="c3-sec"><h2>{p.get("demo_title", "Inside the system")}</h2>{lead}<div class="c3-figs">{figs}</div><p class="c3-note">{p["fig_note"]}</p></section>'
    if p.get("agent_groups"):
        dg = hub_diagram(p["agent_groups"])
    elif p.get("cycle"):
        dg = cycle_diagram(p["cycle"], p.get("arch_band", ""), p["title"])
    elif p.get("arch"):
        dg = arch_diagram(p["arch"], p.get("arch_band", ""), p["title"])
    elif p.get("agent_tags"):
        dg = diagram(p["agent_tags"])
    else:
        dg = flow_diagram(p["stages"], p["title"])
    def _layer(l):
        n, chips = l[0], l[1]
        desc = f'<span class="lyd">{l[2]}</span>' if len(l) > 2 else ""
        hl = " hl" if n.startswith(("AI", "Models", "Orchestration", "Agent runtime")) else ""
        return f'<div class="ly{hl}"><p class="ln2">{n}{desc}</p><ul>' + "".join(f"<li>{c}</li>" for c in chips) + "</ul></div>"
    layers = "".join(_layer(l) for l in p["layers"])
    ctrl = "".join(f"<li>{c}</li>" for c in p["controls"])
    ctitle = p.get("controls_title", "Engineering controls")
    stack_html = f'<div class="c3-arch"><div class="c3-layers">{layers}</div><div class="c3-ctrl"><p class="ln2">{ctitle}</p><ul>{ctrl}</ul></div></div>'
    alist = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p.get("agent_jobs", []))
    agents_html = f'<details class="c3-more"><summary>{p.get("agents_title", "Meet the agents")}</summary><ul class="c3-alist">{alist}</ul></details>' if alist else ""
    safe = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["safe"])
    deep_html = ""
    if p.get("deep"):
        dp = p["deep"]
        parts = []
        for b in dp["blocks"]:
            kind = b["type"]
            h = f'<h3>{b["title"]}</h3>' if b.get("title") else ""
            if kind == "table":
                rows = "".join(f'<tr><td><code>{n}</code></td><td>{d}</td><td><span class="acc {c}">{a}</span></td></tr>' for n, d, a, c in b["rows"])
                body = f'<div class="tbl"><table><thead><tr><th>{b["cols"][0]}</th><th>{b["cols"][1]}</th><th>{b["cols"][2]}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            elif kind == "calls":
                body = f'<div class="calls{" one" if len(b["items"]) == 1 else ""}">' + "".join(
                    f'<div class="call"><h4>{t}</h4><p class="lbl">{b.get("in_label", "Tool call")}</p><pre>{html.escape(rq)}</pre><p class="lbl">{b.get("out_label", "Response")}</p><pre>{html.escape(rs)}</pre></div>'
                    for t, rq, rs in b["items"]) + "</div>"
            elif kind == "steps":
                body = f'<ol class="steps{" five" if len(b["items"]) == 5 else ""}">' + "".join(
                    f'<li class="{c[2] if len(c) > 2 else ""}"><b>{c[0]}</b><span>{c[1]}</span></li>' for c in b["items"]) + "</ol>"
            elif kind == "code":
                body = '<div class="calls code">' + "".join(
                    f'<div class="call"><h4>{t}</h4><p class="lbl">{fn}</p><pre>{html.escape(code)}</pre>{f"<p class=\"cap\">{cap}</p>" if cap else ""}</div>'
                    for t, fn, code, cap in b["items"]) + "</div>"
            elif kind == "compare":
                hd = "".join(f"<th>{c}</th>" for c in b["cols"])
                rows = "".join("<tr>" + f"<td><b>{r[0]}</b></td>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in b["rows"])
                body = f'<div class="tbl"><table class="cmp"><thead><tr>{hd}</tr></thead><tbody>{rows}</tbody></table></div>'
            elif kind == "results":
                rows = "".join(f'<tr><td><code>{n}</code></td><td>{d}</td><td class="num {c}">{v}</td></tr>' for n, d, v, c in b["rows"])
                body = f'<div class="tbl"><table><thead><tr><th>{b["cols"][0]}</th><th>{b["cols"][1]}</th><th>{b["cols"][2]}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            else:  # points
                body = '<div class="sep">' + "".join(f"<div><h4>{a}</h4><p>{t}</p></div>" for a, t in b["items"]) + "</div>"
            bnote = f'<p class="c3-note">{b["note"]}</p>' if b.get("note") else ""
            parts.append(h + body + bnote)
        lk = "".join(f'<a class="c3-link" href="{h}">{l}</a>' for l, h in dp.get("links", []))
        deep_html = (f'<section class="c3-sec c3-deep"><h2>{dp["title"]}</h2><p class="c3-lead">{dp["intro"]}</p>'
                     + (f'<p class="c3-links">{lk}</p>' if lk else "") + "".join(parts) + "</section>")
    problem = "".join(f'<p class="c3-lead">{x}</p>' for x in p["problem"])
    extra = ""
    for sec in p.get("sections", []):   # free sections: a title, paragraphs, and optional title/text cards
        body = "".join(f'<p class="c3-lead">{x}</p>' for x in sec.get("paras", []))
        if sec.get("cards"):
            cls = "c3-safe c3-two" if len(sec["cards"]) % 2 == 0 else "c3-safe"
            body += f'<div class="{cls}">' + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in sec["cards"]) + "</div>"
        extra += f'<section class="c3-sec"><h2>{sec["title"]}</h2>{body}</section>'
    if p.get("applies"):
        extra += '<section class="c3-sec"><h2>Where this applies</h2><div class="c3-safe">' + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["applies"]) + "</div></section>"
    if p.get("prod"):
        extra += '<section class="c3-sec"><h2>How I\'d take it to production</h2><div class="c3-safe c3-two">' + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["prod"]) + "</div></section>"
    if cta[2]:
        btn = f'<a href="{cta[2]}">{cta[3]}</a>'
    else:
        btn = f"<p><b>{cta[3]}</b></p>" if cta[3] else ""
    return f"""<div class="c3">
<section class="c3-hero{' split' if hero_fig else ''}"><div class="c3-htext"><p class="c3-tag">{p['tag']}</p><h1>{p['title']}</h1><p class="c3-sub">{p['sub']}</p>
<p class="c3-client"><b>{meta[0]}:</b> {meta[1]}</p>{links_html}</div>{hero_fig}</section>
<section class="c3-impact" aria-labelledby="imp"><h2 id="imp" class="c3-kicker">{p.get('impact_title', 'Business impact')}</h2>
<div class="c3-imp"><div class="c3-big"><b>{big[0]}</b><span>{big[1]}</span></div>
{right}</div>
{note}</section>
{demo}
<section class="c3-sec c3-ps"><div><h2>Problem statement</h2>{problem}</div>
<div><h2>Solution</h2><p class="c3-lead">{p['solution']}</p></div></section>
<section class="c3-sec"><h2>Architecture</h2><p class="c3-lead">{p['built']}</p>
<div class="c3-diagram">{dg}</div>
{agents_html}
<div class="c3-tech"><h3>Technology stack</h3>{stack_html}</div></section>
{deep_html}
{extra}<section class="c3-sec"><h2>{p.get('safe_title', 'AI guardrails')}</h2><div class="c3-safe">{safe}</div></section>
<section class="c3-cta"><h2>{cta[0]}</h2><p>{cta[1]}</p>{btn}</section>
</div>"""


BACKOFFICE = dict(
    slug="back-office-agents",
    tag="Back-office AI agents · Travel",
    agents_title="Meet the fourteen agents",
    title="An AI workforce powering complex back-office operations",
    sub="Fourteen AI agents automate supplier communications, bookings, document processing and day-to-day operations, with people in control where it matters.",
    client="An award-winning inbound tour operator for Australia and New Zealand",
    impact=[("~400 <small>hours</small>", "Estimated staff hours saved per month across two operations teams"),
            ("45 → 5", "Minutes · Transfer bookings"),
            ("60 → 10", "Minutes · Supplier emails"),
            ("45 → 10", "Minutes · Menu preparation"),
            ("20 → 5", "Minutes · API bookings")],
    bars=[("Transfer bookings", 45, 5), ("Supplier emails", 60, 10), ("Menu preparation", 45, 10), ("API bookings", 20, 5)],
    impact_note="The monthly figure is the client's operational estimate across the group and individual travel teams. Itinerary planning is the one area still in progress: it needs some manual review.",
    problem=["Every trip the client sells involves dozens of suppliers, each confirming by email in its own format. Itineraries, group menus and payment matching were done by hand, and mistakes often surfaced weeks later.",
             "Rule-based automation couldn't cope, because the work needs judgement. And any AI had to be safe: it could never move money, cancel a booking or send a wrong itinerary on its own."],
    solution="A team of AI agents that runs the back office end to end: reading supplier emails, making bookings, planning itineraries and menus, checking contracts and matching payments. The team only sees the work that needs a decision, and now runs the system day to day.",
    automated=[("Bookings", "supplier confirmations logged, transfers and supplier bookings made, by API or on supplier websites"),
               ("Itineraries", "group itineraries generated, individual itineraries built in chat, spreadsheets imported and exported"),
               ("Group dining", "menus planned against each restaurant's allergen list"),
               ("Contracts and quotes", "supplier contracts reviewed, quotes checked before they go out"),
               ("Payments", "bank payments matched to bookings")],
    built="I led the solution architecture and end-to-end development: the 14-agent system, supplier API and email integrations, browser automation, and the validation and human-approval steps.",
    agent_tags=[("Emily", "Booking emails"), ("Alex", "API bookings"), ("Onyx", "Online bookings"), ("Travis", "Transfers"),
                ("Holly", "Hotels"), ("Eva", "Itineraries"), ("Iris", "Itinerary import/export"),
                ("Reshma", "Menus"), ("Sally", "Validation"), ("Connor", "Contracts"), ("Penny", "Payments"),
                ("Master Email", "Inbox management"), ("Ada", "Operations assistant")],
    flow=[("Request arrives", "An email, enquiry, contract or payment"),
          ("Routed", "Sent to the right specialist agent"),
          ("AI drafts", "The agent prepares the reply or action"),
          ("System checks", "Against bookings, contracts and allergen lists"),
          ("Person approves", "Money, cancellations and anything uncertain")],
    stack=[],
    layers=[("Integrations", ["Outlook email", "Supplier APIs", "Supplier websites via Playwright", "Client's booking platform"]),
            ("AI models", ["Claude", "OpenAI GPT", "Gemini"]),
            ("Agents and workflows", ["Python agents", "n8n"]),
            ("Data and retrieval", ["MySQL booking data", "Qdrant vector store"])],
    controls=["Retries and automatic fallback across AI providers", "Outputs validated against the booking system", "Tracing for every agent run", "Personal data redacted from logs"],
    agent_jobs=[("Oskar · Orchestrator", "Reads each request and routes it to the right specialist agent."),
                ("Emily · Booking emails", "Reads supplier booking emails and logs each confirmation against its booking."),
                ("Alex · API bookings", "Books suppliers through their APIs and tracks the status of every booking."),
                ("Onyx · Online bookings", "Books on supplier websites that have no API, using browser automation."),
                ("Travis · Transfers", "Books transfers and shared coach services."),
                ("Holly · Hotels", "Handles hotel requests and rates with suppliers."),
                ("Eva · Itineraries", "Builds group itineraries and individual traveller itineraries in chat."),
                ("Iris · Itinerary import/export", "Imports itineraries from spreadsheets and exports them for customers."),
                ("Reshma · Menus", "Plans group restaurant menus against each restaurant's allergen list."),
                ("Sally · Validation", "Checks quotes and itineraries are correct and bookable before they go out."),
                ("Connor · Contracts", "Reviews new supplier contracts and flags changes to rates and terms."),
                ("Penny · Payments", "Matches bank payments to the right bookings."),
                ("Master Email · Inbox management", "Keeps the shared inboxes in order so every email reaches the right agent."),
                ("Ada · Operations assistant", "Answers the team's questions about bookings in chat.")],

    demo_lead="A working version of the system, built on sample data so it can be shown without client information. It shows seven of the fourteen agents.",
    figures=[("backoffice-routing.jpg", "A supplier booking confirmation: what arrived, the checks the AI ran, and the booking update and reply it sent on its own.", "Agent orchestration", "A routine supplier confirmation is routed to the booking agent, checked against the booking system and completed with no one involved."),
             ("backoffice-queue.jpg", "The staff review queue: nine items waiting for a person, four finished by the AI, and zero actions taken without approval on money, allergies or contracts.", "Operations dashboard", "The review queue shows the team only the work that needs a person, already prepared, with the agent that raised it and why."),
             ("backoffice-scam.jpg", "An inbox where a suspicious email asking to mark an invoice paid is held for a person to review.", "Exception handling: a fraudulent payment request", "An email tries to trick the AI into marking an invoice paid and refunding money. It is held for a person, and the instructions are not followed."),
             ("backoffice-menu.jpg", "A group dinner menu for 24 guests with one severe nut allergy. An unsafe dessert was caught and swapped, and the email waits for approval.", "Exception handling: a severe food allergy", "An unsafe dessert is caught against the restaurant's allergen list and swapped before the menu goes out for approval.")],
    fig_note="Sample data throughout. Click any screen to see it full size.",
    safe=[("People approve what matters", "Payments, cancellations and anything the AI is unsure about wait for a person. Nothing risky happens automatically."),
          ("Facts come from the system", "Dates, prices and guest numbers come from the booking system. The AI only writes the wording around them."),
          ("Built to resist misuse", "Emails are treated as information, never as instructions, so a message cannot trick the AI into acting.")],
)
