# Plan: juridische pagina's als pdf downloaden

## Wat er gebeurt

1. Onderaan `/algemene-voorwaarden` en `/privacyverklaring` komt een duidelijke knop **Download als pdf** in de bestaande knopstijl.
2. Elke knop downloadt direct het bijbehorende document, zonder e-mailformulier, cookiekeuze, printvenster of tussenpagina.
3. De pdf's bevatten de volledige actuele inhoud van de pagina's:
   - Algemene voorwaarden versie 1.1, juli 2026, inclusief alle artikelen en het modelformulier voor herroeping.
   - Privacyverklaring versie 1.4, november 2026, inclusief alle paragrafen, lijsten en de tabel met bewaartermijnen.
4. De juridische teksten, versies, contactblokken en overige pagina-inhoud blijven ongewijzigd.

## Vormgeving van de pdf's

- A4-indeling met goede marges, leesbare lettergroottes en nette pagina-overgangen.
- Herkenbare huisstijl met petrol koppen, gouden accenten en de bestaande lettertypes of geschikte Unicode-varianten.
- Titel, versie en paginanummering; lange artikelen en tabellen worden niet afgekapt.
- Het modelformulier blijft in de pdf bruikbaar als invulbaar document op papier, met voldoende schrijfruimte.

## Controle na afloop

- Beide downloadknoppen worden in de draaiende site aangeklikt en leveren een niet-leeg pdf-bestand op.
- De tekst van de pdf's wordt gecontroleerd op volledigheid, versienummers en Nederlandse tekens.
- Alle pdf-pagina's worden als afbeelding gecontroleerd op afgekapte tekst, overlappende onderdelen, lege pagina's, slechte pagina-overgangen en ontbrekende letters.
- Eventuele gevonden opmaakproblemen worden hersteld en opnieuw gecontroleerd.
- De site bouwt foutloos; de bestaande functionaliteit en andere downloads blijven ongemoeid.

## Technische details

- Nieuwe vaste bestanden onder `public/downloads/`, zodat ze via dezelfde website direct bereikbaar zijn.
- Gerichte wijzigingen in `src/routes/algemene-voorwaarden.tsx` en `src/routes/privacyverklaring.tsx` met same-origin `<a>`-links en het `download`-attribuut.
- Een herbruikbaar generatiescript onder `scripts/` maakt beide pdf's vooraf met ReportLab; er is geen PDF-bibliotheek of serverfunctie in de browser nodig.
- Geen wijzigingen aan de database, formulieren, cookiebanner, SEO-metadata of bestaande werkboekdownloads.
