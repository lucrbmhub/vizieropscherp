# Plan: bevindingen uit de beveiligingscontrole oplossen

## Uitkomst van de controle

Vier controles zijn gedraaid: de snelle backendcontrole, de diepe scan van de code, de databasecontrole en de controle van de gebruikte pakketten.

| Onderdeel | Uitkomst |
|---|---|
| Backend en database | Geen problemen. De tabellen met contactaanvragen, werkboek-aanmeldingen en de aanvraaglimiet zijn dicht voor bezoekers; alleen de server kan erbij. Dat is zo bedoeld. |
| Diepe scan van de code | 1 waarschuwing (zie punt 1). Geen kritieke bevindingen, geen gelekte sleutels, geen open gegevens. |
| Gebruikte pakketten | Bekende kwetsbaarheden in verouderde pakketten: 2 kritiek, ruim 20 hoog, een reeks gemiddeld (zie punt 2). |

## 1. Formulierlimiet is te omzeilen en te misbruiken (waarschuwing)

De formulieren laten maximaal 5 inzendingen per 10 minuten per bezoeker toe. De bezoeker wordt nu herkend aan een adres dat de afzender zelf kan meesturen. Gevolgen:

- Iemand kan de limiet omzeilen door telkens een ander adres mee te sturen.
- Iemand kan de limiet voor een gekozen adres volmaken, waardoor een echte bezoeker op dat adres tien minuten lang geen formulier kan versturen.

Er lekken geen gegevens; het gaat om spam en om gemiste aanvragen.

Oplossing: de bezoeker herkennen aan het adres dat het hostingplatform zelf vaststelt en dat de afzender niet kan vervalsen. Het zelf meegestuurde adres telt alleen nog mee als dat betrouwbare adres ontbreekt.

## 2. Verouderde pakketten bijwerken

Het grootste deel van de meldingen zit in onderdelen die door andere pakketten worden meegenomen, niet in de eigen code van de site. Een deel raakt alleen het bouwen van de site en niet de bezoeker. Aanpak:

- Het validatiepakket van de formulieren bijwerken naar de gerepareerde versie.
- De meegenomen onderdelen bijwerken naar hun gerepareerde versies.
- Daarna de pakkettencontrole opnieuw draaien en melden wat eventueel nog openstaat omdat er nog geen reparatie beschikbaar is.

## 3. Controle na afloop

- De site bouwt foutloos en de bestaande tests slagen.
- Een test voor de formulierlimiet: het betrouwbare adres wint altijd van het zelf meegestuurde adres.
- Het contactformulier en de werkboek-aanmelding nog één keer echt insturen in de voorvertoning.
- De snelle controle en de pakkettencontrole opnieuw draaien en de bevinding als opgelost markeren.

## Technische details

- `src/routes/api/public/submit-form.ts`, `getClientIp`: volgorde omdraaien naar `cf-connecting-ip` eerst, daarna `x-real-ip`, en `x-forwarded-for` alleen als laatste terugval. De functie verhuist naar een klein bestand in `src/lib/` zodat er een test bij kan.
- Pakketten: `bun add zod@4.6.6`, en `bun update --ignore-scripts --recursive` voor cross-spawn, proxy-addr, @modelcontextprotocol/sdk, body-parser, fast-uri, ip-address, hono, @hono/node-server, qs, seroval, js-yaml, browserslist, baseline-browser-mapping en source-map-js. Geen overrides of extra pakketten in package.json.
- Blijft een kopie kwetsbaar omdat het bovenliggende pakket de gerepareerde versie niet toelaat, dan dat pakket naar de laagste versie brengen die dat wel doet; lukt dat niet, dan blijft het staan en wordt het gemeld.
- Teksten, opmaak en de databasestructuur blijven ongemoeid.
