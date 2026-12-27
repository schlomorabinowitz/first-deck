#!/usr/bin/env python3
"""Writes a plain page for every deck, plus the list of all decks and the site map.

The decks live in one place: `const B` in index.html. Run this after changing them:

    python3 tools/build-pages.py

It rewrites decks/, guides/ (from tools/guides.py), site.css, site.js, sitemap.xml, llms.txt and the no-script list in index.html.
stats.js (visitor counts) is written by hand; this puts it on every page.
"""
import hashlib, html, json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://schlomorabinowitz.github.io/first-deck/'
UPDATED = '2026-12-26'
src = (ROOT / 'index.html').read_text()

a = src.index('const B=[') + 8
B = json.loads(src[a:src.index('\nconst Q=[')].rstrip().rstrip(';'))
esc = lambda t: html.escape(html.unescape(str(t)), quote=True)
plain = lambda t: html.unescape(str(t))

# what to call each one: only the ones that are cyberdecks are called cyberdecks
BY_USE = {'carry': 'cyberdeck', 'write': 'writerDeck', 'text': 'off-grid messenger',
          'music': 'pocket music machine', 'games': 'handheld game machine', 'learn': 'cyberdeck', 'rf': 'radio explorer'}
KIND = {'crow': 'laptop kit for a Raspberry Pi', 'pico': 'handheld computer kit', 'iie': 'tiny computer build',
        'mac': 'tiny computer build', 'adabox': 'tiny computer kit', 'badger': 'programmable badge',
        'tufty': 'programmable badge', 'pi400': 'keyboard computer', 'adv': 'pocket computer', 'bumble': 'cyberdeck',
        'tulip': 'music computer', 'zyn': 'stage synth kit', 'nts1': 'synth kit', 'sette': 'pocket synth',
        'glide': 'pocket synth', 'chris': 'music cyberdeck', 'steam': 'Steam Deck laptop case', 'tackle': 'cyberdeck',
        'm1': 'off-grid radio', 'wio': 'off-grid radio',
        'flipper': 'pocket radio multi-tool', 'ouispy': 'camera detector', 'flockyou': 'camera detector',
        'squach': 'camera and tracker detector', 'rayhunter': 'fake cell tower detector', 'ats': 'pocket shortwave radio',
        'h4m': 'handheld software radio', 'tembed': 'pocket radio multi-tool', 'tinysa': 'spectrum analyzer',
        'capkit': 'pocket computer with a radio', 'lambda': 'radio cyberdeck', 'sdrdeck': 'radio cyberdeck'}
GROUPS = [('carry', 'Little computers to carry'), ('text', 'Texting off the grid'), ('write', 'Just for writing'),
          ('music', 'Making music'), ('games', 'Playing old games'), ('learn', 'Learning Linux, networks and code'),
          ('rf', 'Exploring the RF spectrum')]
USE = {'write': 'writing', 'text': 'off-grid texting', 'music': 'music', 'games': 'old games',
       'learn': 'learning Linux and networks', 'carry': 'carrying around',
       'rf': 'exploring the RF spectrum'}
SOLDER = {'no': 'None', 'little': 'A little', 'yes': 'Yes, a lot', 'quiet': "The maker's page doesn't mention any",
          'unk': "We couldn't confirm. Ask before you buy"}
MAKE = {'build': 'You build it', 'ready': 'Comes ready to use', 'either': 'Little or nothing to put together'}


def kind(b):
    return KIND.get(b['id']) or BY_USE[b['use'][0]]


def slug(b):
    n = re.sub(r'(?<=\d)\.(?=\d)', '-', plain(b['name']))  # 2.0 becomes 2-0
    n = re.sub(r"\(used\)|^The |['.!]", '', n).lower()
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')


def join(xs, w='and'):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {w} ' + xs[-1]


SLUG = {b['id']: slug(b) for b in B}
assert len(set(SLUG.values())) == len(B), 'two decks share an address'
ART = lambda n: 'an' if n[0].lower() in 'aeiou' else 'a'

ORN = ('<div class="orn" aria-hidden="true">' + ''.join(f'<i>{html.escape(x, quote=False)}</i>' for x in (
    '.=-=-==============-=-=.', '.------------------.', '>- - - - - - - -<', "'------------------'",
    "'=-=-==============-=-='")) + '</div>')


def win(title, body, cls=''):
    return (f'<section class="win {cls}"><pre class="frame" aria-hidden="true"></pre>{ORN}<div class="bar">'
            f'<span aria-hidden="true">+=-</span> {title} <span aria-hidden="true">-=+</span></div>{body}{ORN}</section>')


def ext(u, t):
    return f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a>'


def bread(up):
    """The Supported by BREAD box, copied from the finder in index.html so there is one of it to change."""
    box = re.search(r'<div class="in bread">.*?</div>', src, re.S)[0]
    home = re.search(r"^const BREAD='(.*?)'", src, re.M)[1]
    return win('Supported by', box.replace('${BREAD}', home).replace('src="img/', f'loading="lazy" src="{up}img/'))


def crumbs(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


def page(path, title, desc, body, data, image='img/share.jpg'):
    up = '../' * path.count('/')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': data}, ensure_ascii=False).replace('<', '\\u003c')
    img = f'<meta property="og:image" content="{SITE}{image}"><meta name="twitter:card" content="summary_large_image">' if image else ''
    foot = re.search(r'<footer class="noprint">(.*?)</footer>', src, re.S)[1]
    foot = re.sub(r' class="tell"', ' class="tell"', re.sub(r'<p class="pages">.*?</p>', '', foot, flags=re.S))
    out = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="First Deck">{img}
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml"><link rel="icon" href="{up}favicon.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}site.css"><script type="application/ld+json">{ld}</script></head><body class="plain">
<pre class="dawn up" aria-hidden="true"></pre>
<nav class="task noprint"><a class="brand" href="{up}">First Deck</a><a href="{up}decks/">All decks</a><a href="{up}guides/">Guides</a><a href="{up}#questions">Find yours</a></nav>
<main id="app">{body}</main>
<footer class="noprint">{foot}</footer>
<script src="{up}site.js"></script><script src="{up}stats.js"></script></body></html>
'''
    f = ROOT / path / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out)


def card(b, up):
    return win(esc(b['name']), f'''<a class="pic" href="{up}decks/{SLUG[b['id']]}/" tabindex="-1" aria-hidden="true"><img src="{up}img/{b['id']}.jpg" alt="" width="1000" height="688" loading="lazy"></a>
<div class="in"><h3><a href="{up}decks/{SLUG[b['id']]}/">{esc(b['name'])}</a></h3><p>{esc(b['line'])}</p><p><b>{esc(b['cost'])}</b>. Made by {esc(b['by'])}.</p></div>''')


def deck(b):
    k, shot = kind(b), b.get('pic') or b['by']
    name, by = plain(b['name']), plain(b['by'])
    url = f"decks/{SLUG[b['id']]}/"
    whose = by + ("'" if by.endswith('s') else "'s")
    where = (f'the {b["src"]} page about it' if b['src'] in ('Hackaday', 'Yanko Design', 'Maker Shed', 'writerDeck list')
             else f'{whose} page on {b["src"]}')
    via = b.get('via')
    credit = (f'<div class="credit"><p>Made by <b>{esc(by)}</b></p><p>Our details come from {ext(b["url"], where)}</p>'
              + (f'<p>Found through {ext(via[1], via[0]) if via[1] else esc(via[0])}</p>' if via else '') + '</div>')
    facts = [('Cost', b['cost']), ('Good for', (lambda t: t[0].upper() + t[1:])(join([USE[u] for u in b['use']]))), ('Building', MAKE[b['make']]),
             ('Soldering', SOLDER[b['solder']]), ('3D printing', 'Yes, for the case' if b['print'] else 'None'),
             ('For a first build', 'Meets our beginner rules' if b['ok'] else 'Harder. Read the note below first')]
    table = '<table class="facts"><tbody>' + ''.join(f'<tr><th scope="row">{x}</th><td>{esc(y)}</td></tr>' for x, y in facts) + '</tbody></table>'
    parts = ''.join(f'<tr><td>{esc(p[0])}' + (f'<small>{esc(p[2])}</small>' if p[2] else '') + '</td><td class="p">'
                    + ('price to check' if p[1] is None else f'${p[1]:,.2f}') + '</td></tr>' for p in b['parts'])
    near = [x for x in B if x is not b and x['use'][0] == b['use'][0]]
    near.sort(key=lambda x: (x['make'] != b['make'], not x['ok'], abs((x['lo'] or 999) - (b['lo'] or 999))))
    body = f'''<div class="stage">{win(esc(name), f"""<div class="pic"><img src="../../img/{b['id']}.jpg" alt="{esc(name)}, {ART(k)} {esc(k)} by {esc(by)}" width="1000" height="688"><span class="stamp">Photo: {esc(shot)}</span></div>{credit}""")}
{win('About this deck', f"""<div class="in"><h1>{esc(name)}</h1><p class="kind">{ART(k).capitalize()} {esc(k)} by {esc(by)}</p><p>{esc(b['line'])}</p>{table}<ul class="why">{''.join(f'<li>{esc(g)}</li>' for g in b['good'])}</ul><div class="warn"><b>Know before you buy:</b> {esc(b['check'])}</div></div>""")}</div>
<div class="below">{win('Parts list', f"""<div class="in"><h2>{esc(name)} parts list</h2><table class="partlist"><thead><tr><th scope="col">Part</th><th scope="col" class="p">Price</th></tr></thead><tbody>{parts}</tbody></table><p class="fine">US dollars. Gathered December 24 to 26, 2026. Some prices are estimates, so check before you buy.</p><p><a class="btn" href="../../#{b['id']}">Tick off the parts you have</a></p></div>""")}
<div class="side">{bread('../../')}{win('Not sure?', '<div class="in"><h2 class="small">Is this the one for you?</h2><p>Answer a few questions and see every deck that fits.</p><p><a class="btn" href="../../#questions">Find my deck</a></p></div>')}</div></div>
<section class="more"><h2>More decks like this</h2><div>{''.join(card(x, '../../') for x in near[:3])}</div></section>'''
    title = f'{name}: {k}, parts list and cost' if k.lower() not in name.lower() else f'{name}: parts list and cost'
    cost = plain(b['cost'])
    desc = f"{plain(b['line'])} See the parts list, the cost ({cost}), and what to know before you {'buy' if b['make'] == 'ready' else 'build'} the {name} by {by}."
    page(url, title + ' | First Deck', desc, body, [
        {'@type': 'WebPage', 'name': title, 'url': SITE + url, 'description': desc, 'dateModified': UPDATED, 'inLanguage': 'en',
         'primaryImageOfPage': {'@type': 'ImageObject', 'url': f"{SITE}img/{b['id']}.jpg", 'creditText': plain(shot)},
         'isPartOf': {'@type': 'WebSite', 'name': 'First Deck', 'url': SITE},
         'about': {'@type': 'Thing', 'name': name, 'url': b['url']}, 'citation': b['url']},
        crumbs([('First Deck', SITE), ('All decks', SITE + 'decks/'), (name, SITE + url)])], f"img/{b['id']}.jpg")
    return url


def all_decks():
    az = lambda b: re.sub('^The ', '', plain(b['name'])).lower()
    out, order = [], []
    for u, t in GROUPS:
        L = sorted((b for b in B if b['use'][0] == u), key=az)
        order += L
        out.append(f'<section class="more" id="{u}"><h2>{t}</h2><div>{"".join(card(b, "../") for b in L)}</div></section>')
    assert len(order) == len(B)
    n = sum(1 for b in B if b['make'] != 'ready')
    title = f'All {len(B)} cyberdecks and pocket computers, with parts lists'
    desc = f'{len(B)} cyberdecks, writerDecks, pocket synths, radio gadgets and off-grid messengers for beginners. Each has a photo, a cost, a parts list and a link to its maker.'
    jump = ''.join(f'<a class="btn" href="#{u}">{t}</a>' for u, t in GROUPS)
    body = f'''<section class="top"><h1>All {len(B)} decks</h1><p>A cyberdeck, or deck, is a small computer you build yourself. {n} of these are builds or kits, and {len(B) - n} arrive ready to use. Every one has a parts list and a link to its maker.</p><p>Not sure? <a href="../#questions">Answer a few questions</a> and we will find the ones that fit you.</p><div class="chips">{jump}</div></section>{"".join(out)}'''
    page('decks/', title + ' | First Deck', desc, body, [
        {'@type': 'CollectionPage', 'name': title, 'url': SITE + 'decks/', 'description': desc, 'dateModified': UPDATED,
         'isPartOf': {'@type': 'WebSite', 'name': 'First Deck', 'url': SITE},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(B), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': plain(b['name']), 'url': f"{SITE}decks/{SLUG[b['id']]}/"}
             for i, b in enumerate(order)]}},
        crumbs([('First Deck', SITE), ('All decks', SITE + 'decks/')])])


def shared():
    css = re.search(r'<style>(.*?)</style>', src, re.S)[1]
    (ROOT / 'site.css').write_text(css.strip() + '''
/* plain pages: the same look, with links where the finder has buttons */
.task a,.task .brand{font-family:"Tektur",sans-serif;font-weight:500!important;color:#c9f3ff;padding:8px 10px;min-height:44px;display:inline-flex;align-items:center;text-decoration:underline;text-decoration-style:dashed;text-decoration-thickness:1px;text-underline-offset:6px}
.task a.brand{font-size:27px;color:#2af0f0;text-decoration:none}.task a:hover{color:#ffd628}
.task a:focus-visible,.top a:focus-visible,footer a:focus-visible{outline-color:#ffd628}
.top a:not(.btn){color:#2af0f0}
.top{text-align:center;color:#f3e7c4}.top p{max-width:640px;margin:12px auto}
.kind{font-weight:600}.in h1{font-size:clamp(34px,4.4vw,54px)}
.btn{display:inline-block;border:2px dashed var(--ink);background:#f3ecdb;color:var(--ink);padding:10px 20px;min-height:44px;text-decoration:none;font-weight:600}.btn:hover{background:#ffd60a}
table{border-collapse:collapse;width:100%;margin:14px 0}th,td{text-align:left;vertical-align:top;padding:9px 8px;border-top:2px dashed #b9ab88}thead th{border-top:0}.facts th{white-space:nowrap;padding-left:0}
.partlist small{display:block;color:var(--soft);font-size:14px}.partlist .p{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}.fine{font-size:15px;color:var(--soft)}
.side{display:grid;gap:22px}.thanks{max-width:460px;margin:0 auto 34px}.more{scroll-margin-top:20px}a.pic{display:block}.more h3 a{color:var(--ink)}
.task a{white-space:nowrap}@media(max-width:820px){.task a.brand{font-size:23px}.task a{padding:8px 6px}}@media(max-width:360px){.task{gap:0;padding:8px 8px 0}.task a{font-size:15px;padding:8px 5px}.task a.brand{font-size:20px}}@media(max-width:600px){.facts th{white-space:normal}}
.sign{max-width:640px;margin:10px auto 34px;padding:0 16px;text-align:center;color:#f3e7c4;font-size:clamp(20px,2.2vw,25px);line-height:1.45;font-weight:600}
.guide{max-width:860px;margin:0 auto 34px}.more+.guide{margin-top:44px}.guide .in{font-size:19px;line-height:1.6}.guide h2{font-size:clamp(23px,2.6vw,30px);margin:34px 0 8px}.guide h2.small{font-size:20px}.guide li{margin:7px 0}.guide .lead{font-size:clamp(20px,2.2vw,24px);line-height:1.45;font-weight:600}.guide table{font-size:17px;line-height:1.4}.guide .in a:not(.btn){color:#0f4f7d}
.more .note{text-align:center;color:#f3e7c4;margin:-6px 0 14px}.toc{list-style:none;padding:0}.toc li{margin:16px 0;font-size:20px}.toc small{display:block;font-size:16px;color:var(--soft);line-height:1.4}
@media(max-width:600px){.guide .in{font-size:17.5px}.guide thead{display:none}.guide tr{display:block;border-top:2px dashed #b9ab88;padding:8px 0}.guide td{display:block;border:0;padding:2px 0}.guide td:first-child{font-weight:600}.guide td:not(:first-child)::before{content:attr(data-h) ": ";color:var(--soft)}}
.sign a{color:#2af0f0;white-space:nowrap}
@media(max-width:480px){.task a:nth-child(4){display:none}}
''')
    get = lambda n: re.search(rf'^const {n}=.*?(?=^(?:const|addEventListener|let|function|//) ?)', src, re.S | re.M)[0]
    canopy = get('canopy').replace("'.task button,.task a,.task .brand,.task span'", "'.task a'")
    assert '.task a' in canopy
    glow = re.search(r'^const glow=.*?^return go\}\)\(\);\n', src, re.S | re.M)[0]
    # the homepage's bottom border, as plain characters: glow() colors it like the top one
    art = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'^<pre class="dawn" .*?</pre>', src, re.S | re.M)[0]))
    floor = "const floor=document.createElement('pre');floor.className='dawn';floor.setAttribute('aria-hidden','true');floor.textContent=" + json.dumps(art) + ";document.body.append(floor);\n"
    (ROOT / 'site.js').write_text(get('typeFrame') + glow + canopy + floor + '''addEventListener('resize',canopy);document.fonts.ready.then(canopy);canopy();
const frames=new ResizeObserver(l=>l.forEach(o=>typeFrame(o.target)));document.querySelectorAll('.win').forEach(w=>{typeFrame(w);frames.observe(w)});
''')


def front():
    """The finder needs JavaScript. Without it, show what the site is and link every deck."""
    L = ''.join(f'<li><a href="{SITE}decks/{SLUG[b["id"]]}/">{esc(b["name"])}</a>, {ART(kind(b))} {esc(kind(b))} by {esc(b["by"])}. {esc(b["line"])} {esc(b["cost"])}.</li>' for b in B)
    say = re.search(r'<div class="say">(.*?)</div>', src, re.S)[1]
    ns = (f'<!--pages--><noscript><section class="win"><div class="in"><h1>Find your first cyberdeck</h1>{say}'
          f'<p>The questions need JavaScript. Without it, you can still <a href="{SITE}decks/">see all {len(B)} decks with photos</a> or <a href="{SITE}guides/">read the guides</a>:</p><ul>{L}</ul></div></section></noscript><!--/pages-->')
    s = re.sub(r'<!--pages-->.*?<!--/pages-->', lambda m: ns, src, flags=re.S)
    assert '<!--pages--><noscript>' in s, 'index.html has lost its <!--pages--> markers'
    (ROOT / 'index.html').write_text(s)


def for_ai():
    """llms.txt: a short plain-text guide for AI tools. Counts and the guide list come from the pages."""
    n = {m: sum(b['make'] == m for b in B) for m in ('build', 'ready', 'either')}
    L = ''
    for u in guide_urls[1:]:
        s = (ROOT / u / 'index.html').read_text()
        t = html.unescape(re.search('<title>(.*?)</title>', s)[1]).split(' | ')[0]
        L += f'- [{t}]({SITE}{u})\n'
    (ROOT / 'llms.txt').write_text(f'''# First Deck

> Find your first cyberdeck: answer a few questions, see the decks that fit, and get the parts list.

A cyberdeck, or deck, is a small computer you build yourself. First Deck helps beginners choose a first one they can finish. It is free, and an early draft, shared for opinions.

## How it works

It asks what you want the deck for, whether you want to build it, what you can spend, what parts you already have and whether you would solder. Then it suggests decks that suit you, each with what it costs and what you need.

There are {len(B)} decks: {n['build']} to build, {n['ready']} that come ready to use, and {n['either']} with little or nothing to put together. Uses: {join([USE[k] for k, _ in GROUPS], ', and').replace(' , and', ', and')}.

## Good to know

- Prices were gathered December 24 to 26, 2026, and some are estimates. Check before you buy.
- Every deck and photo belongs to its creator. Each deck page names the maker and links to the source. Please credit them, not First Deck.

## Pages

- [Find your deck]({SITE}): the questions.
- [All {len(B)} decks]({SITE}decks/): every deck, each with its own page.
- [Guides]({SITE}guides/): the guides below, in one place.
- [Site map]({SITE}sitemap.xml)

## Guides

{L}
## Who made it

[Oh Come On Dot Org](https://ohcomeon.org/), the website of Schlomo Rabinowitz in Portland, Oregon. To add a deck or fix a mistake, [tell us on GitHub](https://github.com/schlomorabinowitz/first-deck/issues/new/choose).
''')


shutil.rmtree(ROOT / 'decks', ignore_errors=True)
shared()
shutil.rmtree(ROOT / 'guides', ignore_errors=True)
urls = [deck(b) for b in B]
all_decks()
sys.dont_write_bytecode = True
import guides
guide_urls = guides.build()
front()
for_ai()
# pages ask for the shared files by content, so a change is never hidden by a browser's saved copy
VER = {f: hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8] for f in ('site.js', 'site.css', 'stats.js')}
for page in [*(ROOT / 'decks').rglob('index.html'), *(ROOT / 'guides').rglob('index.html')]:
    page.write_text(re.sub(r'(?<=/)(site\.(?:js|css)|stats\.js)"', lambda m: f'{m[1]}?v={VER[m[1]]}"', page.read_text()))
home = ROOT / 'index.html'
home.write_text(re.sub(r'stats\.js\?v=\w+', f"stats.js?v={VER['stats.js']}", home.read_text()))
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in ['', 'decks/'] + guide_urls + urls) + '</urlset>\n')
print(f'{len(urls)} deck pages, {len(guide_urls)} guide pages, 1 list, {len(urls) + len(guide_urls) + 2} addresses in the site map')
