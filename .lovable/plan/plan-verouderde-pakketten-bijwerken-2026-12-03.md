# Plan: verouderde pakketten bijwerken

## Wat er gebeurt

De pakkettencontrole vond bekende kwetsbaarheden in verouderde softwarepakketten: 2 kritiek, ruim 20 hoog en een reeks gemiddeld. Het grootste deel zit in onderdelen die door andere pakketten worden meegenomen, niet in de eigen code van de site. Een deel raakt alleen het bouwen van de site en niet de bezoeker.

1. Het validatiepakket bijwerken naar de gerepareerde versie.
2. De meegenomen onderdelen bijwerken naar hun gerepareerde versies.
3. De pakkettencontrole opnieuw draaien en melden wat eventueel nog openstaat omdat er nog geen reparatie beschikbaar is.

## Wat niet gebeurt

- De formulieren en de formulierlimiet blijven ongemoeid. De waarschuwing uit de diepe scan daarover blijft dus openstaan in het Security-overzicht.
- Teksten, opmaak en de database blijven ongemoeid.

## Controle na afloop

- De site bouwt foutloos.
- De bestaande tests slagen.
- De startpagina en de kennismaken-pagina laden in de voorvertoning.

## Technische details

- `bun add zod@4.6.6`.
- `bun update --ignore-scripts --recursive` voor cross-spawn, proxy-addr, @modelcontextprotocol/sdk, body-parser, fast-uri, ip-address, hono, @hono/node-server, qs, seroval, js-yaml, browserslist, baseline-browser-mapping en source-map-js.
- Geen overrides, resolutions of extra pakketten in package.json.
- Blijft een kopie kwetsbaar omdat het bovenliggende pakket de gerepareerde versie niet toelaat, dan dat pakket naar de laagste versie brengen die dat wel doet; lukt dat niet, dan blijft het staan en wordt het gemeld.
- Gewijzigde bestanden: alleen `package.json` en `bun.lock`.
