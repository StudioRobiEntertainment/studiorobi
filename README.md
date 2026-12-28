# Studio Robi Entertainment

Website voor Studio Robi Entertainment: kindershows met Robi en De Ridder.

- Eén pagina (`index.html`) met showkiezer, Showbird-recensies, YouTube-filmpjes en aanvraagformulier
- Volledig in het Nederlands, Engels en Duits (taalschakelaar rechtsboven; direct linken met `#en` of `#de`)
- Geen build-stap nodig: de bestanden kunnen zo op elke statische host (GitHub Pages, Netlify)

Aanvragen en recensies gaan via Formspree naar entertainment@studiorobi.nl. Het adres staat bij `FORM_ENDPOINT` in `index.html`. Lukt het versturen niet, dan kiest de bezoeker zelf e-mail of WhatsApp.

## Taal in het adres

- `/de` opent de Duitse versie, `/en` de Engelse. Laat `studiorobi.de` doorsturen naar `https://www.studiorobi.nl/de`.
- `?lang=de` achter het adres werkt ook.

## Korte links

Elk onderdeel heeft per taal een eigen adres. Wie in het menu klikt, ziet dat adres bovenin en kan het zo doorsturen.

| Nederlands | Duits | Engels |
|---|---|---|
| `/shows/` | `/de/shows/` | `/en/shows/` |
| `/zo-werkt-een-show/` | `/de/so-laeuft-eine-show/` | `/en/how-a-show-works/` |
| `/kinderdisco/` | `/de/kinderdisco/` | `/en/kids-disco/` |
| `/recensies/` | `/de/bewertungen/` | `/en/reviews/` |
| `/over-ons/` | `/de/ueber-uns/` | `/en/about-us/` |
| `/filmpjes/` | `/de/videos/` | `/en/videos/` |
| `/robi-feliciteert/` | `/de/robi-gratuliert/` | `/en/greetings-from-robi/` |
| `/agenda/` | `/de/kalender/` | `/en/calendar/` |
| `/contact/` | `/de/kontakt/` | `/en/contact/` |

Elk adres heeft een eigen map met een doorstuurpagina. De woorden staan ook bij `PATHS` in `index.html`.

## Seizoensthema kiezen (thema.json)

Welk thema live staat, bepaal je in `thema.json`:

```json
{
  "thema": "auto"
}
```

| Waarde | Wat je ziet |
|---|---|
| `auto` | Wisselt vanzelf per maand (1–26 dec winter, 27 dec–jan nieuwjaar, feb carnaval, mrt–mei voorjaar, jun–aug zomer, sep–okt herfst, nov Sinterklaas) |
| `standaard` | Geen seizoensthema |
| `nieuwjaar` | Confetti, vooruitblik op carnaval, Pasen en zomer |
| `winter` | Sneeuw en kerstbalk |
| `sinterklaas` | Pepernoten en sterren, Pietenmuts |
| `carnaval` | Confetti, feesthoedje |
| `voorjaar` | Bloesem en paaseitjes, konijnenoren |
| `zomer` | Zeepbellen, zonnebril |
| `herfst` | Blaadjes en vleermuisjes, heksenhoed |

Eerst bekijken zonder iets live te zetten? Zet `?thema=herfst` achter het adres, bijvoorbeeld `https://www.studiorobi.nl/?thema=herfst`.

## Recensies via de website

Bezoekers schrijven een recensie onder "Schrijf een recensie". Die komt per e-mail binnen op entertainment@studiorobi.nl. Er wordt niets automatisch gepubliceerd.

Een recensie goedgekeurd? Zet hem in `recensies.json`. Hij verschijnt dan onder "Recensies via onze website":

```json
[
  {
    "naam": "Sanne",
    "organisatie": "Bemmel",
    "soort": "feest",
    "sterren": 5,
    "titel": "Wat een feest!",
    "recensie": "De tekst van de recensie.",
    "datum": "december 2026"
  }
]
```

`soort` is een van: `feest`, `school`, `kinderwerk`, `sint`, `camping`, `zorg`. Zet een komma tussen meerdere recensies.

## Oude links en Google

Adressen van de vorige website (zoals `/liveshows` en `/de/sommershow`) hebben een doorstuurmap. Onbekende adressen gaan via `404.html` naar het best passende onderdeel. `sitemap.xml` is voor Google Search Console.

## Nieuwste versie tonen

`versie.json` bevat het versienummer van de site, gelijk aan `VERSIE` in `index.html`. Bij het openen controleert de site of er een nieuwere versie is en laadt die dan. Pas je `index.html` met de hand aan op GitHub? Zet dan in beide bestanden hetzelfde nieuwe nummer.

## Vindbaarheid (Google)

`bouw.py` maakt de Duitse en Engelse pagina (`/de/`, `/en/`), de themapagina's (zoals `/sinterklaas/` en `/de/karneval/`), de doorstuurpagina's en `sitemap.xml`. De bestanden in die mappen dus niet met de hand aanpassen: wijzig `index.html` of `themas.json` en draai `python3 bouw.py`.
