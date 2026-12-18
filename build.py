"""Build the learn-rattle static site. Run: python3 build.py  (no dependencies)

Every page gets the same head: title, description, canonical URL, Open Graph, Twitter card and
JSON-LD. Content lives in content.py so the facts are in one place.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

from content import BASE, PAGES, PATH, SITE_NAME, UPDATED, UPDATED_ISO

ROOT = Path(__file__).parent


def nav(current: str) -> str:
    items = [p for p in PAGES if p["nav"]]
    links = "".join(
        f'<a href="{PATH}{p["slug"]}"{" aria-current=\"page\"" if p["slug"] == current else ""}>{p["nav"]}</a>'
        for p in items
    )
    return f'<nav class="site-nav" aria-label="Guide">{links}</nav>'


def jsonld(page: dict) -> str:
    graph = [
        {
            "@type": "WebSite",
            "@id": BASE + "#site",
            "url": BASE,
            "name": SITE_NAME,
            "description": PAGES[0]["description"],
            "inLanguage": "en",
        },
        {
            "@type": "TechArticle" if page["slug"] else "WebPage",
            "@id": BASE + page["slug"] + "#page",
            "url": BASE + page["slug"],
            "headline": page["h1"],
            "description": page["description"],
            "dateModified": UPDATED_ISO,
            "datePublished": "2026-12-18",
            "author": {"@type": "Person", "name": "Euan Smith", "url": "https://euansmith.net"},
            "isPartOf": {"@id": BASE + "#site"},
            "about": {
                "@type": "ComputerLanguage",
                "name": "Rattle",
                "alternateName": ["Rattle programming language", "Anthropic Rattle", "Rattle lang"],
                "url": "https://github.com/anthropics/rattle",
                "creator": {"@type": "Organization", "name": "Anthropic", "url": "https://www.anthropic.com"},
                "license": "https://www.apache.org/licenses/LICENSE-2.0",
            },
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Rattle guide", "item": BASE},
                *([{"@type": "ListItem", "position": 2, "name": page["nav"] or page["h1"], "item": BASE + page["slug"]}]
                  if page["slug"] else []),
            ],
        },
    ]
    if page.get("faq"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in page["faq"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def faq_html(faq: list[tuple[str, str]]) -> str:
    rows = "".join(
        f"<details><summary><h3>{html.escape(q)}</h3></summary><p>{a}</p></details>" for q, a in faq
    )
    return f'<section id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Questions people ask about Rattle</h2>{rows}</section>'


def render(page: dict) -> str:
    url = BASE + page["slug"]
    title = html.escape(page["title"])
    desc = html.escape(page["description"])
    body = page["body"]
    if page.get("faq"):
        body += faq_html(page["faq"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{html.escape(page.get('keywords', ''))}">
<meta name="author" content="Euan Smith">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f1e7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#16130f" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Rattle, Anthropic's programming language: an unofficial plain-English guide">
<meta property="article:modified_time" content="{UPDATED_ISO}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}og.png">
<link rel="icon" href="{PATH}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{PATH}style.css">
<link rel="alternate" type="text/plain" href="{BASE}llms.txt" title="llms.txt">
<script type="application/ld+json">{jsonld(page)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="brand" href="{PATH}"><span class="mark" aria-hidden="true">⟡</span> learn rattle</a>
    {nav(page["slug"])}
  </div>
</header>
<main id="main" class="wrap">
<section class="install" aria-labelledby="install-h">
  <p id="install-h" class="install-title">⬇️ Set up Rattle in Claude Code, one paste</p>
  <div class="install-row">
    <code id="install-cmd">/plugin install rattle-assure --marketplace EuanSmith2/rattle-assure</code>
    <button type="button" class="copy" data-copy="install-cmd">Copy</button>
  </div>
  <p class="install-note">Then tell Claude <strong>"set me up with Rattle"</strong>. It builds Rattle, loads Anthropic's skills and catches your agent faking proofs. <a href="https://github.com/EuanSmith2/rattle-assure">⭐ Star rattle-assure on GitHub</a></p>
</section>
<article>
<p class="kicker">{page.get("kicker", "Unofficial guide")}</p>
<h1>{page["h1"]}</h1>
<p class="lede">{page["lede"]}</p>
<p class="meta">Updated {UPDATED} · Every fact links back to <a href="https://github.com/anthropics/rattle">Anthropic's repository</a></p>
{body}
</article>
</main>
<footer class="site-foot">
  <div class="wrap">
    <p><strong>Unofficial.</strong> This guide isn't made, endorsed or reviewed by Anthropic. Rattle is a research preview from Anthropic, released under the Apache 2.0 licence at <a href="https://github.com/anthropics/rattle">github.com/anthropics/rattle</a>. Not to be confused with Rattle, the R data-mining GUI.</p>
    <p>Written by <a href="https://euansmith.net">Euan Smith</a>. Also by me: <a href="https://github.com/EuanSmith2/rattle-assure">rattle-assure</a>, a checker for what a Rattle program actually proves. Source and corrections: <a href="https://github.com/EuanSmith2/learn-rattle">github.com/EuanSmith2/learn-rattle</a>.</p>
  </div>
</footer>
<script>
document.querySelectorAll("button.copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    var t = document.getElementById(b.dataset.copy).textContent;
    var done = function () {{ b.textContent = "Copied"; setTimeout(function () {{ b.textContent = "Copy"; }}, 1500); }};
    if (navigator.clipboard) {{ navigator.clipboard.writeText(t).then(done, function () {{}}); }}
  }});
}});
</script>
</body>
</html>
"""


def main() -> None:
    for page in PAGES:
        out = ROOT / page["slug"] / "index.html" if page["slug"] else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(page), encoding="utf-8")
    urls = "".join(
        f"<url><loc>{BASE}{p['slug']}</loc><lastmod>{UPDATED_ISO[:10]}</lastmod>"
        f"<priority>{'1.0' if not p['slug'] else '0.8'}</priority></url>"
        for p in PAGES if p.get("sitemap", True)
    )
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    print(f"built {len(PAGES)} pages")


if __name__ == "__main__":
    main()
