import json, html, sys, os
BASE = sys.argv[1] if len(sys.argv) > 1 else "https://itacloud.netlify.app"
here = os.path.dirname(os.path.abspath(__file__))
decks = json.load(open(os.path.join(here, "decks.json"), encoding="utf-8"))
decks.sort(key=lambda d: d.get("published", ""), reverse=True)
out = os.path.join(here, "site"); os.makedirs(out, exist_ok=True)
e = html.escape

def fmt(s):
    s = int(s); return f"{s//60}:{s%60:02d}"

ICONS = [
 '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="30" cy="30" r="20" fill="#2d6fc2"/><path d="M10 30h40M30 10c8 8 8 32 0 40M30 10c-8 8-8 32 0 40" stroke="#fff" stroke-width="3" fill="none"/><path d="M40 38l14 6-6 2-2 6z" fill="#e8683f"/></svg>',
 '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="14" fill="none" stroke="#e8683f" stroke-width="10" stroke-dasharray="7 4"/><circle cx="32" cy="32" r="6" fill="#2d6fc2"/></svg>',
 '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="8" y="14" width="48" height="32" rx="4" fill="#2d6fc2"/><rect x="4" y="46" width="56" height="6" rx="3" fill="#1d3f91"/><path d="M32 20l4 8 8 1-6 5 2 8-8-4-8 4 2-8-6-5 8-1z" fill="#ffd65c"/></svg>',
 '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="6" y="20" width="52" height="28" rx="14" fill="#2d6fc2"/><path d="M18 28v12M12 34h12" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="42" cy="30" r="3.5" fill="#e8683f"/><circle cx="48" cy="38" r="3.5" fill="#ffd65c"/></svg>']

cards = []
for i, d in enumerate(decks):
    t = d["title"]; tag = ""
    if t.startswith("טיפ ") and ":" in t:
        tag, t = t.split(":", 1); tag += ":"; t = t.strip()
    steps = "".join(f"<li>{e(s['title'])}</li>" for s in d["slides"][1:])
    cards.append(f'''<article class="card"><a href="#v-{e(d['id'])}" aria-label="{e(d['title'])}">
<div class="mini"><div><small>{e(tag) or str(len(d['slides']))+' שקופיות'}</small><h3>{e(t)}</h3></div>{ICONS[i%4]}</div>
<div class="bar"><i></i><span>{fmt(d['duration'])}</span></div></a>
<div class="meta"><p>{e(d['summary'])}</p><ol>{steps}</ol></div></article>''')

data = json.dumps(decks, ensure_ascii=False).replace("<", "\\u003c")
ld = json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"itacloud","alternateName":"לימוד קלוד לילדים","url":BASE+"/","inLanguage":"he"}, ensure_ascii=False)

page = open(os.path.join(here, "template.html"), encoding="utf-8").read()
page = page.replace("{{BASE}}", BASE).replace("{{CARDS}}", "\n".join(cards)).replace("{{DATA}}", data).replace("{{LD}}", ld).replace("{{COUNT}}", str(len(decks))).replace("{{FIRST}}", e(decks[0]["id"]))
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(out, "googlec27b5ae84f6de186.html"), "w").write("google-site-verification: googlec27b5ae84f6de186.html")
open(os.path.join(out, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}/</loc><lastmod>{decks[0]["published"]}</lastmod></url></urlset>\n')
print("built", len(decks), "decks for", BASE)
# Files in media/ are served as they are, under /media/
import shutil
if os.path.isdir(os.path.join(here, "media")):
    shutil.copytree(os.path.join(here, "media"), os.path.join(out, "media"), dirs_exist_ok=True)
