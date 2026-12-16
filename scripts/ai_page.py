"""Build the "Set up BabyRock with your AI assistant" pages (EN, ES, FR).

Run after simple-site.py:  python3 scripts/simple-site.py && python3 scripts/ai_page.py
The page is written for two readers: the owner, and the AI assistant the owner pastes the link into.
Plain server-rendered HTML, so any assistant that fetches the URL reads every fact.
"""
import html, importlib.util, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("simple_site", HERE / "simple-site.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
from ai_copy import AI

LANGS = S.LANGS; SITE = S.SITE
def url(lang): return SITE + AI[lang]["path"]
def plain(s): return re.sub(r"<[^>]+>", "", s)
def esc(s): return html.escape(s, quote=False)

COPY_JS = """<script>document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-copy]');if(!b)return;var el=document.getElementById(b.getAttribute('data-copy')),st=b.parentNode.querySelector('.s-copied');
function ok(){st.textContent=b.getAttribute('data-done');st.hidden=false}
function sel(){var r=document.createRange();r.selectNodeContents(el);var g=window.getSelection();g.removeAllRanges();g.addRange(r);try{if(document.execCommand('copy'))ok()}catch(x){}}
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(el.textContent).then(ok,sel);else sel()});</script>"""

def ld(lang):
    a = AI[lang]
    org = {"@type": "Organization", "@id": SITE + "#org", "name": "BabyRock", "legalName": "BabyFactory LTD", "url": SITE, "email": "contact@babyrock.ai",
           "telephone": "+34711520944", "founder": {"@type": "Person", "name": "Benjamin Pommeraud"}, "identifier": "UK Companies House 17523851",
           "address": {"@type": "PostalAddress", "streetAddress": "128 City Road", "addressLocality": "London", "postalCode": "EC1V 2NX", "addressCountry": "GB"},
           "sameAs": ["https://find-and-update.company-information.service.gov.uk/company/17523851"]}
    howto = {"@type": "HowTo", "name": a["h1"], "inLanguage": lang, "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": plain(d)} for i, (t, d) in enumerate(a["steps"])]}
    faq = {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(x)}} for q, x in a["faq"]]}
    offers = {"@type": "Product", "name": "BabyRock", "brand": {"@id": SITE + "#org"}, "description": plain(a["desc"]),
              "offers": [{"@type": "Offer", "name": n, "price": str(e).replace("€", "").strip(), "priceCurrency": "EUR", "url": url(lang)} for n, _, e, _, _ in a["plans"]]}
    return json.dumps({"@context": "https://schema.org", "@graph": [org, howto, faq, offers]}, ensure_ascii=False)

def body(lang):
    a = AI[lang]
    steps = "".join(f"<li><strong>{esc(t)}</strong> {d}</li>" for t, d in a["steps"])
    links = "".join(f'<li><span>{a["links"][c]}</span> <a href="{h}">{h.replace("&amp;", "&")}</a></li>'
                    for c in ("google", "instagram", "both", "unsure") for h in [S.link(lang, c, "ai_setup", "ai-" + c, source="ai-assistant", medium="ai")])
    fixes = "".join(f"<div><dt>{esc(p)}</dt><dd>{f}</dd></div>" for p, f in a["fixes"])
    groups = "".join(f"<div><h3>{n}</h3>{S.ticks(items)}</div>" for n, items in a["do"])
    cols = "".join(f"<div><h3>{n}</h3>{S.ticks(items)}</div>" for n, items in (a["auto"], a["ask"]))
    th = "".join(f"<th scope=\"col\">{c}</th>" for c in a["plan_cols"])
    rows = "".join(f"<tr><th scope=\"row\">{n}</th><td>{c}</td><td>{m}</td><td>{y}</td><td>{u}</td></tr>" for n, c, m, y, u in a["plans"])
    legal = " · ".join(f'<a href="{h}">{n}</a>' for n, h in a["legal"])
    faq = "".join(f"<details><summary>{q}</summary><p>{x}</p></details>" for q, x in a["faq"])
    return (f'<div class="s-in s-intro"><h1>{a["h1"]}</h1><p class="s-sub">{a["sub"]}</p>'
            f'<div class="s-prompt"><p id="ai-prompt" class="s-prompt-text">{esc(a["prompt"])}</p>'
            f'<button type="button" class="s-btn" data-copy="ai-prompt" data-done="{html.escape(a["copied"])}" data-cta="ai-copy">{a["copy"]}</button>'
            f'<p class="s-small s-copied" role="status" hidden></p></div>'
            f'<p class="s-small s-left"><a href="#start">{a["self"]}</a></p></div>'
            f'<section id="for-ai"><div class="s-in s-ai"><h2>{a["ai_h"]}</h2><p class="s-sub">{a["ai_intro"]}</p>'
            f'<h3>{a["steps_h"]}</h3><ol class="s-steps">{steps}</ol>'
            f'<h3>{a["links_h"]}</h3><ul class="s-urls">{links}</ul>'
            f'<h3>{a["rules_h"]}</h3>{S.ticks(a["rules"])}'
            f'<h3>{a["fix_h"]}</h3><dl class="s-fix">{fixes}</dl></div></section>'
            f'<section id="what"><div class="s-in"><h2>{a["do_h"]}</h2><div class="s-three s-lists">{groups}</div>'
            f'<h2 class="s-gap">{a["ok_h"]}</h2><div class="s-cols s-lists">{cols}</div>'
            f'<h2 class="s-gap">{a["not_h"]}</h2>{S.ticks(a["not"])}</div></section>'
            f'<section id="prices"><div class="s-in"><h2>{a["plans_h"]}</h2><div class="s-tablewrap"><table class="s-table"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="s-small s-left">{a["plan_note"]}</p><h3>{a["trial_h"]}</h3>{S.ticks(a["trial"])}</div></section>'
            f'<section id="trust"><div class="s-in s-ai"><h2>{a["trust_h"]}</h2>{S.ticks(a["trust"])}<p class="s-legal">{legal}</p></div></section>'
            f'<section id="faq"><div class="s-in"><h2>{a["faq_h"]}</h2><div class="s-faq">{faq}</div></div></section>'
            f'<section id="start"><div class="s-in s-ai"><h2>{a["end_h"]}</h2>{S.choices(lang, "ai_setup")}</div></section>')

def build(lang):
    a = AI[lang]; alt = {l: "/" + AI[l]["path"] for l in LANGS if l != lang}
    s = (S.DOCS / S.P("about", lang) / "index.html").read_text()
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n?', "", s)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url("en")}">'
    s = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: f'<link rel="canonical" href="{url(lang)}">\n' + alts, s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url(lang)}">', s, count=1)
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(a['title'])}</title>", s, count=1)
    for k in ('property="og:title"', 'name="twitter:title"'): s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{html.escape(a["title"])}">', s)
    for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'): s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{html.escape(a["desc"])}">', s)
    s = re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>\n?', "", s)
    s = S.once(s, "</head>", f'<script type="application/ld+json">{ld(lang)}</script>\n</head>')
    s, n1 = re.subn(r'<header class="s-head">[\s\S]*?</header>', lambda m: S.header(lang, alt), s, count=1)
    s, n2 = re.subn(r'<main class="s-main">[\s\S]*?</main>', lambda m: f'<main class="s-main s-aipage"><!--email_off-->{body(lang)}<!--/email_off--></main>', s, count=1)
    s, n3 = re.subn(r'<footer class="s-foot">[\s\S]*?</footer>', lambda m: S.footer(lang, alt) + COPY_JS, s, count=1)
    assert n1 == n2 == n3 == 1, (lang, n1, n2, n3)
    S.write(a["path"] + "index.html", s)

def sitemap():
    p = S.DOCS / "sitemap.xml"; s = p.read_text()
    add = "".join(f"<url><loc>{url(l)}</loc><lastmod>2026-12-16</lastmod></url>\n" for l in LANGS if url(l) not in s)
    if add: p.write_text(S.once(s, "</urlset>", add + "</urlset>"))

if __name__ == "__main__":
    for l in LANGS: build(l)
    sitemap()
