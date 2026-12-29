"""Teksten voor Impressum/bedrijfsgegevens en privacyverklaring. bouw.py maakt hier pagina's van."""
PADEN = {'imp': {'nl': 'bedrijfsgegevens', 'de': 'impressum', 'en': 'legal-notice'}, 'priv': {'nl': 'privacy', 'de': 'datenschutz', 'en': 'privacy'}}
NAAM = {'imp': {'nl': 'Bedrijfsgegevens', 'de': 'Impressum', 'en': 'Legal notice'}, 'priv': {'nl': 'Privacyverklaring', 'de': 'Datenschutzerklärung', 'en': 'Privacy policy'}}
_f = 'Studio Robi Entertainment'
_mail = '<a href="mailto:entertainment@studiorobi.nl">entertainment@studiorobi.nl</a>'
_tel = '<a href="tel:+31631973198">+31 6 31 97 31 98</a>'
_adr = f'{_f}<br>Ambachtsweg 17<br>6581 AX Malden<br>'
_ext = lambda u, n: f'<a href="{u}" target="_blank" rel="noopener">{n}</a>'
_fs = _ext('https://formspree.io/legal/privacy-policy/', 'Formspree')
_gh = _ext('https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement', 'GitHub')
_ap = _ext('https://www.autoriteitpersoonsgegevens.nl/', 'Autoriteit Persoonsgegevens')
_ldi = _ext('https://www.ldi.nrw.de/', 'LDI NRW')
TEKST = {
 'imp': {
  'nl': [('Wie zijn wij?', f'<p>{_adr}Nederland</p><p>Rechtsvorm: vennootschap onder firma (vof)<br>Vennoten: Luuk van den Dam en Niek Peters</p>'),
         ('Contact', f'<p>Telefoon: {_tel}<br>E-mail: {_mail}</p>'),
         ('Registratie', '<p>KVK-nummer: 91765676<br>Btw-nummer: NL865764451B01</p>'),
         ('Verantwoordelijk voor de inhoud', '<p>Luuk van den Dam en Niek Peters, adres zoals hierboven.</p>')],
  'de': [('Angaben gemäß § 5 DDG', f'<p>{_adr}Niederlande</p><p>Rechtsform: Vennootschap onder firma (VOF), eine Personengesellschaft nach niederländischem Recht, vergleichbar mit einer OHG<br>Vertreten durch die Gesellschafter: Luuk van den Dam und Niek Peters</p>'),
         ('Kontakt', f'<p>Telefon: {_tel}<br>E-Mail: {_mail}</p>'),
         ('Registereintrag', '<p>Handelsregister der niederländischen Handelskammer (Kamer van Koophandel, KVK)<br>Registernummer: 91765676</p>'),
         ('Umsatzsteuer-Identifikationsnummer', '<p>NL865764451B01</p>'),
         ('Verantwortlich für den Inhalt', '<p>Luuk van den Dam und Niek Peters, Anschrift wie oben.</p>')],
  'en': [('Who we are', f'<p>{_adr}The Netherlands</p><p>Legal form: vennootschap onder firma (VOF), a general partnership under Dutch law<br>Partners: Luuk van den Dam and Niek Peters</p>'),
         ('Contact', f'<p>Phone: {_tel}<br>Email: {_mail}</p>'),
         ('Registration', '<p>Dutch Chamber of Commerce (KVK) number: 91765676<br>VAT number: NL865764451B01</p>'),
         ('Responsible for the content', '<p>Luuk van den Dam and Niek Peters, address as above.</p>')]},
 'priv': {
  'nl': [('In het kort', '<p>We gebruiken je gegevens alleen om je aanvraag te beantwoorden en je show te regelen. We verkopen niets door, plaatsen geen reclamecookies en meten je bezoek niet met een statistiekprogramma.</p>'),
         ('Wie is verantwoordelijk?', f'<p>{_adr}Nederland<br>{_tel}<br>{_mail}</p>'),
         ('Als je een aanvraag doet', f'<p>We ontvangen wat je invult: naam, e-mailadres, eventueel je telefoonnummer, datum, plaats, soort evenement, gekozen show en je bericht. Bestel je een felicitatiefilmpje, dan ook de naam en leeftijd van de jarige en wat je over hem of haar vertelt. Vul alleen in wat nodig is.</p><p>We gebruiken dit om een voorstel te maken en de boeking uit te voeren (artikel 6 lid 1 onder b AVG). Vraag je iets namens een organisatie aan, dan is dat ons gerechtvaardigd belang om te antwoorden (onder f).</p><p>Het formulier wordt verstuurd via {_fs}, een bedrijf in de Verenigde Staten. Formspree werkt volgens eigen opgave met de standaardcontractbepalingen van de EU.</p>'),
         ('Als je een recensie schrijft', '<p>We ontvangen je naam, recensie, sterren en eventueel je organisatie en e-mailadres, ook via Formspree. We plaatsen je recensie met je naam alleen als je daar toestemming voor geeft (onder a). Je kunt die toestemming altijd intrekken, dan halen we de recensie weg. Je e-mailadres tonen we nooit.</p>'),
         ('Als je de site bezoekt', f'<p>De site staat bij GitHub Pages ({_gh}, Verenigde Staten). GitHub bewaart het IP-adres van bezoekers om de dienst te beveiligen. Dat is nodig om de site veilig aan te bieden (onder f).</p><p>De lettertypes staan op onze eigen site, dus daarvoor gaat er niets naar Google.</p>'),
         ('Opslag in je browser', '<p>We plaatsen geen cookies. Je browser onthoudt alleen welke taal je koos en, zolang het tabblad open is, of je net bent doorgestuurd. Dat is nodig om de site te laten werken en wordt niet naar ons verstuurd.</p>'),
         ('WhatsApp, YouTube en andere links', '<p>Klik je op WhatsApp, YouTube, Instagram, Facebook, TikTok, LinkedIn, Showbird, eventpeppers of Google, dan ga je naar die dienst. Daar gelden hun eigen privacyregels. Vóór je klikt, gaat er niets naar hen toe.</p>'),
         ('Hoe lang bewaren we je gegevens?', '<p>Niet langer dan nodig is voor je aanvraag en de boeking. Facturen en andere gegevens voor de belasting moeten we volgens de Nederlandse wet zeven jaar bewaren (onder c).</p>'),
         ('Jouw rechten', f'<p>Je mag je gegevens inzien, laten verbeteren, laten wissen, laten beperken of meenemen, en bezwaar maken. Mail naar {_mail}. Ben je niet tevreden, dan kun je een klacht indienen bij de {_ap} of bij de toezichthouder in je eigen land.</p>')],
  'de': [('Kurz gesagt', '<p>Wir verwenden Ihre Daten nur, um Ihre Anfrage zu beantworten und Ihre Show zu organisieren. Wir verkaufen keine Daten, setzen keine Werbe-Cookies und nutzen kein Statistikprogramm.</p>'),
         ('Verantwortliche Stelle', f'<p>{_adr}Niederlande<br>{_tel}<br>{_mail}</p>'),
         ('Wenn Sie eine Anfrage senden', f'<p>Wir erhalten die Angaben aus dem Formular: Name, E-Mail-Adresse, gegebenenfalls Telefonnummer, Datum, Ort, Art der Veranstaltung, gewünschte Show und Ihre Nachricht. Bei einem Glückwunschvideo auch Name und Alter des Geburtstagskindes und was Sie über das Kind erzählen. Bitte geben Sie nur an, was nötig ist.</p><p>Wir nutzen die Daten für Ihr Angebot und die Durchführung der Buchung (Art. 6 Abs. 1 lit. b DSGVO). Fragen Sie für eine Organisation an, beruht die Verarbeitung auf unserem berechtigten Interesse, Ihnen zu antworten (lit. f).</p><p>Das Formular wird über {_fs} versendet, einen Anbieter in den USA. Formspree stützt sich nach eigenen Angaben auf die EU-Standardvertragsklauseln.</p>'),
         ('Wenn Sie eine Bewertung schreiben', '<p>Wir erhalten Ihren Namen, Ihre Bewertung, die Sterne und gegebenenfalls Organisation und E-Mail-Adresse, ebenfalls über Formspree. Wir veröffentlichen Ihre Bewertung mit Ihrem Namen nur mit Ihrer Einwilligung (lit. a). Sie können die Einwilligung jederzeit widerrufen, dann entfernen wir die Bewertung. Ihre E-Mail-Adresse zeigen wir nie an.</p>'),
         ('Wenn Sie die Website besuchen', f'<p>Die Website liegt bei GitHub Pages ({_gh}, USA). GitHub speichert die IP-Adressen der Besucher aus Sicherheitsgründen. Das ist nötig, um die Website sicher bereitzustellen (lit. f).</p><p>Die Schriftarten liegen auf unserer eigenen Website. Dafür werden keine Daten an Google übertragen.</p>'),
         ('Speicherung in Ihrem Browser', '<p>Wir setzen keine Cookies. Ihr Browser merkt sich nur die gewählte Sprache und, solange der Tab geöffnet ist, ob Sie gerade weitergeleitet wurden. Das ist für die Funktion der Website erforderlich und wird nicht an uns übertragen.</p>'),
         ('WhatsApp, YouTube und andere Links', '<p>Wenn Sie auf WhatsApp, YouTube, Instagram, Facebook, TikTok, LinkedIn, Showbird, eventpeppers oder Google klicken, wechseln Sie zum jeweiligen Anbieter. Dort gelten dessen Datenschutzregeln. Vor dem Klick werden keine Daten dorthin übertragen.</p>'),
         ('Wie lange speichern wir Ihre Daten?', '<p>Nicht länger, als es für Ihre Anfrage und die Buchung nötig ist. Rechnungen und andere steuerlich relevante Unterlagen müssen wir nach niederländischem Recht sieben Jahre aufbewahren (lit. c).</p>'),
         ('Ihre Rechte', f'<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit sowie das Recht auf Widerspruch. Schreiben Sie uns an {_mail}. Außerdem können Sie sich bei einer Aufsichtsbehörde beschweren, zum Beispiel bei der niederländischen {_ap} oder in Nordrhein-Westfalen bei der {_ldi}.</p>')],
  'en': [('In short', '<p>We only use your details to answer your request and arrange your show. We don’t sell data, don’t use advertising cookies and don’t track your visit with analytics software.</p>'),
         ('Who is responsible?', f'<p>{_adr}The Netherlands<br>{_tel}<br>{_mail}</p>'),
         ('When you send a request', f'<p>We receive what you fill in: name, email address, phone number if given, date, location, type of event, chosen show and your message. If you order a greeting video, we also receive the birthday child’s name and age and what you tell us about them. Please only share what is needed.</p><p>We use this to prepare a quote and carry out the booking (Article 6(1)(b) GDPR). If you write on behalf of an organisation, we rely on our legitimate interest in replying (point f).</p><p>The form is sent through {_fs}, a company in the United States. Formspree states that it relies on the EU Standard Contractual Clauses.</p>'),
         ('When you write a review', '<p>We receive your name, review, star rating and, if given, your organisation and email address, also through Formspree. We only publish your review with your name if you consent (point a). You can withdraw your consent at any time and we will remove the review. We never show your email address.</p>'),
         ('When you visit the site', f'<p>The site is hosted on GitHub Pages ({_gh}, United States). GitHub stores visitors’ IP addresses for security purposes. This is needed to provide the site safely (point f).</p><p>The fonts are stored on our own site, so nothing is sent to Google for them.</p>'),
         ('Storage in your browser', '<p>We don’t set cookies. Your browser only remembers the language you chose and, while the tab is open, whether you were just redirected. The site needs this to work, and it is not sent to us.</p>'),
         ('WhatsApp, YouTube and other links', '<p>If you click on WhatsApp, YouTube, Instagram, Facebook, TikTok, LinkedIn, Showbird, eventpeppers or Google, you go to that service and its own privacy rules apply. Nothing is sent to them before you click.</p>'),
         ('How long do we keep your data?', '<p>No longer than needed for your request and booking. Dutch law requires us to keep invoices and other tax records for seven years (point c).</p>'),
         ('Your rights', f'<p>You can ask to see, correct, delete, restrict or transfer your data, and you can object to its use. Email {_mail}. You can also complain to the Dutch data protection authority, {_ap}, or to the authority in your own country.</p>')]}}
