"""Layout polish for the project pages (work/*.html and upwork/work/*.html).

Run after build_work_pages.py / custom_pages.py:  python3 tools/polish.py
Safe to run more than once.
"""
import glob, re, sys
from bs4 import BeautifulSoup

CSS = """
.pf-glance{display:flex;flex-direction:column;gap:14px;margin-top:24px}
.pf-glance>div{display:grid;grid-template-columns:240px 1fr;gap:8px 32px;background:#F3F6F4;border-radius:14px;padding:28px 32px}
.pf-glance h3{font-size:20px!important;line-height:1.3}
.pf-glance ul{margin:0!important;font-size:17px!important;line-height:1.65!important}
.pf-glance li+li{margin-top:6px}
.pf-dec{display:grid!important;grid-template-columns:repeat(3,1fr);gap:40px 32px!important}
.pf-dec>div p{font-size:17px!important;line-height:1.6}
.pf-res{list-style:none;padding:0!important;margin:0!important}
.pf-res li{display:grid;grid-template-columns:190px 1fr;gap:4px 24px;align-items:baseline;padding:14px 0;border-top:1px solid rgba(255,255,255,.14);font-size:18px}
.pf-res li:first-child{border-top:0;padding-top:0}
.pf-res li.plain{grid-template-columns:1fr}
.pf-res b{color:#fff;font-size:22px;font-weight:700;letter-spacing:-0.01em}
.pf-res li.plain b{font-size:inherit}
a.pf-zoom{display:block;cursor:zoom-in}
#pf-lb{position:fixed;inset:0;background:rgba(10,24,23,.92);display:none;align-items:center;justify-content:center;padding:24px;z-index:50;cursor:zoom-out}
#pf-lb.on{display:flex}
#pf-lb img{max-width:100%;max-height:100%;border-radius:8px;background:#fff}
#pf-lb button{position:absolute;top:16px;right:20px;background:none;border:0;color:#fff;font:600 16px Inter,system-ui,sans-serif;cursor:pointer;padding:8px}
@media (max-width:900px){.pf-dec{grid-template-columns:repeat(2,1fr)}}
@media (max-width:720px){.pf-glance>div{grid-template-columns:1fr;padding:24px}.pf-res li{grid-template-columns:1fr}}
@media (max-width:600px){.pf-dec{grid-template-columns:1fr}}
"""

JS = """
(function(){var lb=document.getElementById('pf-lb'),im=lb.querySelector('img'),last;
function close(){lb.classList.remove('on');im.removeAttribute('src');if(last)last.focus();}
document.querySelectorAll('a.pf-zoom').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();last=a;im.src=a.href;im.alt=a.querySelector('img').alt;lb.classList.add('on');lb.querySelector('button').focus();});});
lb.addEventListener('click',close);document.addEventListener('keydown',function(e){if(e.key==='Escape'&&lb.classList.contains('on'))close();});})();
"""

LABEL = "margin:0 0 4px;font-size:14px;font-weight:700;color:#3D4146"
EYEBROW = "margin:0 0 14px;font-size:15.5px;font-weight:700;color:#0E7C6B"

# Back-office results, rewritten to lead with the number.
BACKOFFICE_RESULTS = [
    ("~400 hours", "staff time saved a month across the group and individual travel teams (the client team's estimate)"),
    ("45 → 5 min", "booking a transfer by email"),
    ("45 → 10 min", "building a menu grid and sending it to the restaurant"),
    ("60 → 10 min", "sorting supplier emails and logging confirmations"),
    ("20 → 5 min", "booking through a supplier API"),
    ("In progress", "itinerary planning still needs some manual review"),
]

NUM = re.compile(r"(~?\d[\d,.]*\+?(?:\s?-\s?\d[\d,.]*)?(?:\s?(?:of \d+|minutes|hours|days|weeks|products|suppliers|vendors|mailboxes|reps|s\b|finished assets))?)")


def style_set(el, **kv):
    parts = [p for p in (el.get("style") or "").split(";") if p.strip()]
    d = {}
    for p in parts:
        k, _, v = p.partition(":")
        d[k.strip()] = v.strip()
    for k, v in kv.items():
        k = k.replace("_", "-")
        if v is None:
            d.pop(k, None)
        else:
            d[k] = v
    el["style"] = ";".join(f"{k}:{v}" for k, v in d.items())


def polish(path):
    s = BeautifulSoup(open(path, encoding="utf-8"), "html.parser")
    if s.find("style", id="pf-polish"):
        return False
    st = s.new_tag("style", id="pf-polish"); st.string = CSS
    s.head.append(st)
    secs = s.main.find_all("section", recursive=False)
    hero = secs[0]

    # 1. Eyebrow: normal case, same look as the home page card labels.
    eb = hero.find("p")
    t = re.sub(r"^Case study · ", "", eb.get_text())
    t = re.sub(r" · 20\d\d$", "", t)
    eb.string = t
    eb["style"] = EYEBROW
    style_set(hero, padding="80px 32px 24px")

    # Results banner label and Client / Stack labels: normal case.
    for p in hero.find_all("p"):
        if "text-transform:uppercase" in (p.get("style") or ""):
            keep_margin = "margin:0" if p.get_text() == "Results" else None
            p["style"] = LABEL if not keep_margin else "margin:0;font-size:15.5px;font-weight:700;color:#0E7C6B"
    # 5. Client and Stack no wider than the intro.
    for d in hero.find_all("div", recursive=False):
        if "border-top" in (d.get("style") or ""):
            for p in d.find_all("p"):
                if (p.get("style") or "").startswith("margin:0;font-size:16px") and "max-width" not in p["style"]:
                    style_set(p, max_width="900px")

    for sec in secs[1:]:
        # 7. Even spacing between sections.
        style_set(sec, padding="40px 32px")
        h2 = sec.find("h2")
        name = h2.get_text() if h2 else ""

        # 3. At a glance: one roomy row per question.
        if name == "At a glance":
            grid = h2.find_next_sibling("div")
            grid["class"] = ["pf-glance"]; del grid["style"]

        # 4. Key design decisions: even three-column grid.
        if name == "Key design decisions":
            grid = h2.find_next_sibling("div")
            grid["class"] = ["pf-dec"]

        # 6. Results: rows that lead with the numbers.
        if name == "Results":
            ul = sec.find("ul")
            if ul:
                ul["class"] = ["pf-res"]
                if "back-office" in path:
                    ul.clear()
                    for lead, rest in BACKOFFICE_RESULTS:
                        li = s.new_tag("li"); b = s.new_tag("b"); b.string = lead
                        li.append(b); sp = s.new_tag("span"); sp.string = rest; li.append(sp)
                        ul.append(li)
                else:
                    for li in ul.find_all("li"):
                        html = li.decode_contents()
                        new = NUM.sub(lambda m: f"<b>{m.group(1)}</b>", html, count=2)
                        li.clear(); li.append(BeautifulSoup(new, "html.parser"))
                        li["class"] = ["plain"]

    # 2. Screenshots: same width, click to see full size.
    for fig in s.main.find_all("figure"):
        style_set(fig, width="100%", max_width="960px")
        img = fig.find("img")
        if img and img.parent.name != "a":
            a = s.new_tag("a", href=img["src"]); a["class"] = ["pf-zoom"]
            a["aria-label"] = "Open full size: " + img.get("alt", "screenshot")
            img.wrap(a)
    if s.main.find("a", class_="pf-zoom"):
        lb = BeautifulSoup('<div id="pf-lb" role="dialog" aria-modal="true" aria-label="Full-size screenshot"><button type="button">Close</button><img alt=""></div>', "html.parser")
        s.body.append(lb)
        sc = s.new_tag("script"); sc.string = JS; s.body.append(sc)

    open(path, "w", encoding="utf-8").write(str(s))
    return True


if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("work/*.html") + glob.glob("upwork/work/*.html"))
    print(sum(polish(f) for f in files), "pages polished")
