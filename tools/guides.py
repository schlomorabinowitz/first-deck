"""The five guides, and the page that lists them. build-pages.py runs this.

Prices, names and counts come from the deck list in index.html, so they change when it does.
"""
import re
from __main__ import B, MAKE, SITE, SOLDER, SLUG, UPDATED, bread, card, crumbs, esc, ext, page, plain, src, win

FORM = re.search(r'href="(https://docs.google.com/forms/[^"]+)"', src)[1]
BY = {b['id']: b for b in B}
A = lambda i, t=None: f'<a href="../../decks/{SLUG[i]}/">{esc(t or plain(BY[i]["name"]))}</a>'
def cards(ids):
    return '<div>' + ''.join(card(BY[i], '../../') for i in ids) + '</div>'
def row(h, ids, note=''): return f'<section class="more"><h2>{h}</h2>{f"<p class=note>{note}</p>" if note else ""}{cards(ids)}</section>'
def art(name, h1, lead, body): return f'<div class="guide">{win(name, f"<div class=in><h1>{h1}</h1><p class=lead>{lead}</p>{body}</div>")}</div>'
def names(L): return '<ul class="names">' + ''.join(f'<li>{A(b["id"])}, {esc(b["cost"])}. {esc(b["line"])}</li>' for b in L) + '</ul>'
def table(ids, heads, f): return f'<table><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in heads)}</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td data-h="{h}">{c}</td>' for h, c in zip(heads, f(BY[i]))) + '</tr>' for i in ids) + '</tbody></table>'
HON = '<p class="fine">We have not built these decks ourselves. The facts come from each maker\'s own page, and the prices were gathered December 24 to 26, 2026. Check before you buy.</p>'
def src_list(L): return '<h2 class="small">Where this comes from</h2><ul>' + ''.join(f'<li>{ext(u, t)}</li>' for t, u in L) + '</ul>' + HON
sold = [b for b in B if b['solder'] == 'no']; cheap = [b for b in B if b['lo'] and b['lo'] < 100]
WIKI = ('Wikipedia: Cyberdeck', 'https://en.wikipedia.org/wiki/Cyberdeck')
CORE = ('Core Electronics: Raspberry Pi Cyberdeck, by Alexander120311', BY['sdrdeck']['url'])
EPA = ('US EPA: questions about lithium-ion batteries', 'https://www.epa.gov/recycle/frequent-questions-lithium-ion-batteries')
GUIDES = []
def guide(slug, name, title, desc, h1, lead, body, after=''): GUIDES.append((slug, name, title, desc, art(name, h1, lead, body) + after))

guide('what-is-a-cyberdeck', 'What is a cyberdeck?', 'What is a cyberdeck? A plain answer, with real examples',
 'A cyberdeck is a small computer you build yourself, for a job you picked. Here is where the word comes from, what is inside one, and six real ones.',
 'What is a cyberdeck?', 'A cyberdeck is a small computer you build yourself, for a job you picked.',
 f'''<p>Most computers are made to do everything for everyone. A cyberdeck is made to do what one person wants. It might play music, send texts with no phone service, or just give you a quiet place to write. It can live in a hard case, a fishing box or an old phone.</p>
<h2>Where the word comes from</h2><p>It is short for “cyberspace deck”, from William Gibson's 1984 novel <i>Neuromancer</i>. In the book, a deck is the machine you use to enter cyberspace. People liked the idea so much that they started building their own.</p>
<h2>What is inside one</h2><p>Nearly every deck has the same five things:</p><ul><li><b>A brain.</b> Often a Raspberry Pi, a small computer on one board. An old phone works too.</li><li><b>A screen.</b> Usually four to ten inches.</li><li><b>A way to type.</b> Often a mini wireless keyboard.</li><li><b>Power.</b> For a first deck, an ordinary USB power bank.</li><li><b>A case.</b> 3D printed, or a box you already have.</li></ul>
<h2>Is it still a cyberdeck if I bought it?</h2><p>People argue about this. The writerDeck community says a cyberdeck is, in practice, a homemade and slightly odd computer, usually with a retro future look. By that rule, a gadget you buy isn't one. We list some anyway, because they are a good way to start, and we say on each page when something is bought and not built.</p>
<h2>What is a writerDeck?</h2><p>A cyberdeck that only does writing. No web, no messages, just the page. {A('sticky')} and {A('writerx4')} are two you can make.</p>
<h2>Do I need to know how to code?</h2><p>Not to start. Many decks run free software that someone else already wrote. You may copy a command or two from a guide.</p>
<h2>How much does one cost?</h2><p>{len(cheap)} of the {len(B)} decks on this site start under $100. A build around a new Raspberry Pi usually costs $200 or more.</p>
<p><a class="btn" href="../../#questions">Find a deck that fits you</a></p>''' + src_list([WIKI, ('writerDeck.org: What is a writerDeck?', 'https://writerdeck.org/'), ('cyberdecks.org, a community for builders', 'https://cyberdecks.org/')]),
 row('Six very different decks', ['simple', 'tackle', 'writerx4', 'chris', 'sdrdeck', 'phonei4']))

guide('build-your-first-cyberdeck', 'Your first build', 'How to build your first cyberdeck, step by step',
 'Pick one job, copy a deck someone finished, and test everything on the table first. A beginner guide to building a cyberdeck, with real parts and costs.',
 'How to build your first cyberdeck', 'Pick one job, copy a deck that someone already finished, and test every part on the table before it goes in the case.',
 f'''<h2>1. Pick one job</h2><p>“A cool little computer” is hard to finish. “A thing I write on at the coffee shop” is easy to finish, because you know when it's done.</p>
<h2>2. Copy before you invent</h2><p>Your second deck can be your own design. For the first one, follow a build that has photos, a full parts list and written steps. That is how we chose the decks that pass our beginner rules.</p>
<h2>3. Check three things before you buy</h2><ul><li><b>Printing.</b> {sum(1 for b in B if b['print'])} of our {len(B)} decks need a 3D printed case. If you don't own a printer, ask a library, a makerspace or a friend first.</li><li><b>Soldering.</b> Joining wires with hot metal. You can skip it. <a href="../no-soldering/">Here are the decks with none</a>.</li><li><b>Exact parts.</b> Some cases fit one power bank or one phone and nothing else. {A('simple')} needs one certain Anker model.</li></ul>
<h2>4. Keep the power simple</h2><p>Use a sealed USB power bank. Leave loose battery cells for later, because they can catch fire if they are wired wrong. One tip from a builder: a Raspberry Pi 4 needs 3 amps and is happy with almost any USB-C supply, while a Pi 5 wants 5 amps, which many power banks can't give.</p>
<h2>5. Build it on the table first</h2><p>Plug in the brain, the screen, the keyboard and the power, with no case. Put the software on the card and turn it on. If something is broken, you want to know now, while you can still reach it.</p>
<h2>6. Put it in the case</h2><p>Go slowly and take a photo at each step, so you can undo it. Turn it on again before you close the lid, and check that no cable is pinched.</p>
<h2>7. Use it for a week</h2><p>You will find out what bugs you. That list is the plan for your second deck.</p>
<h2>What it costs</h2>{table(['simple','pelican','sdrdeck','tackle'], ['Deck', 'Cost', 'What to know'], lambda b: (A(b['id']), esc(b['cost']), esc(b['check'])))}
<p>The Raspberry Pi is often the biggest cost. An 8GB Pi 4 was $165 when we checked, and smaller ones cost less.</p>
<p><a class="btn" href="../../#questions">Find a deck to copy</a></p>''' + src_list([('SimpleDeck by pgattic, build steps', BY['simple']['url']), CORE, ('The Pelican Deck by cubzzy, written tutorial', BY['pelican']['url'])]),
 row('Good first builds', ['simple', 'tackle', 'madhias'], 'All three pass our beginner rules.'))

ub = [b for b in cheap if b['ok'] and b['make'] != 'ready' and b['id'] not in ('rayhunter',)]
guide('cyberdecks-under-100', 'Under $100', 'Cyberdecks under $100: what you really get',
 f'{len(cheap)} decks and pocket computers that start under $100, with what is not included. Builds, ready-made gadgets, and the extras to budget for.',
 'Cyberdecks under $100', f'You can get a real one. {len(cheap)} of our {len(B)} decks start under $100, and the cheapest good ones use a board or a phone in place of a Raspberry Pi.',
 f'''<h2>Read the price twice</h2><p>“Starts at” leaves things out. Before you buy, add up:</p><ul><li><b>A screen or keyboard.</b> {A('pi400')} is {esc(BY['pi400']['cost'])}. {A('etyper')} is {esc(BY['etyper']['cost'])}.</li><li><b>Printing.</b> Some libraries do it cheaply. The ones in Portsmouth, New Hampshire and Fitchburg, Massachusetts charge 10 and 5 cents a gram. Ask yours what it charges and how big it can print. If you use an online print shop, get a quote first.</li><li><b>Small things.</b> A memory card is about $20 in our parts lists. You may also need a USB cable, and shipping is extra.</li></ul>
<h2>If you want to build</h2><p>These all start under $100 and pass our beginner rules.</p>{table([b['id'] for b in sorted(ub, key=lambda b: b['lo'])], ['Deck', 'Cost', 'Soldering', '3D printing'], lambda b: (A(b['id']), esc(b['cost']), SOLDER[b['solder']], 'Yes' if b['print'] else 'No'))}
<h2>If you want it ready to use</h2><p>These are bought, not built. They are a fine way to find out what you like.</p><ul><li><b>To tinker:</b> {A('adv')}, $30. A whole computer the size of a credit card.</li><li><b>To text off the grid:</b> {A('wio')}, $44, or {A('tdeck')}, $77 with a keyboard. Get two, because you need someone to text.</li><li><b>To write:</b> {A('neo')}, {esc(BY['neo']['cost'])}.</li><li><b>To make music:</b> {A('po12')}, $44.</li><li><b>To explore radio:</b> {A('ats')}, {esc(BY['ats']['cost'])}.</li></ul>
<h2>What $100 won't get you</h2><p>A new Raspberry Pi with a screen, a keyboard and a battery. The 8GB Pi 4 alone was $165 when we checked. If you already own a Pi, tell us in the questions and we take it off your price.</p>
<p><a class="btn" href="../../#questions">Find one in your budget</a></p>''' + src_list([('Every price links to its source on the deck\'s own page', SITE + 'decks/'), ('Portsmouth Public Library: 3D printing prices', 'https://www.portsmouthnh.gov/node/7146'), ('Fitchburg Public Library: 3D printing prices', 'https://fitchburgma.gov/1127/3D-Printing')]),
 row('Three to look at first', ['adv', 'tackle', 'phonei4']))

nb = [b for b in sold if b['make'] != 'ready']
assert all(b['solder'] == 'no' for b in nb)
guide('no-soldering', 'No soldering', 'Cyberdecks you can build with no soldering',
 f'{len(nb)} decks and kits you can put together with no soldering iron, plus {len(sold) - len(nb)} that arrive ready to use. Checked against each maker\'s page.',
 'Cyberdecks with no soldering', f'You don\'t need a soldering iron to make a deck. {len(nb)} of ours snap, screw or plug together, and {len(sold) - len(nb)} more arrive ready to use.',
 f'''<h2>What makes a deck solder-free</h2><p>The parts already have plugs. A Raspberry Pi has sockets for the screen, the keyboard and the power, so you connect cables and tighten screws. If you buy a small Pi Zero, get the one with the pins already on. The shop will say “with header” or “pre-soldered header”. Some add an H to the name, like the Pi Zero WH.</p>
<h2>The {len(nb)} you put together</h2>{table([b['id'] for b in sorted(nb, key=lambda b: b['lo'] or 999)], ['Deck', 'Cost', 'Building', '3D printing'], lambda b: (A(b['id']), esc(b['cost']), MAKE[b['make']], 'Yes' if b['print'] else 'No'))}
<h2>Watch for these words</h2><ul><li><b>“Heat-set inserts”</b> are small metal nuts pushed into plastic with a hot soldering iron. It is easy, but you need the iron. {A('bumble')} uses six.</li><li><b>“Headers not included”</b> means you solder the pins on.</li><li><b>“Some assembly”</b> can mean anything. Look for photos of each step.</li></ul>
<h2>The ones we left out</h2><p>{sum(1 for b in B if b['solder'] in ('quiet', 'unk'))} of our decks don't say if you need to solder. You may not, but we only list a deck here when we could confirm it.</p>
<p><a class="btn" href="../../#questions">Find a no-solder deck</a></p>''' + src_list([('SimpleDeck by pgattic', BY['simple']['url']), ('Bumble Berry Pi, assembly steps', BY['bumble']['url']), ('Raspberry Pi: the Pi Zero WH, with the pins already on', 'https://magazine.raspberrypi.com/articles/new-pi-zero-wh-launched'), ('Adafruit: Pi Zero 2 W with header', 'https://www.adafruit.com/product/6008')]),
 row('Three no-solder builds', ['simple', 'madhias', 'pigo']))

guide('old-phone-cyberdeck', 'From an old phone', 'How to turn an old phone into a cyberdeck',
 'An old Android phone already has a screen, a battery and a brain. Add a keyboard and a case and you have a cyberdeck. Six real builds and what to check first.',
 'Make a cyberdeck from an old phone', 'An old phone is most of a cyberdeck already. It has the screen, the brain and the battery. You add a keyboard and something to hold it.',
 f'''<h2>Check the phone first</h2><ul><li><b>Look at the battery.</b> If the back is bulging or the screen is lifting, stop. A swollen battery is damaged and can catch fire. Don't charge it. The EPA says to ask the maker, the shop or your local hazardous waste program what to do.</li><li><b>Wipe it.</b> Save your photos, sign out of your accounts, then do a factory reset.</li><li><b>Plug in a USB keyboard,</b> or pair a wireless one. If you can type a note, the hard part is done.</li></ul>
<h2>The easiest one uses any phone</h2><p>{A('tackle')} is a phone and a keyboard in a fishing box, with no 3D printing. You do cut the box a little.</p>
<h2>Cases made for one phone</h2><p>A printed case fits one model. Find yours here, or buy that phone used.</p>{table(['pixel3a','field','phonei4','pixel6a','a35','yellow'], ['Deck', 'Fits', 'Cost', 'Good first build?'], lambda b: (A(b['id']), {'pixel3a':'Google Pixel 3a','field':'TCL K33 5G','phonei4':'Phones with a belt-clip case, like the Pixel 8 Pro','pixel6a':'Google Pixel 6a','a35':'Samsung Galaxy A35','yellow':'Huawei P9'}[b['id']], esc(b['cost']), 'Yes' if b['ok'] else 'Harder'))}
<h2>What to put on it</h2><p>All of these are free:</p><ul><li>{ext('https://termux.dev/en/', 'Termux')} gives an Android phone a Linux command line. You don't have to unlock or hack the phone.</li><li>{ext('https://kiwix.org/en/', 'Kiwix')} keeps Wikipedia on the phone, so you can read it with no signal.</li><li>{ext('https://organicmaps.app/', 'Organic Maps')} has maps that work offline.</li></ul>
<p>If you want to replace Android completely, look at {ext('https://postmarketos.org/', 'Nura')}, which used to be called postmarketOS. It only works on some phones, so check its list first. This is not a beginner step.</p>
<h2>What about an iPhone?</h2><p>A Bluetooth keyboard works with it, and Kiwix and Organic Maps are both free in the App Store. Termux is an Android app, and the printed cases above were made for Android phones.</p>
<p><a class="btn" href="../../decks/">See every deck</a></p>''' + src_list([EPA, ('Phone-i4 by n0xa, photos of every step', BY['phonei4']['url']), ('Termux', 'https://termux.dev/en/'), ('Kiwix', 'https://kiwix.org/en/'), ('Organic Maps', 'https://organicmaps.app/'), ('Nura, formerly postmarketOS', 'https://postmarketos.org/'), ('Apple: pair a Bluetooth keyboard with an iPhone', 'https://support.apple.com/guide/iphone/pair-magic-keyboard-iph4288319c0/ios'), ('Kiwix in the App Store', 'https://apps.apple.com/us/app/kiwix/id997079563'), ('Organic Maps in the App Store', 'https://apps.apple.com/us/app/organic-maps-offline-map/id1567437057')]),
 row('Phone decks to copy', ['tackle', 'pixel3a', 'phonei4']))

# Schlomo's own words
SIGN = f'<p class="sign">{ext(FORM, "Send us pics")} of what you build. Can\'t wait to enjoy the apocalypse with you! <span role="img" aria-label="love">❤️</span> Schlomo</p>'


def build():
    urls = ['guides/']
    for s, n, t, d, b in GUIDES:
        u = f'guides/{s}/'
        rest = ''.join(f'<li><a href="../{x[0]}/">{x[2]}</a></li>' for x in GUIDES if x[0] != s)
        page(u, t + ' | First Deck', d, b + f'<div class="guide">{win("More guides", f"<div class=in><ul>{rest}</ul></div>")}</div><div class="thanks">{bread("../../")}</div>' + SIGN, [
            {'@type': 'Article', 'headline': t, 'description': d, 'url': SITE + u, 'mainEntityOfPage': SITE + u, 'inLanguage': 'en',
             'datePublished': '2026-12-26', 'dateModified': UPDATED, 'author': {'@type': 'Organization', 'name': 'First Deck', 'url': SITE},
             'isPartOf': {'@type': 'WebSite', 'name': 'First Deck', 'url': SITE}},
            crumbs([('First Deck', SITE), ('Guides', SITE + 'guides/'), (n, SITE + u)])])
        urls.append(u)
    title, desc = 'Cyberdeck guides for beginners', 'Five short guides: what a cyberdeck is, how to build your first one, decks under $100, decks with no soldering, and decks made from an old phone.'
    toc = '<ul class="toc">' + ''.join(f'<li><a href="{s}/">{t}</a><small>{esc(d)}</small></li>' for s, n, t, d, b in GUIDES) + '</ul>'
    page('guides/', title + ' | First Deck', desc, art('Guides', title, 'New to this? Start at the top.', toc) + f'<div class="thanks">{bread("../")}</div>', [
        {'@type': 'CollectionPage', 'name': title, 'url': SITE + 'guides/', 'description': desc, 'dateModified': UPDATED,
         'isPartOf': {'@type': 'WebSite', 'name': 'First Deck', 'url': SITE}},
        crumbs([('First Deck', SITE), ('Guides', SITE + 'guides/')])])
    return urls
