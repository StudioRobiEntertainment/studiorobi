"""Verhaalpagina /robi-en-pico/ (alleen Nederlands). Tekst hier aanpassen, daarna python3 bouw.py draaien."""
PAD = 'robi-en-pico'
TITEL = 'Robi en Pico: van schuur in Gendt naar podium'
OMS = 'Twee jongens, twee poppen en een schuur in het Gelderse Gendt. Lees hoe de serie Robi en Pico begon en uitgroeide tot Studio Robi. Met filmpjes van toen.'
LINK = 'Het verhaal van Robi en Pico'
H1 = 'Het begon in een schuur in Gendt'
IN = ['Twee jongens, twee poppen en een schuur in het Gelderse Gendt. Meer was er niet nodig voor de eerste avonturen van Robi en Pico.',
      'Dit is het verhaal van Luuk en Niek, die al sinds 2011 samen optrekken: als vrienden én als creatieve makers.']
# (kop, alinea's, foto of None) ; foto = (bestand, alt, breedte, hoogte, onderschrift, link of None)
DEEL = [
 ('Het begon met Rolfje', [
  'Luuk van den Dam komt uit Gendt, Niek Peters uit Huissen. Ze zijn allebei van 1993, en allebei zijn ze van jongs af aan gek op theater, humor en muziek.',
  'In 2004 is er al een pop bij: Rolfje, een bruine hond met lange oren en een grote mond. Hij is de voorloper van Robi.',
  'Jaren later krijgen Luuk en Niek een eigen duo. De eerste poppen van Robi en Pico worden gemaakt door Ryan Kirtack, in Amerika. Hij werkte ook mee aan films als Venom en aan de Star Wars-serie The Mandalorian. Met zijn poppen begint het avontuur pas echt.'],
  ('luuk-rolfje-2004.webp', 'Luuk als jongen met zijn handpop Rolfje', 0, 0, 'Luuk met Rolfje, 2004', None)),
 ('Een studio tussen de fietsen', [
  'De schuur in Gendt wordt een studio. Tussen de fietsen en de tassen zetten Luuk en Niek een roze wand neer. Camera op een statief, paraplu voor het licht, poppen omhoog en opnemen maar.',
  'Op het scherm zie je daar niets van. Daar is het gewoon een gezellige huiskamer.'],
  ('schuur-gendt-opname.webp', 'Luuk en Niek met Robi en Pico tijdens een opname in de schuur, met een camera, lamp en fietsen om hen heen', 0, 0, 'Zo zag het er echt uit: opnames in de schuur in Gendt', None)),
 ('Hier wonen Robi en Pico', [
  'De kamer heeft twee ramen waar het altijd mooi weer is, een ouderwetse telefoon aan de muur en een schilderij van Pico in zijn eigen vliegtuig.',
  'Robi is bruin, met een grote mond. Pico is een groene vogel met een enorme rode snavel. Ze lijken totaal niet op elkaar, en daar komt alle ellende vandaan. En de grappen.'],
  ('robi-en-pico-serie.webp', 'Robi en Pico in hun kamer, met een telefoon aan de muur en een schilderij van Pico in een vliegtuig', 1216, 720, 'En zo zag de kijker het', 'https://www.youtube.com/watch?v=IyhxukQH4vk')),
 ('Niet wachten op de televisie', [
  'Je kunt met je plannen langs alle omroepen en zenders gaan. Luuk en Niek doen het liever zelf. In 2019 zetten ze hun serie gewoon op YouTube, waar iedereen hem gratis kan zien.',
  'Elke woensdagmiddag om twee uur staat er een nieuwe aflevering klaar. Dat valt op: in september 2019 staan Robi en Pico op de voorpagina van Het Gemeente Nieuws in Lingewaard. De serie is voor kleuters, schrijft de krant, “van 0 tot 100”.'],
  ('krant-robi-en-pico-2019.webp', 'Krantenartikel met de kop Robi en Pico maken van alles mee', 0, 0, 'Het Gemeente Nieuws Lingewaard, september 2019', 'https://www.instagram.com/p/B2gzOYoAQXn/')),
]
SERIE = ('Kijk de afleveringen van toen', 'Het eerste seizoen telt twaalf afleveringen van ongeveer drie minuten. Hier zijn er vier:', [
 ('-vWtGJapPQA', 'De bananenschil', 'Aflevering 1, waar het allemaal begon'), ('CYVegJjqUE4', 'Spoken bestaan (niet!)', 'Aflevering 3'),
 ('XeYp28S3uwg', 'De overstroming', 'Aflevering 6'), ('xedbDfe7ry4', 'Robi’s verjaardag', 'Aflevering 12')])
LIED = ('En toen werd Pico paars', 'Na de serie komen er steeds meer liedjes. Robi en Pico krijgen ook een nieuw uiterlijk: Robi heeft nu gele plukken haar, en Pico is van groen naar paars gegaan. Zing maar mee:', [
 ('nUmENohaBys', 'Xylofoon!', 'Nog met de groene Pico'), ('88f3d68cJ9k', 'Het scheetjeslied', 'Ja, echt'), ('FywlnpAkNwU', 'Schapen hoeden', 'Een van de meest bekeken liedjes')])
NU = ('Van het scherm naar het podium', [
  'Robi wil meer dan alleen in een filmpje zitten. Hij wil kinderen zien lachen, dansen en “achter je!” horen roepen. Dus gaat hij het podium op, samen met De Ridder.',
  'Pico blijft ook niet stilzitten. Rond Sinterklaas staat hij op het podium met FonkelPiet.'])
NIEUW = ('Een gloednieuwe Robi', [
  'Wie zo vaak optreedt, mag best eens een nieuwe jas. In 2026 maakt Norman Schneider, de FigurenSchneider uit Sassenberg in Duitsland, een gloednieuwe Robi. Hij is in goed gezelschap, want Norman werkte ook aan:',
  [('De Muppets', 'hij werkte drie maanden met ze mee in New York'), ('Sesamstraße', 'de Duitse Sesamstraat'), ('Giraffenaffen', 'hij bouwde de pop van de bekende Duitse kinderliedjes')],
  'De nieuwe Robi heeft een zachte krullenvacht, een lichte buik en roze voetzolen. Maar hij is nog net zo brutaal als eerst.',
  'Vandaag hebben Luuk en Niek een eigen studio in Malden en spelen ze ruim 200 shows per jaar. En de filmpjes? Die maken ze nog steeds.'],
  ('robi-oud-nieuw-2026.webp', 'De oude Robi links en de nieuwe Robi rechts op de werktafel', 0, 0, 'Links de oude Robi, rechts de nieuwe, in het atelier van FigurenSchneider', 'https://www.instagram.com/p/DUTEvFfiHlm/'))
SLOT = 'Robi in het echt zien'
