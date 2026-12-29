"""Builds the inner pages (breathing tool, health form, topic pages) from one template.

Run from the repository root:  python3 tools/build_pages.py
Each page lives in its own folder as index.html, so its address is /<slug>/.
"""
import json, os, html

BASE = "https://arahanthyadav-alt.github.io/yoga-by-nats/"
SPARK = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1C10.8 7 13 9.2 19 10 13 10.8 10.8 13 10 19 '
         '9.2 13 7 10.8 1 10 7 9.2 9.2 7 10 1Z" fill="currentColor"/></svg>')
DIV = f'<div class="div" aria-hidden="true"><i></i>{SPARK}<i></i></div>'


def page(slug, title, description, body, extra_head="", script=""):
    url = BASE + slug + "/"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title, quote=False)} | Yoga by Nats</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f7f2ea">
<meta property="og:type" content="article"><meta property="og:site_name" content="Yoga by Nats">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og/og-main.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="../favicon.png"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="manifest" href="../manifest.webmanifest"><meta name="apple-mobile-web-app-title" content="Yoga by Nats"><meta name="mobile-web-app-capable" content="yes">
<link rel="preload" href="../fonts/jost-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/marcellus-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/page.css">
{extra_head}
</head>
<body>
<header class="top"><div class="in">
  <a class="brand" href="../"><img class="lt" src="../mark-navy.webp" alt="" width="44" height="34"><img class="dk" src="../mark-light.webp" alt="" width="44" height="34">Yoga by Nats</a>
  <nav class="links" aria-label="Main"><a href="../#story">About me</a><a href="../#avatar">Avatar quiz</a><a href="../#classes">Classes</a><a href="../breathe/">Breathe</a></nav>
  <a class="btn nb" href="../#book"><span class="w">Book a free chat</span><span class="m">Free chat</span></a>
  <button class="menu" id="menuBtn" type="button" aria-expanded="false" aria-controls="menuPanel"><span class="bars" aria-hidden="true"></span><span class="sr">Menu</span></button>
</div>
<div class="mpanel" id="menuPanel" hidden><a href="../">Home</a><a href="../#story">About me</a><a href="../#avatar">Take the avatar quiz</a><a href="../#classes">Classes</a><a href="../breathe/">Breathing tool</a><a href="../#book" class="btn">Book a free chat</a></div>
</header>
<main>
{body}
</main>
<footer>
  <div class="flinks"><a href="../breathe/">Free breathing tool</a><a href="../yoga-for-pcos/">Yoga for PCOS</a><a href="../yoga-for-stress-and-anxiety/">Yoga for stress and anxiety</a><a href="../yoga-for-better-sleep/">Yoga for better sleep</a><a href="../yoga-for-beginners/">Yoga for beginners</a><a href="../online-yoga-classes-bengaluru/">Online yoga classes</a><a href="../health/">Health form</a></div>
  <img class="lt" src="../logo-navy-sm.webp" alt="Yoga by Nats" width="71" height="80" loading="lazy"><img class="dk" src="../logo-light-sm.webp" alt="" width="71" height="80" loading="lazy">
  <p>Yoga supports your doctor's advice, it doesn't replace it. Please check with them about any health condition.</p>
  <p>© Yoga by Nats · <a href="https://wa.me/919922009105">WhatsApp</a> · <a href="https://instagram.com/yogabynats">Instagram</a> · <a href="mailto:yogabynats@gmail.com">yogabynats@gmail.com</a></p>
</footer>
<script>{{const mb=document.getElementById("menuBtn"),mp=document.getElementById("menuPanel"),set=o=>{{mb.setAttribute("aria-expanded",o);mp.hidden=!o}};mb.addEventListener("click",()=>set(mp.hidden));addEventListener("keydown",e=>{{if(e.key==="Escape"&&!mp.hidden){{set(false);mb.focus()}}}})}}</script>
<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("../sw.js").catch(()=>{{}}));</script>
<script async src="https://gc.zgo.at/count.js" data-goatcounter="https://yogabynats.goatcounter.com/count"></script>
{script}
</body>
</html>
'''


def cta(text="Want a practice made for you?"):
    return f'''<section class="band cta-band"><div class="narrow">
  <h2 style="margin-top:0">{text}</h2>
  <p class="soft">Take the 2-minute avatar quiz, or book a free 15-minute chat with me.</p>
  <div class="row"><a class="btn" href="../#book">Book a free chat</a><a class="btn ghost" href="../#avatar">Find your yoga avatar</a></div>
</div></section>'''


def related(current):
    pages = [("yoga-for-pcos", "Yoga for PCOS"), ("yoga-for-stress-and-anxiety", "Stress and anxiety"),
             ("yoga-for-better-sleep", "Better sleep"), ("yoga-for-beginners", "Beginners"),
             ("online-yoga-classes-bengaluru", "Online classes"), ("breathe", "Breathing tool")]
    links = "".join(f'<a href="../{s}/">{t}</a>' for s, t in pages if s != current)
    return f'<h3>Read next</h3><div class="related">{links}</div>'


def article(slug, label, title, description, sections_html, art_svg=""):
    body = f'''<article class="band"><div class="narrow">
  <div class="crumb"><a href="../">Home</a> / {html.escape(label, quote=False)}</div>
  <span class="hand">{html.escape(label, quote=False)}</span>
  <h1>{html.escape(title, quote=False)}</h1>
  <figure class="art">{art_svg}</figure>
  {sections_html}
  {DIV}
  {related(slug)}
</div></article>
{cta()}'''
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": description,
          "author": {"@type": "Person", "name": "Natasha", "jobTitle": "Yoga teacher (RYT 200)"},
          "publisher": {"@type": "Organization", "name": "Yoga by Nats"}, "mainEntityOfPage": BASE + slug + "/"}
    head = '<script type="application/ld+json">' + json.dumps(ld) + "</script>"
    write(slug, page(slug, title, description, body, head))


def write(slug, content):
    os.makedirs(slug, exist_ok=True)
    with open(os.path.join(slug, "index.html"), "w") as f:
        f.write(content)


# ---------------------------------------------------------------- topic pages
from topics import TOPICS  # noqa: E402  (content lives in tools/topics.py)

import art  # noqa: E402
for t in TOPICS:
    article(t["slug"], t["label"], t["title"], t["description"], t["html"], getattr(art, t["art"]))

# ---------------------------------------------------------------- breathing tool + health form
from tools_pages import BREATHE, HEALTH  # noqa: E402

BREATHE["body"] = BREATHE["body"].replace("__SEATED__", art.SEATED)
for p in (BREATHE, HEALTH):
    write(p["slug"], page(p["slug"], p["title"], p["description"], p["body"], p.get("head", ""), p["script"]))

# ---------------------------------------------------------------- sitemap
slugs = [t["slug"] for t in TOPICS] + ["breathe", "health"]
urls = "".join(f"<url><loc>{BASE}{s}/</loc></url>" for s in [""] + slugs).replace(f"{BASE}/", BASE)
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + urls + "</urlset>\n")
print("built", len(slugs), "pages")
