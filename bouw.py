#!/usr/bin/env python3
"""Maakt de Duitse en Engelse pagina, de themapagina's, doorstuurpagina's en sitemap.
Bron: index.html (Nederlands + vertalingen) en themas.json. Draai dit na elke wijziging: python3 bouw.py"""
import json, re, os, html
import juridisch as J
B = 'https://www.studiorobi.nl'
L = ('nl', 'de', 'en')
LT = lambda x: [l for l in L if l in x]  # een thema mag ook maar in één taal bestaan
s = open('index.html', encoding='utf8').read()
i = s.index('const T = ') + 10
T, _n = json.JSONDecoder().raw_decode(s[i:])
P = json.loads(re.search(r'const PATHS = (\{.*?\}\});', s).group(1))
TH = json.load(open('themas.json', encoding='utf8'))
VER = re.search(r'const VERSIE = "(\d*)"', s).group(1)
t = lambda l, k: k if l == 'nl' else T[l].get(k, k)
e = lambda x: html.escape(x, quote=True)
pre = {'nl': '/', 'de': '/de/', 'en': '/en/'}
SHOWS = {}
blok = s[s.index('const SHOWS = ['):]; blok = blok[:blok.index('\n  ];')]
for m in re.finditer(r'\{ id: "([^"]+)"(.*?)" \}', blok, re.S):
    r = m.group(2) + '"'; f = lambda k: re.search(r'\b' + k + r': "([^"]*)"', r).group(1)
    SHOWS[m.group(1)] = dict(t=f('t'), d=f('d'), img=f('img'), x=f('x'), solo='solo: true' in r)
assert len(SHOWS) == 16, len(SHOWS)

HOME = {
 'nl': ('Kindershow boeken? Robi en De Ridder | Studio Robi Entertainment', 'Kindershow boeken? Robi en De Ridder brengen poppenspel, muziek en slapstick naar school, camping, festival of kinderfeest. In NL, België en Duitsland. Vraag vrijblijvend aan.'),
 'de': ('Robi und der Ritter: Kindershows in ganz NRW | Studio Robi', 'Kindershow buchen? Robi und der Ritter bringen Puppenspiel, Musik und Slapstick in Kita, Schule, auf Campingplatz und Stadtfest. In ganz NRW, auf Deutsch. Jetzt anfragen.'),
 'en': ('Book a kids’ show: Robi and The Knight | Studio Robi Entertainment', 'Looking for a kids’ show? Robi and The Knight bring puppetry, music and slapstick to schools, campsites, festivals and parties, in English, Dutch or German. Ask for a quote.')}
OG = {'nl': 'nl_NL', 'de': 'de_DE', 'en': 'en_GB'}
W = {
 'nl': dict(per='Shows per gelegenheid', cta='Vraag vrijblijvend aan', alle='Bekijk alle shows', kies='Deze shows passen hierbij', vraag='Deze show aanvragen', hoe='Zo werkt boeken', prak='Praktisch', faq='Veelgestelde vragen', ook='Ook leuk', home='Home', act='2 acteurs', bel='Bel of app',
   stap=['Vul het aanvraagformulier in met datum, plaats en soort feest.', 'Je krijgt een persoonlijk voorstel van Luuk of Niek.', 'Wij komen op tijd, bouwen op en spelen. Jij geniet mee.'],
   pr=['Binnen en buiten op te bouwen, met eigen decor', 'Eén stopcontact is genoeg', 'Geluidsinstallatie: € 59 per dag, bij een kinderdisco inbegrepen', 'Te boeken in Nederland, België en Duitsland', 'Shows in het Nederlands, Duits en Engels'],
   podium=['Hebben jullie een podium nodig?', 'Nee. We spelen op een podium of gewoon gelijkvloers. Een eigen podium nemen we niet mee, wel ons eigen decor.'], vaker=['Kunnen jullie vaker op een dag spelen?', 'Ja, tot vijf shows op één dag. Kies het aantal in het aanvraagformulier en zet erbij welke tijden je wilt.'], prijs=['Wat kost een kindershow?', 'De prijs hangt af van de show, de duur, de datum en de plaats. Je krijgt een vrijblijvend voorstel op maat.'], score='Organisatoren geven ons gemiddeld een 9,6 (30 recensies)', rec='Lees de recensies'),
 'de': dict(per='Shows nach Anlass', cta='Unverbindlich anfragen', alle='Alle Shows ansehen', kies='Diese Shows passen dazu', vraag='Diese Show anfragen', hoe='So einfach buchen Sie', prak='Praktisches', faq='Häufige Fragen', ook='Das könnte auch passen', home='Startseite', act='2 Darsteller', bel='Anrufen oder WhatsApp',
   stap=['Füllen Sie das Anfrageformular mit Datum, Ort und Anlass aus.', 'Sie erhalten ein persönliches Angebot von Luuk oder Niek.', 'Wir kommen pünktlich, bauen auf und spielen. Sie genießen mit.'],
   pr=['Drinnen und draußen aufbaubar, mit eigener Kulisse', 'Eine Steckdose genügt', 'Tonanlage: 59 € pro Tag, bei einer Kinderdisco inklusive', 'Buchbar in ganz NRW, auf Anfrage auch weiter, sowie in den Niederlanden und Belgien', 'Shows auf Deutsch, Niederländisch und Englisch'],
   podium=['Brauchen Sie eine Bühne?', 'Nein. Wir spielen auf einer Bühne oder ebenerdig. Eine eigene Bühne bringen wir nicht mit, aber unsere eigene Kulisse.'], vaker=['Können Sie an einem Tag mehrmals spielen?', 'Ja, bis zu fünf Shows an einem Tag. Wählen Sie die Anzahl im Anfrageformular und schreiben Sie Ihre Wunschzeiten dazu.'], prijs=['Was kostet eine Kindershow?', 'Der Preis hängt von Show, Dauer, Datum und Ort ab. Sie erhalten ein unverbindliches, persönliches Angebot.'], score='Veranstalter geben uns im Schnitt 9,6 von 10 (30 Bewertungen)', rec='Bewertungen lesen'),
 'en': dict(per='Shows by occasion', cta='Request a quote', alle='See all shows', kies='Shows that fit', vraag='Request this show', hoe='How booking works', prak='Good to know', faq='Frequently asked questions', ook='You may also like', home='Home', act='2 performers', bel='Call or WhatsApp',
   stap=['Fill in the request form with your date, location and type of event.', 'You get a personal proposal from Luuk or Niek.', 'We arrive on time, set up and perform. You enjoy the show.'],
   pr=['Works indoors and outdoors, with our own set', 'One power socket is enough', 'Sound system: € 59 per day, included with a kids’ disco', 'Available in the Netherlands, Belgium and Germany', 'Shows in English, Dutch and German'],
   podium=['Do you need a stage?', 'No. We perform on a stage or at floor level. We don’t bring a stage, but we do bring our own set.'], vaker=['Can you perform more than once a day?', 'Yes, up to five shows in one day. Pick the number in the request form and add the times you would like.'], prijs=['How much does a kids’ show cost?', 'It depends on the show, length, date and location. You get a personal quote with no obligation.'], score='Organisers rate us 9.6 out of 10 on average (30 reviews)', rec='Read the reviews')}

def schrijf(pad, inhoud):
    if os.path.dirname(pad): os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf8').write(inhoud)
def tussen(d, naam, inhoud):
    a, z = f'<!--{naam}-->', f'<!--/{naam}-->'
    assert d.count(a) == 1 and d.count(z) == 1, naam
    return d[:d.index(a) + len(a)] + inhoud + d[d.index(z):]
def alts(urls):
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="{B}{u}">\n' for l, u in urls.items()) + f'<link rel="alternate" hreflang="x-default" href="{B}{urls.get("nl") or list(urls.values())[0]}">\n'
BEDRIJF = {"@context": "https://schema.org", "@type": "EntertainmentBusiness", "@id": B + "/#studio", "name": "Studio Robi Entertainment", "url": B + "/", "image": B + "/img/delen-robi.jpg", "logo": B + "/img/apple-touch-icon.png",
  "telephone": "+31631973198", "email": "entertainment@studiorobi.nl", "address": {"@type": "PostalAddress", "streetAddress": "Ambachtsweg 17", "postalCode": "6581 AX", "addressLocality": "Malden", "addressRegion": "Gelderland", "addressCountry": "NL"},
  "areaServed": [{"@type": "Country", "name": n} for n in ("Nederland", "België", "Deutschland")] + [{"@type": "State", "name": "Nordrhein-Westfalen"}], "knowsLanguage": ["nl", "de", "en"],
  "sameAs": ["https://www.instagram.com/studio_robi/", "https://www.facebook.com/robienpico", "https://www.youtube.com/@StudioRobi", "https://www.tiktok.com/@studiorobi", "https://www.instagram.com/studiorobi_deutsch/", "https://www.youtube.com/@StudioRobiDeutsch"]}
ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
homes = dict(pre)
def seo(l): return '\n<link rel="canonical" href="' + B + pre[l] + '">\n' + alts(homes) + ld(BEDRIJF)
def kaarten(l):
    return ''.join(f'<article class="show"><h3>{e(t(l, x["t"]))}</h3><p>{e(t(l, x["x"]))}</p></article>' for x in SHOWS.values())
def themalinks(l):
    return '\n    <nav class="foot-themes" aria-label="' + W[l]['per'] + '"><b>' + W[l]['per'] + '</b>' + ''.join(f'<a href="{B}{pre[l]}{x[l]["pad"]}/">{e(x[l]["link"])}</a>' for x in TH if l in x) + '</nav>\n    '

def home(l):
    ti, de = HOME[l]
    d = tussen(tussen(tussen(s, 'SEO', seo(l)), 'SHOWS', kaarten(l)), 'THEMA', themalinks(l))
    d = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(ti)}</title>', d, count=1)
    d = re.sub(r'(<meta name="description" id="metaDesc" content=")[^"]*', lambda m: m.group(1) + e(de), d, count=1)
    d = re.sub(r'(og:title" content=")[^"]*', lambda m: m.group(1) + e(ti), d, count=1)
    d = re.sub(r'(og:description" content=")[^"]*', lambda m: m.group(1) + e(de), d, count=1)
    d = re.sub(r'(og:url" content=")[^"]*', lambda m: m.group(1) + B + pre[l], d, count=1)
    d = re.sub(r'(og:locale" content=")[^"]*', lambda m: m.group(1) + OG[l], d, count=1)
    if l == 'nl': return d
    if l == 'en': d = re.sub(r'\n[^\n]*class="niet-en".*', '', d) # het verhaal is er niet in het Engels
    k = d.index('<body'); kop, lijf = d[:k], d[k:]
    kop = kop.replace('url(fonts/', 'url(/fonts/').replace('<html lang="nl">', f'<html lang="{l}" data-taal="{l}">').replace('href="img/', 'href="/img/')
    uit, over = [], None
    for stuk in re.split(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<[^>]+>)', lijf, flags=re.S):
        if stuk.startswith(('<!--', '<script', '<style')): uit.append(stuk)
        elif stuk.startswith('<svg'): uit.append(stuk)
        elif stuk.startswith('<'):
            stuk = re.sub(r'\b(aria-label|alt|placeholder)="([^"]*)"', lambda m: f'{m.group(1)}="{e(t(l, html.unescape(m.group(2))))}"', stuk)
            uit.append(re.sub(r'\b(src|href)="img/', r'\1="/img/', stuk))
        elif stuk.strip():
            m = re.match(r'^(\s*)([\s\S]*?)(\s*)$', stuk); sl = re.sub(r'\s+', ' ', html.unescape(m.group(2)))
            uit.append(m.group(1) + html.escape(t(l, sl), quote=False) + m.group(3) if t(l, sl) != sl else stuk)
        else: uit.append(stuk)
    lijf = ''.join(uit)
    for q in J.PADEN.values(): lijf = lijf.replace(f'href="{B}/{q["nl"]}/"', f'href="{B}{pre[l]}{q[l]}/"')
    return kop + lijf

_SOC = re.findall(r'<a href="https://www\.(?:instagram|facebook|youtube|tiktok).*?</a>', re.search(r'<div class="socials">.*?</div>', s[s.index('<footer'):], re.S).group(0), re.S)
def socials(l):
    """kleine icoontjes onderaan de losse pagina's, op Duitse pagina's de Duitse kanalen"""
    uit = ''
    for a in _SOC:
        de = re.search(r' data-href-de="([^"]*)"', a).group(1); a = a.replace(f' data-href-de="{de}"', '')
        uit += re.sub(r'href="[^"]*"', f'href="{de}"', a, count=1) if l == 'de' else a
    return f'<div class="so">{uit}</div>'

PROMO = {'nl': '-SIIrqa7bqA', 'de': 'FpFjZ7TMaSY', 'en': '-SIIrqa7bqA'}
def video(x, l):
    """knop naar de promovideo; niet bij FonkelPiet en Pico, want die spelen er niet in mee"""
    if x['id'] == 'fonkelpiet': return ''
    return f'<a class="pv" href="https://www.youtube.com/shorts/{PROMO[l]}" target="_blank" rel="noopener"><i aria-hidden="true">▶</i>{e(t(l, "Bekijk Robi in actie"))}</a>'

nieuw = home('nl')
if nieuw != s: open('index.html', 'w', encoding='utf8').write(nieuw)
for l in ('de', 'en'): schrijf(l + '/index.html', home(l))

CSS = re.search(r'<style id="letters">.*?</style>', s, re.S).group(0).replace('url(fonts/', 'url(/fonts/') + '''
<style>
:root{--paper:#f2f9fe;--ink:#0e2f4a;--soft:#4a6a85;--line:#d6e9f5;--royal:#1572b6;--deep:#0b4a78;--sun:#ffc83d}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:400 1.06rem/1.65 Figtree,system-ui,sans-serif}
h1,h2,h3{font-family:"Bricolage Grotesque",system-ui,sans-serif;line-height:1.12;text-wrap:balance;margin:0}img{max-width:100%;height:auto;display:block}
a{color:var(--royal)}.w{max-width:1080px;margin:auto;padding-inline:20px}
header{background:var(--deep);color:#fff}header .w{display:flex;align-items:center;gap:16px;padding-block:12px;flex-wrap:wrap}
.br{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font:800 1.15rem/1.1 "Bricolage Grotesque",sans-serif;margin-right:auto}.br small{display:block;color:var(--sun);font:700 .66rem/1.3 Figtree,sans-serif;letter-spacing:.14em;text-transform:uppercase}
.ta a{color:#cfe6f7;text-decoration:none;font-weight:700;font-size:.85rem;padding:9px 8px}.ta a[aria-current]{color:var(--sun)}
.k{display:inline-block;background:var(--sun);color:var(--ink);font-weight:700;text-decoration:none;padding:14px 24px;border-radius:99px;box-shadow:0 4px 0 #d79a10}.k.gh{background:none;color:#fff;box-shadow:inset 0 0 0 2px #fff}
.he{background:var(--deep);color:#fff;padding:26px 0 56px}.he .w{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}.he h1{font-size:clamp(2rem,5vw,3.3rem);letter-spacing:-.03em;margin:10px 0 18px}.he p{color:#d8eaf7;margin:0 0 14px}.he img{border-radius:22px;aspect-ratio:3/2;object-fit:cover;object-position:center 30%;width:100%}
.kn{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.kr{font-size:.85rem;color:#cfe6f7}.kr a{color:inherit}.pv{display:inline-flex;align-items:center;gap:10px;color:#fff;font-weight:700;text-decoration:none}.pv:hover{text-decoration:underline}.pv i{width:44px;height:44px;border-radius:50%;background:#e8573a;display:grid;place-items:center;font-style:normal;padding-left:3px}.sc{font-size:.95rem;margin-top:20px!important}.sc a{color:var(--sun)}
section{padding:52px 0 0}h2{font-size:clamp(1.5rem,3vw,2.1rem);margin-bottom:20px}
.g{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}.c{background:#fff;border-radius:18px;overflow:hidden;border:1px solid var(--line);display:flex;flex-direction:column}.c img{aspect-ratio:3/2;object-fit:cover;object-position:center 30%;width:100%}.c div{padding:18px 20px 22px;display:flex;flex-direction:column;gap:10px;flex:1}.c h3{font-size:1.2rem}.c p{margin:0;color:var(--soft);font-size:.98rem}.c small{color:var(--royal);font-weight:700}.c a{margin-top:auto;font-weight:700;padding:6px 0}
.tw{display:grid;grid-template-columns:1fr 1fr;gap:40px}ol,ul{margin:0;padding-left:22px}li{margin-bottom:8px}
details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin-bottom:10px}summary{font-weight:700;cursor:pointer}details p{margin:10px 0 2px;color:var(--soft)}
.sl{background:var(--sun);border-radius:24px;padding:34px;margin-top:56px;display:flex;flex-wrap:wrap;gap:18px 28px;align-items:center;justify-content:space-between}.sl h2{margin:0}.sl .k{background:var(--deep);color:#fff;box-shadow:none}.sl a:not(.k){color:var(--ink);font-weight:700}
.oo{display:flex;flex-wrap:wrap;gap:10px}.oo a{background:#fff;border:1px solid var(--line);border-radius:99px;padding:9px 16px;text-decoration:none;font-weight:600}
.qt{margin:0;background:#fff;border:1px solid var(--line);border-left:6px solid var(--sun);border-radius:16px;padding:22px 26px}.qt blockquote{margin:0 0 10px;font-size:1.15rem;line-height:1.5}.qt figcaption{color:var(--soft);font-size:.92rem}
.he img.st{aspect-ratio:4/5;max-width:440px;margin-inline:auto;object-position:center}
.fo{align-items:center}.fo img{border-radius:22px;width:100%}.fo p{margin:0 0 14px;color:var(--soft)}.fo .qt{margin-top:22px}.fi{display:grid;gap:16px}.qt+.qt{margin-top:16px}
.pe{display:grid;grid-template-columns:135px 1fr;gap:32px;align-items:center}.pe img{border-radius:8px;width:135px}.pe p{margin:0 0 16px;color:var(--soft)}
.on{margin:18px 0;color:var(--soft);max-width:65ch}.c.rg div{padding-block:18px}
.vi{display:grid;gap:16px;grid-template-columns:repeat(4,1fr)}.vi a{color:var(--ink);text-decoration:none}.vi img{border-radius:16px;aspect-ratio:9/16;object-fit:cover;width:100%;margin-bottom:8px}
footer{margin-top:60px;background:var(--deep);color:#cfe6f7;padding:28px 0;font-size:.92rem}footer a{color:#fff}.so{display:flex;gap:12px;margin-bottom:18px}.so a{width:44px;height:44px;border-radius:50%;border:1px solid rgb(255 255 255/.25);display:grid;place-items:center}.so a:hover{background:var(--sun);color:var(--ink)}.so svg{width:20px;height:20px}
@media(max-width:760px){.vi{grid-template-columns:1fr 1fr}.he .w,.tw,.pe{grid-template-columns:1fr;gap:26px}.pe{gap:18px}.he{padding-bottom:40px}}
</style>'''
def jlinks(l): return ' · '.join(f'<a href="{pre[l]}{J.PADEN[q][l]}/">{J.NAAM[q][l]}</a>' for q in J.PADEN)
def thema(x, l):
    d, w = x[l], W[l]; url = pre[l] + d['pad'] + '/'; urls = {k: pre[k] + x[k]['pad'] + '/' for k in LT(x)}
    link = lambda show='': ('/?lang=nl' + ('&show=' + show if show else '') if l == 'nl' else '/' + l + '/' + ('?show=' + show if show else ''))
    faq = d['faq'] + [w['podium'], w['vaker'], w['prijs']]
    kaart = ''
    for sid in x['shows']:
        y = SHOWS[sid]
        meta = t(l, y['d']) + ('' if y['solo'] else ' · ' + w['act'])
        kaart += f'<article class="c"><img src="/img/{y["img"]}" alt="{e(t(l, y["t"]))}" width="600" height="400" loading="lazy"><div><h3>{e(t(l, y["t"]))}</h3><small>{e(meta)}</small><p>{e(t(l, y["x"]))}</p><a href="{link(sid)}#contact" rel="nofollow">{w["vraag"]} →</a></div></article>'
    extra = ''
    if 'foto' in d:
        q = d['foto']; extra += f'<section class="tw fo"><div class="fi"><img src="/img/{q["img"]}" alt="{e(q["alt"])}" width="1000" height="1000" loading="lazy">' + (f'<img src="/img/{q["img2"]}" alt="{e(q["alt2"])}" width="1100" height="733" loading="lazy">' if 'img2' in q else '') + f'</div><div><h2>{e(q["h"])}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in q['p']) + (f'<figure class="qt"><blockquote>{e(q["zegt"][0])}</blockquote><figcaption>★★★★★ {e(q["zegt"][1])}<br><a href="https://www.eventpeppers.com/de/robi-und-der-ritter-show/reviews" target="_blank" rel="noopener">{e(q["zegt"][2])}</a></figcaption></figure>' if 'zegt' in q else '') + '</div></section>'
    if 'quote' in d:
        q = d['quote']; extra += f'<section><figure class="qt"><blockquote>{"„" if l == "de" else "“"}{e(q[0])}{"“" if l == "de" else "”"}</blockquote><figcaption>★★★★★ {e(q[1])}</figcaption></figure></section>'
    if 'reactie' in d: # samengevat bericht zonder sterren: geen aanhalingstekens
        extra += '<section>' + ''.join(f'<figure class="qt"><blockquote>{e(q[0])}</blockquote><figcaption>{e(q[1])}<br>{e(q[2])}</figcaption></figure>' for q in d['reactie']) + '</section>'
    if 'pepper' in d: # eigen kopie van het eventpeppers-plaatje: zo gaan er geen gegevens van bezoekers naar eventpeppers
        q = d['pepper']; z = q['zegt']; extra += f'<section class="pe"><a href="https://www.eventpeppers.com/de/goto-profile/epp746766525/iw7" target="_blank" rel="noopener"><img src="/img/eventpeppers-robi.webp" alt="Robi und Der Ritter-Show bei eventpeppers" width="135" height="150" loading="lazy"></a><div><h2>{e(q["h"])}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in q['p']) + f'<figure class="qt"><blockquote>„{e(z[0])}“</blockquote><figcaption>★★★★★ {e(z[1])}<br><a href="https://www.eventpeppers.com/de/robi-und-der-ritter-show/reviews" target="_blank" rel="noopener">{e(z[2])}</a></figcaption></figure></div></section>'
    for blok in ('regio', 'verhalen'):
        if blok not in d: continue
        q = d[blok]; extra += f'<section><h2>{e(q["h"])}</h2><div class="g">' + ''.join(f'<article class="c rg"><div><h3>{e(a)}</h3><p>{e(z)}</p></div></article>' for a, z in q['lijst']) + f'</div><p class="on">{e(q["p"])}</p></section>'
    if 'video' in d:
        q = d['video']; extra += f'<section><h2>{e(q["h"])}</h2><p class="on" style="margin-top:0">{e(q["p"])}</p><div class="vi">' + ''.join(f'<a href="https://www.youtube.com/shorts/{a}" target="_blank" rel="noopener"><img src="/img/yt-{a}.webp" alt="" width="360" height="640" loading="lazy"><b>▶ {e(z)}</b></a>' for a, z in q['lijst']) + '</div></section>'
    kruimel = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": w['home'], "item": B + pre[l]}, {"@type": "ListItem", "position": 2, "name": d['link'], "item": B + url}]}
    dienst = {"@context": "https://schema.org", "@type": "Service", "name": d['h1'], "description": d['desc'], "url": B + url, "image": f"{B}/img/{x['img']}", "provider": {"@id": B + "/#studio", "@type": "EntertainmentBusiness", "name": "Studio Robi Entertainment", "url": B + "/", "telephone": "+31631973198"}, "areaServed": BEDRIJF['areaServed']}
    taal = ''.join(f'<a href="{urls.get(k) or ("/?lang=nl" if k == "nl" else pre[k])}" hreflang="{k}" lang="{k}"{" aria-current=page" if k == l else ""}>{k.upper()}</a>' for k in L)
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d['title'])} | Studio Robi</title>
<meta name="description" content="{e(d['desc'])}">
<link rel="canonical" href="{B}{url}">
{alts(urls)}<link rel="icon" type="image/png" href="/img/favicon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Studio Robi Entertainment">
<meta property="og:title" content="{e(d['title'])}">
<meta property="og:description" content="{e(d['desc'])}">
<meta property="og:url" content="{B}{url}">
<meta property="og:image" content="{B}/img/delen-robi.jpg">
<meta property="og:locale" content="{OG[l]}">
<meta name="twitter:card" content="summary_large_image">
{ld(kruimel)}{ld(dienst)}{CSS}
</head>
<body>
<header><div class="w"><a class="br" href="{link()}"><img src="/img/robi-logo.webp" alt="" width="46" height="32"><span>Studio Robi<small>Entertainment</small></span></a><nav class="ta" aria-label="{e(t(l, 'Taal'))}">{taal}</nav></div></header>
<main>
<div class="he"><div class="w"><div><div class="kr"><a href="{link()}">{w['home']}</a> › {e(d['link'])}</div><h1>{e(d['h1'])}</h1>{''.join(f'<p>{e(p)}</p>' for p in d['in'])}
<div class="kn"><a class="k" href="{link(x['shows'][0])}#contact" rel="nofollow">{w['cta']}</a><a class="k gh" href="{link()}#shows">{w['alle']}</a>{video(x, l)}</div><p class="sc">★★★★★ {w['score']}. <a href="{link()}#recensies">{w['rec']}</a></p></div>
<img src="/img/{x['img']}" alt="{e(d['alt']) if 'alt' in d else e(d['h1']) + ': Robi ' + e({'nl': 'en De Ridder', 'de': 'und der Ritter', 'en': 'and The Knight'}[l])}" {'width="1000" height="1250" class="st"' if x.get('staand') else 'width="1200" height="800"'} fetchpriority="high"></div></div>
<div class="w">
<section><h2>{w['kies']}</h2><div class="g">{kaart}</div></section>
{extra}<section class="tw"><div><h2>{w['hoe']}</h2><ol>{''.join(f'<li>{e(p)}</li>' for p in w['stap'])}</ol></div><div><h2>{w['prak']}</h2><ul>{''.join(f'<li>{e(p)}</li>' for p in [d.get('geluid', p) if '59' in p else p for p in w['pr']])}</ul></div></section>
<section><h2>{w['faq']}</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)}</section>
<div class="sl"><h2>{e(d.get('slot', d['h1']))}?</h2><div><a class="k" href="{link(x['shows'][0])}#contact" rel="nofollow">{w['cta']}</a><p style="margin:12px 0 0">{w['bel']}: <a href="tel:+31631973198">+31 6 31 97 31 98</a></p></div></div>
<section><h2>{w['ook']}</h2><div class="oo">{''.join(f'<a href="{pre[l]}{y[l]["pad"]}/">{e(y[l]["link"])}</a>' for y in TH if y is not x and l in y)}</div></section>
</div>
</main>
<footer><div class="w">{socials(l)}Studio Robi Entertainment · Ambachtsweg 17, 6581 AX Malden · <a href="mailto:entertainment@studiorobi.nl">entertainment@studiorobi.nl</a><br>{jlinks(l)}</div></footer>
<script src="/teller.js" defer></script>
</body>
</html>
'''
echt = set()
for x in TH:
    for l in LT(x):
        p = pre[l][1:] + x[l]['pad']; echt.add(p); schrijf(p + '/index.html', thema(x, l))

def juridisch(q, l):
    urls = {k: pre[k] + J.PADEN[q][k] + '/' for k in L}; n = J.NAAM[q][l]; thuis = '/?lang=nl' if l == 'nl' else pre[l]
    taal = ''.join(f'<a href="{urls[k]}" hreflang="{k}" lang="{k}"{" aria-current=page" if k == l else ""}>{k.upper()}</a>' for k in L)
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{n} | Studio Robi Entertainment</title>
<link rel="canonical" href="{B}{urls[l]}">
{alts(urls)}<link rel="icon" type="image/png" href="/img/favicon.png">
{CSS}
<style>.ju{{max-width:720px;overflow-wrap:break-word}}.ju h1{{font-size:clamp(1.9rem,5vw,2.8rem);margin:44px 0 0}}.ju section{{padding-top:30px}}.ju h2{{font-size:1.3rem;margin-bottom:8px}}.ju p{{margin:0 0 12px}}</style>
</head>
<body>
<header><div class="w"><a class="br" href="{thuis}"><img src="/img/robi-logo.webp" alt="" width="46" height="32"><span>Studio Robi<small>Entertainment</small></span></a><nav class="ta" aria-label="{e(t(l, 'Taal'))}">{taal}</nav></div></header>
<main class="w"><div class="ju"><h1>{n}</h1>{''.join(f'<section><h2>{e(a)}</h2>{z}</section>' for a, z in J.TEKST[q][l])}</div></main>
<footer><div class="w">{socials(l)}Studio Robi Entertainment · <a href="{thuis}">{W[l]['home']}</a> · {jlinks(l)}</div></footer>
<script src="/teller.js" defer></script>
</body>
</html>
'''
for q in J.PADEN:
    for l in L: p = pre[l][1:] + J.PADEN[q][l]; echt.add(p); schrijf(p + '/index.html', juridisch(q, l))

# verhaalpagina over Robi en Pico: Nederlands in verhaal.py, Duits in verhaal_de.py (Engels is er niet)
import verhaal, verhaal_de
VERHAAL = {'nl': verhaal, 'de': verhaal_de}
VURL = {l: pre[l] + m.PAD + '/' for l, m in VERHAAL.items()}
def verhaalpagina(l):
    V = VERHAAL[l]; u = VURL[l]; thuis = '/?lang=nl' if l == 'nl' else pre[l]; w = W[l]
    yt = 'https://www.youtube.com/@StudioRobi' + ('Deutsch' if l == 'de' else '')
    def figuur(f):
        if not f: return ''
        from PIL import Image
        br, ho = Image.open('img/' + f[0]).size
        plaat = f'<img src="/img/{f[0]}" alt="{e(f[1])}" width="{br}" height="{ho}" loading="lazy">'
        if f[5]: plaat = f'<a href="{f[5]}" target="_blank" rel="noopener">{plaat}</a>'
        return f'<figure class="ft{" kiek" if "rolfje" in f[0] else " kl" if ho > br else " mi" if "krant" in f[0] else ""}">{plaat}<figcaption>{e(f[4])}</figcaption></figure>'
    film = lambda q: f'<section><h2>{e(q[0])}</h2><p class="on" style="margin-top:0">{e(q[1])}</p><div class="fl">' + ''.join(f'<a href="https://www.youtube.com/watch?v={a}" target="_blank" rel="noopener"><img src="/img/yt-{a}.webp" alt="" width="640" height="360" loading="lazy"><b>▶ {e(n)}</b><small>{e(o)}</small></a>' for a, n, o in q[2]) + '</div></section>'
    delen = ''.join(f'<section class="{"ve" if f else "ve een"}"><div><h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps) + f'</div>{figuur(f)}</section>' for h, ps, f in V.DEEL)
    h, ps, f = V.NIEUW; nieuw = f'<section class="ve"><div><h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' if isinstance(p, str) else '<ul class="wk">' + ''.join(f'<li><b>{e(q)}</b>: {e(z)}</li>' for q, z in p) + '</ul>' for p in ps) + f'</div>{figuur(f)}</section>'
    shorts = ''
    if hasattr(V, 'SHORTS'):
        q = V.SHORTS; shorts = f'<section><h2>{e(q[0])}</h2><p class="on" style="margin-top:0">{e(q[1])}</p><div class="vi">' + ''.join(f'<a href="https://www.youtube.com/shorts/{a}" target="_blank" rel="noopener"><img src="/img/yt-{a}.webp" alt="" width="360" height="640" loading="lazy"><b>▶ {e(z)}</b></a>' for a, z in q[2]) + '</div></section>'
    kruimel = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": w['home'], "item": B + pre[l]}, {"@type": "ListItem", "position": 2, "name": V.LINK, "item": B + u}]}
    over = {"@context": "https://schema.org", "@type": "AboutPage", "name": V.TITEL, "description": V.OMS, "url": B + u, "inLanguage": l, "image": f"{B}/img/robi-en-pico-serie.webp", "about": {"@id": B + "/#studio"}}
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(V.TITEL)} | Studio Robi</title>
<meta name="description" content="{e(V.OMS)}">
<link rel="canonical" href="{B}{u}">
{alts(VURL)}<link rel="icon" type="image/png" href="/img/favicon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Studio Robi Entertainment">
<meta property="og:title" content="{e(V.TITEL)}">
<meta property="og:description" content="{e(V.OMS)}">
<meta property="og:url" content="{B}{u}">
<meta property="og:image" content="{B}/img/delen-robi.jpg">
<meta property="og:locale" content="{OG[l]}">
<meta name="twitter:card" content="summary_large_image">
{ld(kruimel)}{ld(over)}{CSS}
<style>.ve{{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}}.ve:nth-of-type(odd) .ft{{order:-1}}.een{{display:block;max-width:65ch}}.ve p{{margin:0 0 14px;color:var(--soft);max-width:60ch}}.wk{{margin:0 0 18px;color:var(--soft)}}.wk b{{color:var(--ink)}}.ft{{margin:0}}.ft img{{border-radius:22px;width:100%}}.ft figcaption{{margin-top:10px;font-size:.92rem;color:var(--soft)}}.kl,.mi{{width:100%;max-width:320px;margin-inline:auto}}.mi{{max-width:400px}}.kiek{{width:210px;margin-inline:auto;background:#fff;padding:12px 12px 14px;box-shadow:0 10px 28px rgb(14 47 74/.18);transform:rotate(-2.5deg)}}.ve .kiek img{{border-radius:3px}}.kiek figcaption{{text-align:center}}.fl{{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}}.fl a{{color:var(--ink);text-decoration:none}}.fl img{{border-radius:16px;width:100%;aspect-ratio:16/9;object-fit:cover;margin-bottom:10px}}.fl b,.fl small{{display:block}}.fl small{{color:var(--soft);font-size:.92rem}}@media(max-width:760px){{.ve{{grid-template-columns:1fr;gap:22px}}.ve:nth-of-type(odd) .ft{{order:0}}.fl{{grid-template-columns:1fr 1fr;gap:18px 14px}}.kl{{max-width:250px}}}}</style>
</head>
<body>
<header><div class="w"><a class="br" href="{thuis}"><img src="/img/robi-logo.webp" alt="" width="46" height="32"><span>Studio Robi<small>Entertainment</small></span></a><nav class="ta" aria-label="{e(t(l, 'Taal'))}">{''.join(f'<a href="{VURL.get(k, pre[k])}" hreflang="{k}" lang="{k}"{" aria-current=page" if k == l else ""}>{k.upper()}</a>' for k in L)}</nav></div></header>
<main>
<div class="he"><div class="w"><div><div class="kr"><a href="{thuis}">{w['home']}</a> › {e(V.LINK)}</div><h1>{e(V.H1)}</h1>{''.join(f'<p>{e(p)}</p>' for p in V.IN)}
<div class="kn"><a class="k" href="{yt}" target="_blank" rel="noopener">{"Auf YouTube ansehen" if l == "de" else "Kijk op YouTube"}</a><a class="k gh" href="{thuis}#shows">{w['alle']}</a></div></div>
<img src="/img/luuk-niek-2019.webp" alt="{"Luuk und Niek mit Robi und dem grünen Pico, 2019" if l == "de" else "Luuk en Niek met Robi en de groene Pico in 2019"}" width="1400" height="933" fetchpriority="high"></div></div>
<div class="w">
{delen}{film(V.SERIE) + film(V.LIED) if l == "nl" else ""}
<section class="ve"><div><h2>{e(V.NU[0])}</h2>{''.join(f'<p>{e(p)}</p>' for p in V.NU[1])}</div><figure class="ft"><img src="/img/live-podium.webp" alt="{"Robi und der Ritter bei einem Auftritt" if l == "de" else "Robi en De Ridder tijdens een optreden"}" width="1200" height="800" loading="lazy"><figcaption>{"Robi und der Ritter bei einer Show" if l == "de" else "Robi en De Ridder tijdens een show"}</figcaption></figure></section>
{nieuw}{shorts}
<div class="sl"><h2>{e(V.SLOT)}?</h2><div><a class="k" href="{thuis}#contact" rel="nofollow">{w['cta']}</a><p style="margin:12px 0 0">{w['bel']}: <a href="tel:+31631973198">+31 6 31 97 31 98</a></p></div></div>
</div>
</main>
<footer><div class="w">{socials(l)}Studio Robi Entertainment · Ambachtsweg 17, 6581 AX Malden · <a href="mailto:entertainment@studiorobi.nl">entertainment@studiorobi.nl</a><br>{jlinks(l)}</div></footer>
<script src="/teller.js" defer></script>
</body>
</html>
'''
for l in VERHAAL: echt.add(VURL[l].strip('/')); schrijf(VURL[l].strip('/') + '/index.html', verhaalpagina(l))

# doorstuurpagina's: korte links van het menu en adressen van de vorige website
def door(pad, l, doel, canon):
    if pad in echt: return
    ti, de = HOME[l]
    schrijf(pad + '/index.html', f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ti)}</title>
<link rel="canonical" href="{B}{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Studio Robi Entertainment">
<meta property="og:title" content="{e(ti)}">
<meta property="og:description" content="{e(de)}">
<meta property="og:url" content="{B}/{pad}/">
<meta property="og:image" content="{B}/img/delen-robi.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{OG[l]}">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0; url={doel}">
</head>
<body><p><a href="{doel}">Studio Robi Entertainment</a></p></body>
</html>
''')
sec = lambda l, k: ('/?lang=nl#' if l == 'nl' else f'/{l}/#') + k
for l in L:
    for k, v in P[l].items(): door(pre[l][1:] + v, l, sec(l, k), pre[l])
OUD = {'liveshows': 'shows', 'mitmachshow': 'shows', 'kindershow--jaarrond': 'shows', 'media': 'filmpjes', 'galerij': 'filmpjes', 'overons': 'over', 'geschiedenis': 'over'}
for p, l in (('geschiedenis', 'nl'), ('de/geschiedenis', 'de'), ('de/geschichte', 'de')): door(p, l, VURL[l], VURL[l]); echt.add(p) # oude adressen gaan naar het verhaal
for k, v in OUD.items():
    for l in ('nl', 'de'): door(pre[l][1:] + k, l, sec(l, v), pre[l])
for k, v in {'geschichte': 'over', 'filmpjes': 'filmpjes', 'recensies': 'recensies', 'over-ons': 'over', 'robi-feliciteert': 'robi-feliciteert', 'agenda': 'agenda', 'contact': 'contact'}.items(): door('de/' + k, 'de', sec('de', v), '/de/')
door('english-kids-shows-in-the-netherlands--belgium-and-germany', 'en', '/en/', '/en/')
OT = {'sommershow': 'zomer', 'pasen/voorjaar': 'pasen', 'kerst-/-winter': 'kerst', 'de-kinderdisco-voor-ieder-feest': 'disco', 'zomershow': 'zomer', 'carnaval': 'carnaval', 'sinterklaas': 'sinterklaas', 'halloween': 'halloween', 'fruehling': 'pasen'}
for k, v in OT.items():
    x = next(x for x in TH if x['id'] == v)
    for l in ('nl', 'de'): u = pre[l] + x[l]['pad'] + '/'; door(pre[l][1:] + k, l, u, u)

regel = lambda u, urls: f'  <url>\n    <loc>{B}{u}</loc>\n' + ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{B}{v}"/>\n' for l, v in urls.items()) + '  </url>\n'
kaart = ''.join(regel(u, homes) for u in homes.values())
for x in TH:
    urls = {l: pre[l] + x[l]['pad'] + '/' for l in LT(x)}; kaart += ''.join(regel(u, urls) for u in urls.values())
kaart += ''.join(regel(u, VURL) for u in VURL.values())
schrijf('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + kaart + '</urlset>\n')
n4 = open('404.html', encoding='utf8').read()
n4 = n4.replace('location.replace("/?lang=" + l + (s ? "#" + s : ""));', 'location.replace((l === "nl" ? "/?lang=nl" : "/" + l + "/") + (s ? "#" + s : ""));').replace('/?lang=de"', '/de/"').replace('/?lang=en"', '/en/"')
schrijf('404.html', n4)
print('klaar:', len(echt) - 11, 'themapagina\'s')
