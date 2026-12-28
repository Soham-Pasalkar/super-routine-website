"""Builds the Super Routine content pages (pack, ingredient, about) and sitemap.xml.

Run from the repo root:  python3 tools/build_pages.py
Page content lives in tools/content.py. Edit it there, then re-run this script.
"""
import json, os, re, subprocess, sys, html, datetime

sys.path.insert(0, os.path.dirname(__file__))
from content import AUTHOR, PAGES, SITE  # noqa: E402

TODAY = datetime.date.today().isoformat()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PIXEL = open(os.path.join(ROOT, "tools", "meta_pixel.html"), encoding="utf-8").read()

GA = open(os.path.join(ROOT, "tools", "ga.html"), encoding="utf-8").read()

NAV = [("Day Pack", "/day-pack/"), ("Night Pack", "/night-pack/"),
       ("Ingredients", "/ingredients/"), ("About", "/about/")]


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def apply_synced(pages):
    """Pages in tools/synced_pages.json were hand-edited in HTML (e.g. the 25-nutrient formula update).
    Their stored article HTML takes priority over the structured fields in content.py."""
    path = os.path.join(ROOT, "tools", "synced_pages.json")
    if not os.path.exists(path):
        return pages
    synced = json.load(open(path, encoding="utf-8"))
    blurbs = synced.pop("_blurbs", {})
    out, seen = [], set()
    import content
    for a in content.SCIENCE:  # keep hand-edited hub card text for existing articles
        a["blurb"] = blurbs.get(a["path"], a["blurb"])
        if a["path"] in synced:
            a["h1"] = synced[a["path"]]["h1"]
    for p in pages:
        if p["path"] == content.SCI:
            p["body"] = p["body"].replace(re.search(r'<div class="cards">.*?</div>', p["body"], re.S).group(0), content._sci_cards())
        if p["path"] in synced:
            p = dict(p, **synced[p["path"]]); seen.add(p["path"])
        out.append(p)
    out += [dict(v) for k, v in synced.items() if k not in seen]
    return out


def page_html(p):
    url = SITE + p["path"]
    modified = p.get("modified") or TODAY  # set "modified" in synced_pages.json when you edit a page
    crumbs = [("Home", "/")] + p.get("crumbs", []) + [(p["crumb"], p["path"])]
    crumb_html = " / ".join(
        f'<a href="{c[1]}">{esc(c[0])}</a>' if i < len(crumbs) - 1 else esc(c[0])
        for i, c in enumerate(crumbs))

    graph = [{
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[0], "item": SITE + c[1]}
                            for i, c in enumerate(crumbs)]}]
    page_type = p.get("schema_type", "MedicalWebPage")
    node = {"@type": page_type, "@id": url + "#page", "url": url, "name": strip_tags(p["h1"]),
            "headline": strip_tags(p["h1"]), "description": p["description"], "inLanguage": "en-IN",
            "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"},
            "datePublished": p.get("published", TODAY), "dateModified": modified}
    if page_type != "AboutPage":
        node["author"] = {"@id": SITE + "/about/#founder"}
        node["reviewedBy"] = {"@id": SITE + "/about/#founder"}
        node["lastReviewed"] = p.get("reviewed") or modified
    if p.get("about"):
        node["about"] = {"@type": "Thing", "name": p["about"]}
    graph.append(node)
    if True:
        graph.append({"@type": "Person", "@id": SITE + "/about/#founder", "name": AUTHOR["name"],
                      "jobTitle": AUTHOR["title"], "worksFor": {"@id": SITE + "/#org"},
                      "url": SITE + "/about/", "knowsAbout": AUTHOR["knows"]})
    graph.append({"@type": "Organization", "@id": SITE + "/#org", "name": "Super Routine",
                  "alternateName": ["SuperRoutine", "Super Routine Supplements", "Super Routine Daily Supplements", "superroutine.in"],
                  "url": SITE + "/", "logo": SITE + "/assets/logo-square.png",
                  "sameAs": ["https://www.instagram.com/super.routine/", "https://www.linkedin.com/company/super-routine/"]})
    if p.get("merge_org"):
        graph[-1] = {**graph[-1], **p["merge_org"]}
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in p["faq"]]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))

    byline = ""
    if p.get("byline", True):
        byline = (f'<p class="byline"><span>Written and reviewed by <a href="/about/">{esc(AUTHOR["name"])}</a>, '
                  f'{esc(AUTHOR["title"])}</span><span>Updated {datetime.date.fromisoformat(modified).strftime("%d %b %Y")}</span></p>')
    answer = f'<div class="answer"><p>{p["answer"]}</p></div>' if p.get("answer") else ""
    facts = ""
    if p.get("facts"):
        facts = '<div class="facts">' + "".join(
            f"<div><small>{esc(k)}</small><b>{esc(v)}</b></div>" for k, v in p["facts"]) + "</div>"
    faq = ""
    if p.get("faq"):
        faq = "<h2>FAQ</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in p["faq"])
    sources = ""
    if p.get("sources"):
        sources = '<h2>Sources</h2><ol class="sources">' + "".join(
            f'<li><a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(t)}</a></li>' for t, u in p["sources"]) + "</ol>"
    disclaimer = ('<div class="note"><p><strong>Not medical advice.</strong> Super Routine is a food supplement, '
                  'not a medicine, and is not intended to diagnose, treat, cure or prevent any disease. Speak to your '
                  'doctor before use if you are pregnant, breastfeeding, under 18, have a medical condition or take '
                  'any medicine.</p></div>')
    join = ('<section class="join"><h2>Join the founding list</h2><p>Get first access and the founding price '
            'when Super Routine launches.</p><a href="/#join">Claim your spot →</a></section>')
    nav = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in NAV)
    foot = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in [("Home", "/")] + NAV[:3] + [("Science", "/science/")] + NAV[3:] + [("FAQ", "/faq/"), ("Policies", "/policies/"), ("Press", "/press/")])

    content = p["inner"] if "inner" in p else "\n".join(
        [answer, facts, p["body"], faq, disclaimer, sources])
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["description"])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0B2654">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Super Routine">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["description"])}">
<meta property="og:image" content="{SITE}/assets/pack-7in1.jpg?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site/pages.css">
<script type="application/ld+json">{ld}</script>
{PIXEL}{GA}</head>
<body>
<header class="top"><div class="in"><a class="logo" href="/" aria-label="Super Routine home"><img src="/assets/site/logo.webp" alt="Super Routine" width="350" height="209"></a><nav aria-label="Main">{nav}<a class="cta" href="/#join">Join</a></nav></div></header>
<main>
<p class="crumbs">{crumb_html}</p>
<article>
<h1>{p["h1"]}</h1>
{byline}
{content}
</article>
{join}
</main>
<footer><div class="in"><nav aria-label="Footer">{foot}</nav><p>Super Routine LLP, Shriram Society, Warje, Pune, Maharashtra. FSSAI Lic. No. 11526996001416. Contact: <a href="mailto:superroutineindia@gmail.com">superroutineindia@gmail.com</a>, <a href="tel:+919529966963">+91 95299 66963</a>.</p><p>© {TODAY[:4]} Super Routine. Food supplements are not a substitute for a varied, balanced diet and a healthy lifestyle.</p></div></footer>
</body>
</html>
'''


def edited(rel):
    """Real last-edit date of a hand-made page: today if it has uncommitted changes, else its last commit."""
    run = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout.strip()
    return TODAY if run("status", "--porcelain", "--", rel) else (run("log", "-1", "--format=%cs", "--", rel) or TODAY)


def main():
    # hand-made pages the builder does not generate
    urls = [(SITE + "/", "1.0", edited("index.html")), (SITE + "/waitlist/", "0.7", edited("waitlist/index.html"))]
    for p in apply_synced(PAGES):
        out = os.path.join(ROOT, p["path"].strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page_html(p))
        urls.append((SITE + p["path"], p.get("priority", "0.8"), p.get("modified") or TODAY))
        print("wrote", out)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr, mod in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{mod}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    print("sitemap:", len(urls), "urls")


if __name__ == "__main__":
    main()
