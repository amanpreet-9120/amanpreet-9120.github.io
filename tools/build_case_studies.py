"""Build the project case study pages (layout v3) for the main site and the Upwork version.

    python3 tools/build_case_studies.py

Each page keeps its own <head>, header and footer; only <main> and the page styles are replaced.
Safe to run more than once. Content lives in tools/case_content.py, layout in tools/case_layout2.py.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import case_layout2 as L  # noqa: E402
from case_content import PROJECTS  # noqa: E402
from polish import JS as LIGHTBOX_JS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

LIGHTBOX = ('<div id="pf-lb" role="dialog" aria-modal="true" aria-label="Full-size screenshot">'
            '<button type="button">Close</button><img alt=""></div>')
LB_CSS = """
a.pf-zoom{display:block;cursor:zoom-in}
#pf-lb{position:fixed;inset:0;background:rgba(10,24,23,.92);display:none;align-items:center;justify-content:center;padding:24px;z-index:50;cursor:zoom-out}
#pf-lb.on{display:flex}
#pf-lb img{max-width:100%;max-height:100%;border-radius:8px;background:#fff}
#pf-lb button{position:absolute;top:16px;right:20px;background:none;border:0;color:#fff;font:600 16px Inter,system-ui,sans-serif;cursor:pointer;padding:8px}
"""

VERSIONS = {
    "main": dict(dir=ROOT / "work", img="../images/work/",
                 cta=lambda p: (p.get("cta_title", "Have a similar project in mind?"),
                                p.get("cta_text", "Let's talk about how AI could work for your team, while keeping your people in control."),
                                "../index.html#contact", "Discuss an AI automation project")),
    "upwork": dict(dir=ROOT / "upwork" / "work", img="../../images/work/",
                   cta=lambda p: (p.get("cta_title", "Have a similar project in mind?"),
                                  p.get("cta_text", "Let's talk about how AI could work for your team, while keeping your people in control."),
                                  "", "Reply to my proposal on Upwork and I'll walk you through how this could work for your team.")),
}


def clean(html):
    html = re.sub(r'<style id="(pf-polish|c3css)">.*?</style>', "", html, flags=re.S)
    html = re.sub(r'<div[^>]*id="pf-lb"[^>]*>.*?</div>', "", html, flags=re.S)
    html = re.sub(r"<script>\s*\(function\(\)\{var lb=.*?</script>", "", html, flags=re.S)
    html = re.sub(r'<script id="c3js">.*?</script>', "", html, flags=re.S)
    return html


def build(p, version):
    v = VERSIONS[version]
    path = v["dir"] / f"{p['slug']}.html"
    if not path.exists():  # new project: start from an existing page shell
        shell = (v["dir"] / "claims-extraction.html").read_text(encoding="utf-8")
        shell = re.sub(r"<title>.*?</title>", f"<title>{p['card']} | Amanpreet Kaur</title>", shell, count=1)
        path.write_text(shell, encoding="utf-8")
    html = clean(path.read_text(encoding="utf-8"))
    desc = re.sub(r"<[^>]+>", "", p["sub"]).replace('"', "&quot;")
    html = re.sub(r'<meta content="[^"]*" name="description"/>', lambda m: f'<meta content="{desc}" name="description"/>', html, count=1)
    q = dict(p)
    if version == "upwork":  # no links that leave the site
        q["links"] = [(l, h) for l, h in p.get("links", []) if not h.startswith("http")]
        if p.get("deep"):
            q["deep"] = dict(p["deep"], links=[(l, h) for l, h in p["deep"].get("links", []) if not h.startswith("http")])
    main = L.render(q, v["img"], v["cta"](p))
    html = re.sub(r"<main>.*?</main>", lambda m: "<main>" + main + "</main>", html, flags=re.S)
    html = html.replace("</head>", f'<style id="c3css">{L.CSS}{LB_CSS}</style>\n</head>', 1)
    tail = f'<script id="c3js">{L.JS}</script>'
    if p.get("figures"):
        tail = LIGHTBOX + f"<script>{LIGHTBOX_JS}</script>" + tail
    html = html.replace("</body>", tail + "\n</body>", 1)
    path.write_text(html, encoding="utf-8")
    return path


if __name__ == "__main__":
    for p in PROJECTS:
        for ver in VERSIONS:
            print(build(p, ver).relative_to(ROOT))
