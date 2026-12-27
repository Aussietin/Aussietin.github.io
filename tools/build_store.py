"""Builds store/index.html from assets/store/products.json. Run: python3 tools/build_store.py
Sale prices switch back to the normal price by themselves when the sale ends."""
import datetime, html, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((R / 'assets/store/products.json').read_text())
e = lambda s: html.escape(str(s or ''), quote=True)
G = [('play', 'On your phone', 'Android apps on Google Play.'), ('games', 'Games', 'Small games you can start straight away. Desk Hoon is the odd one out: it downloads.'),
     ('props', '3D props for your game', 'Low poly packs to build scenes with. Try a free sampler first.'), ('audio', 'Sounds and sprites', 'An Aussie Christmas, ready for a jam game.'), ('tools', 'Tools', 'Guardrails for people running several Claude Code agents at once.')]
SKIP = {'demo-rpg'}  # old prototype under an old account name
SHORT = {'crewbelt': 'Crewbelt', 'crewbelt-sampler': 'Crewbelt Sampler', 'crewbelt-team': 'Crewbelt Team (5 seats)', 'psx-interior-kit': 'PSX Interior Kit', 'low-poly-props-everything-bundle': 'Everything Bundle: 234 props',
         'derelict-server-room': 'Derelict Server Room', 'derelict-server-room-sampler': 'Derelict sampler', 'industrial-plant-and-yard': 'Industrial Plant & Yard', 'industrial-plant-and-yard-sampler': 'Industrial sampler',
         'rustic-homestead-furniture': 'Rustic Homestead', 'rustic-homestead-furniture-sampler': 'Homestead sampler', 'cane-cutter': 'Cane Cutter demo', 'grog-compass': 'Grog Compass', 'haulout': 'Haulout'}
FIRST = ['haulout', 'cane-cutter', 'fifth-wheel', 'chroma-curve', 'backyard-skids', 'sparkwire-arcade-vol-1', 'stormkeeper', 'desk-hoon', 'low-poly-props-everything-bundle', 'psx-interior-kit', 'derelict-server-room', 'industrial-plant-and-yard', 'rustic-homestead-furniture', 'crewbelt']
KIND = {'prop pack': 'props', 'audio': 'audio', 'sprites': 'audio', 'tool': 'tools', 'game': 'games'}
NOW = datetime.datetime.now(datetime.timezone.utc)
us = lambda v: f'US${v:.2f}'
def item(p):
    q = p['price']; o = dict(title=SHORT.get(p['slug'], p['title']), url=p['url'], tagline=p['tagline'], cover='assets/store/' + p['cover'], group='play' if p['store'] == 'Google Play' else KIND[p['kind']], was='', ends='', full='')
    o['price'] = 'Free' if q['model'] == 'free' else 'Pay what you want' if q['model'] == 'pay-what-you-want' else us(q['normal'])
    if q['sale'] and datetime.datetime.fromisoformat(q['sale_ends'].replace('Z', '+00:00')) > NOW: o.update(price=us(q['sale']), was=us(q['normal']), ends=q['sale_ends'], full=us(q['normal']))
    o['where'] = ', '.join(p['platforms']) or p['store']
    return o
prods = [p for p in D['products'] if p['slug'] not in SKIP]
prods.sort(key=lambda p: (bool(p['sampler_for']), FIRST.index(p['slug']) if p['slug'] in FIRST else 99, p['title']))
items = [item(p) for p in prods]
for i in items: assert i['url'].startswith('https://') and (R / i['cover']).exists(), i
def card(i):
    img = f'<img src="../{e(i["cover"])}" alt="" loading="lazy" width="640" height="508">' if i.get('cover') else f'<div class="blank" aria-hidden="true">{e(i["title"][:1])}</div>'
    was = f' <s>{e(i["was"])}</s>' if i.get('was') else ''
    ends = f' data-ends="{e(i["ends"])}" data-full="{e(i["full"])}"' if i['ends'] else ''
    tag = f'<em>{e(i["tag"])}</em>' if i.get('tag') else ''
    return f'<li><a href="{e(i["url"])}">{img}<div class="t"><b>{e(i["title"])}</b><p>{e(i["tagline"])}</p><div class="m"><strong{ends}>{e(i["price"])}{was}</strong><span>{e(i["where"])}</span>{tag}</div></div></a></li>'
secs = ''.join(f'<section id="{k}"><h2>{t}</h2><p class="d">{d}</p><ul>{"".join(card(i) for i in items if i["group"] == k)}</ul></section>' for k, t, d in G if any(i['group'] == k for i in items))
nav = ''.join(f'<a href="#{k}">{t}</a>' for k, t, _ in G if any(i['group'] == k for i in items))
desc = 'Games, apps, 3D props and tools by AussieTin, and where to get each one.'
(R / 'store/index.html').write_text(f'''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AussieTin: games, apps and props</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://aussietin.github.io/store/"><meta name="theme-color" content="#0C0F0D">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:title" content="Everything I've made: games, apps and props"><meta property="og:description" content="{desc}">
<meta property="og:url" content="https://aussietin.github.io/store/"><meta property="og:image" content="https://aussietin.github.io/assets/store/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500&family=JetBrains+Mono:wght@500;700;800&display=swap" rel="stylesheet">
<style>
:root{{--void:#0C0F0D;--panel:#131A16;--rule:#26332C;--fg:#D8E7DD;--dim:#9DB3A6;--green:#33E67A;--mono:"JetBrains Mono",ui-monospace,monospace}}
*{{box-sizing:border-box;margin:0;min-width:0}}html{{scroll-behavior:smooth;color-scheme:dark}}body{{background:var(--void);color:var(--fg);font:17px/1.5 "IBM Plex Sans",system-ui,sans-serif}}
.w{{max-width:1240px;margin:auto;padding:0 clamp(16px,4vw,48px)}}a{{color:inherit}}a:focus-visible{{outline:3px solid var(--green);outline-offset:3px}}
header{{padding:clamp(40px,8vw,88px) 0 28px}}h1{{font:800 clamp(34px,6.4vw,68px)/1.02 var(--mono);letter-spacing:-.035em;max-width:16ch}}header p{{color:var(--dim);font-size:19px;margin-top:18px;max-width:56ch}}
nav{{display:flex;gap:8px;overflow-x:auto;padding:4px 0 14px;border-bottom:1px solid var(--rule)}}nav a{{flex:none;font:500 15px var(--mono);text-decoration:none;border:1px solid var(--rule);border-radius:6px;padding:11px 14px}}nav a:hover{{border-color:var(--green)}}
section{{padding:clamp(36px,6vw,64px) 0 0}}h2{{font:700 clamp(24px,3.4vw,34px)/1.15 var(--mono);letter-spacing:-.02em}}.d{{color:var(--dim);margin:8px 0 20px}}
ul{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:18px}}li a{{display:flex;flex-direction:column;height:100%;text-decoration:none;background:var(--panel);border-radius:10px;overflow:hidden}}li a:hover b{{text-decoration:underline;text-underline-offset:4px}}
img,.blank{{display:block;width:100%;height:auto;aspect-ratio:315/250;object-fit:cover;background:#1b2620}}.blank{{display:grid;place-items:center;font:800 90px var(--mono);color:var(--green)}}
.t{{padding:16px;display:flex;flex-direction:column;flex:1;gap:8px}}b{{font:700 18px/1.25 var(--mono)}}.t p{{color:var(--dim);font-size:16px}}.m{{margin-top:auto;padding-top:6px;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline;font-size:15px}}strong{{color:var(--green);font-weight:500;font-size:17px}}s{{color:var(--dim);font-size:15px}}.m span,.m em{{color:var(--dim);font-style:normal}}
footer{{margin-top:64px;padding:28px 0 56px;border-top:1px solid var(--rule);color:var(--dim);font-size:15px}}footer a{{margin-right:20px;display:inline-block;padding:8px 0}}
@media(max-width:520px){{li a{{display:grid;grid-template-columns:118px minmax(0,1fr)}}img,.blank{{height:100%;aspect-ratio:auto}}.t{{padding:13px 14px}}.t p{{font-size:15px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style></head><body><div class="w"><header><h1>Everything I've made so far.</h1><p>Games, phone apps, 3D props and a few tools, made by one person in regional Queensland, with AI helping on the code. Tap anything to get it.</p></header>
<nav aria-label="Sections">{nav}</nav><main>{secs}</main>
<footer><a href="https://sparkwirelab.itch.io/">itch.io</a><a href="https://play.google.com/store/apps/dev?id=8638727012230159037">Google Play</a><a href="https://www.youtube.com/@aussietin">YouTube</a><a href="../">More about me</a><p>Prices checked {datetime.date.fromisoformat(D["checked"][:10]).strftime("%-d %B %Y")}. itch prices are in US dollars and can change, so the store page has the final price. No tracking on this page; fonts load from Google.</p></footer></div><script>document.querySelectorAll('[data-ends]').forEach(n=>{{if(Date.now()>Date.parse(n.dataset.ends))n.textContent=n.dataset.full}})</script></body></html>''')
print(len(items), 'items')
