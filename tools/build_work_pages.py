"""Build the detailed project pages from the Langkraft AI site's built case studies.

Usage: python tools/build_work_pages.py /path/to/langkraft-website/out

Writes work/<slug>.html (main portfolio) and upwork/work/<slug>.html (Upwork version:
no outside links, hidden from search engines), and copies the screenshots to images/work/.
The pages are written as an independent consultant: no company name, no contact details.
"""
import re, shutil, sys
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent))
from summaries import render

SRC = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parent.parent
SLUGS = ["vendor-negotiations", "sales-assistant", "mcp-bigquery", "product-discovery",
         "creative-engine", "front-desk-agents", "voice-receptionist"]

def site_css():
    first = BeautifulSoup((SRC / f"case-study-{SLUGS[0]}.html").read_text(), "html.parser")
    css = ""
    for link in first.head.find_all("link", rel="stylesheet"):
        href = link.get("href", "")
        if href.startswith("/_next/"):
            css += (SRC / href.lstrip("/")).read_text()
    for st in first.body.find_all("style"):
        css += st.get_text()
    css += "\n.lk-reveal{opacity:1!important;transform:none!important}\n"
    return css

CSS = site_css()

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{title} | Amanpreet Kaur</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>{css}
.pf-top{{position:sticky;top:0;z-index:5;background:rgba(15,46,44,.96)}}
.pf-top div{{max-width:1200px;margin:0 auto;padding:0 32px;height:64px;display:flex;align-items:center;gap:24px}}
.pf-top a{{color:#DDF3EC;text-decoration:none;font-size:15px;font-weight:500}}
.pf-top a.name{{color:#fff;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:19px;margin-right:auto}}
.pf-foot{{max-width:1200px;margin:0 auto;padding:56px 32px 48px;color:#55595F;font-size:14px;display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between}}
.pf-foot a{{color:#0E7C6B;font-weight:600}}
</style>
</head>
<body style="margin:0;font-family:Inter,system-ui,sans-serif;color:#0F2E2C;background:#fff">
<header class="pf-top"><div><a class="name" href="{home}">Amanpreet Kaur</a><a href="{home}#work">All projects</a></div></header>
<main>
{content}
</main>
<footer class="pf-foot"><span>© 2026 Amanpreet Kaur · Gurgaon, India</span><a href="{home}#work">Back to all projects</a></footer>
</body>
</html>
"""

def build(slug, upwork):
    soup = BeautifulSoup((SRC / f"case-study-{slug}.html").read_text(), "html.parser")
    sections = soup.body.find_all("section")[:-1]          # drop the company call-to-action
    for sec in sections:
        for h in sec.find_all(["h2", "h3"]):
            for t in h.find_all(string=True):
                t.replace_with(t.replace("What we built", "What I built"))
        # links to company articles: remove the paragraph that holds them
        for a in sec.find_all("a", href=re.compile(r"^/")):
            (a.find_parent("p") or a).decompose()
        # the open-source box: keep the link on the main site, drop it on the Upwork version
        for a in sec.find_all("a", href=re.compile(r"github\.com")):
            if upwork:
                box = a.find_parent("div")
                a.decompose()
                for p in box.find_all("p"):
                    if "GitHub" in p.get_text():
                        p.string = "An open-source version of the assistant runs on sample data or a real HubSpot account. I'm happy to share the code here on Upwork."
        for img in sec.find_all("img"):
            name = img["src"].split("/")[-1]
            shutil.copy(SRC / "images" / name, ROOT / "images" / "work" / name)
            img["src"] = ("../../" if upwork else "../") + "images/work/" + name
    parts = [str(s) for s in sections]
    parts.insert(1, render(slug))                         # three-part summary after the intro
    content = "\n".join(parts)
    assert not re.search("langkraft", content, re.I), slug
    title = sections[0].find("h1").get_text(strip=True)
    desc = sections[0].find("h1").find_next("p").get_text(" ", strip=True).replace('"', "'")
    html = PAGE.format(robots='<meta name="robots" content="noindex, nofollow">\n' if upwork else "",
                       title=title, desc=desc, up="../../" if upwork else "../",
                       home="../" if upwork else "../", css=CSS, content=content)
    out = ROOT / ("upwork/work" if upwork else "work") / f"{slug}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return title

(ROOT / "images" / "work").mkdir(parents=True, exist_ok=True)
for slug in SLUGS:
    print(slug, "->", build(slug, False), "|", build(slug, True) and "upwork ok")
