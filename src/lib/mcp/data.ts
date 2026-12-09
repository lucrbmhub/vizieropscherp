import { SITE_URL } from "@/lib/site";

export const ARTICLES: Array<{ slug: string; title: string; description: string }> = [
  { slug: "zenuwstelsel-tot-rust-brengen", title: "Je zenuwstelsel tot rust brengen op je werk: wat adem wel en niet oplost", description: "Hoe je zenuwstelsel werkt, een ademoefening om mee te doen en wanneer adem niet genoeg is." },
  { slug: "duurzaam-inzetbaar-blijven", title: "Duurzaam inzetbaar blijven in je werk", description: "Hoe blijf je duurzaam inzetbaar in je werk? De vier dingen die je vitaal, vaardig en gemotiveerd houden, plus een korte zelfcheck." },
  { slug: "duurzame-inzetbaarheid-werkgever", title: "Duurzame inzetbaarheid: waarom het vitaliteitsprogramma vaak niet werkt, en wat wel", description: "Een vitaliteitsprogramma voor iedereen raakt vaak niet de kern. Met cijfers van TNO en UWV: wat voor werkgevers wél werkt." },
  { slug: "energie-en-motivatie-in-werk", title: "Energie en motivatie in werk: het verschil tussen moe zijn en leeglopen", description: "Het verschil tussen moe zijn en leeglopen, en wat je er zelf aan kunt doen." },
  { slug: "ervaren-talent-als-kans", title: "De vijftigplusser als kans: waarom u ervaren talent te vroeg afschrijft", description: "Leeftijdsdiscriminatie kost u talent dat u hard nodig heeft. Hoe u ervaren medewerkers wel benut." },
  { slug: "generaties-op-de-werkvloer", title: "Generaties op de werkvloer: de verschillen zijn kleiner dan de verhalen", description: "Waarom levensfase een betere gids is dan het generatie-etiket, en wat alle leeftijden delen." },
  { slug: "goede-loopbaancoach-kiezen", title: "Een goede loopbaancoach kiezen: waarom de klik belangrijker is dan het cv", description: "Onderzoek laat zien: niet de methode of het diploma maakt het verschil, maar de klik." },
  { slug: "het-tegenbod", title: "Het tegenbod: waarom het vertrek meestal alleen uitstelt", description: "Waarom een tegenbod het vertrek meestal alleen uitstelt, en welk gesprek wel helpt." },
  { slug: "impostersyndroom-twijfel-als-kracht", title: "Je voelt je een bedrieger? Dat zegt iets goeds over je", description: "Het impostersyndroom treft juist mensen die hun werk serieus nemen. Waarom twijfel een kracht kan zijn." },
  { slug: "je-eerste-baan", title: "Je eerste baan: overleven of floreren?", description: "Waarom je eerste baan zwaarder voelt dan je dacht, en vijf dingen die je deze week al kunt doen." },
  { slug: "job-crafting", title: "Job crafting: je baan verbouwen zonder te verhuizen", description: "Kleine aanpassingen in je taken, je samenwerking en je kijk op het werk. Hoe het werkt." },
  { slug: "kosten-van-een-verkeerde-match", title: "De verkeerde match: wat een medewerker op de verkeerde plek u elke dag kost", description: "Hoe u een stille mismatch herkent en de match herstelt." },
  { slug: "loopbaangesprek-met-medewerker", title: "Het loopbaangesprek met uw medewerker: waarom het exitgesprek te laat is", description: "Waarom een onafhankelijk loopbaangesprek talent behoudt en zichtbaar maakt." },
  { slug: "loopbaanswitch-na-je-40e", title: "Een loopbaanswitch na je 40e of 50e: waarom het geen achterstand is", description: "Waarom je ervaring juist je voorsprong is, en met welke route een switch wél lukt." },
  { slug: "mentale-vermoeidheid-en-eigen-regie", title: "Mentale vermoeidheid en eigen regie: wat vier jaar benchmarkdata werkgevers vertelt", description: "Wat werkgevers kunnen, voorbij de mindfulness-app." },
  { slug: "outplacement-of-loopbaancoaching", title: "Outplacement of loopbaancoaching: wat past wanneer?", description: "Het verschil tussen outplacement en loopbaancoaching, en wat Vizier op Scherp wel en bewust niet doet." },
  { slug: "passie-terugvinden-in-je-werk", title: "De vonk terug na twintig jaar: waarom je je passie niet vindt, maar opbouwt", description: "Hoe je bevlogenheid terugvindt met je ervaring als grondstof." },
  { slug: "persoonlijke-effectiviteit", title: "Persoonlijke effectiviteit: waarom je grootste zwakte vaak je sterkste kant is", description: "Over perfectionisme, keuzes maken en je sterke kanten op het juiste moment inzetten." },
  { slug: "richting-vinden-in-je-loopbaan", title: "Richting vinden in je loopbaan: waarom je niet bij de vacaturesite moet beginnen", description: "Richting vind je door te ontdekken wat je energie geeft en wat je drijft." },
  { slug: "skillsgericht-werven", title: "De ideale kandidaat bestaat niet, de geschikte wel: skillsgericht werven", description: "Door naar skills te kijken in plaats van diploma's vergroot u uw vijver en ziet u intern talent." },
  { slug: "solliciteren-en-arbeidsmarkt", title: "Solliciteren: waarom meer sollicitaties zelden het antwoord is", description: "Waarom netwerken en zichtbaarheid meer opleveren dan stapels brieven." },
  { slug: "starters-behouden", title: "De helft van de starters is binnen twee jaar weg: wat het eerste jaar vraagt", description: "Waarom het lek niet bij de werving zit maar in de eerste maanden." },
  { slug: "van-werven-naar-behouden", title: "Van werven naar behouden: waarom medewerkers vertrekken om stilstand, niet om salaris", description: "Wat werkgevers kunnen doen, onderbouwd met UWV- en CBS-cijfers." },
  { slug: "vastzitten-in-een-goede-baan", title: "Vastzitten in een goede baan: de gouden kooi", description: "Waarom juist een goede baan je kan vastzetten, en hoe je de deur weer opent." },
  { slug: "hetzelfde-gevoel-een-andere-baan", title: "Hetzelfde gevoel, een andere baan: waarom een overstap het patroon niet altijd oplost", description: "Weer dezelfde onvrede in een nieuwe baan? Vaak verhuist het patroon mee. Hoe je herkent wat er echt speelt." },
  { slug: "vier-basisbehoeften-in-werk", title: "De vier basisbehoeften in werk", description: "Of werk voldoening geeft hangt af van vier basisbehoeften: autonomie, verbondenheid, competentie en zingeving." },
];

export const COACHES = [
  { name: "Luc Buurman", bio: "Eigenaar. Kent vanuit zijn achtergrond als recruitment consultant de werkgeverskant van binnenuit. Begeleidt vooral eind-twintigers en dertigers die richting zoeken." },
  { name: "Zelah Dorrestijn", bio: "Helpt je je zelfinzicht en zelfvertrouwen te vergroten." },
  { name: "Lianne Both", bio: "Helpt je om van binnenuit te voelen wat je nodig hebt." },
  { name: "Floor van den Berg", bio: "Kijkt altijd breed: naar werk, leven en wat je energie geeft." },
  { name: "Maaike Pannekoek", bio: "Loopbaan- en coachprofessional in het netwerk van Vizier op Scherp." },
  { name: "Larissa Laan", bio: "Helpt je inzicht te krijgen in je patronen, gevoelens en behoeften, met humor en een korreltje zout." },
];

export const SERVICES = [
  { name: "Individuele coachtrajecten", audience: "werkgevers", description: "Persoonlijke loopbaancoaching voor een medewerker, met zorgvuldige matching." },
  { name: "Coachingpool (jaarafspraak)", audience: "werkgevers", description: "Jaarlijkse coachingovereenkomst met intake, matching, begeleiding en evaluatie. Ons leadproduct." },
  { name: "Proactieve loopbaangesprekken", audience: "werkgevers", description: "Laagdrempelige gesprekken vóórdat iemand vastloopt." },
  { name: "UWV-trajecten", audience: "UWV-cliënten", description: "Werkfit Maken, Naar Werk en Modulaire trajecten voor UWV-cliënten." },
];

export const CONTACT = {
  email: "hallo@vizieropscherp.nl",
  phone: "+31 20 214 64 66",
  whatsapp: "+31 6 11 22 14 24",
  booking: `${SITE_URL}/kennismaken`,
  addresses: [
    { city: "Haarlem", street: "Klein Heiligland 84", postal: "2011 EJ" },
    { city: "Amsterdam", street: "IJsbaanpad 9", postal: "1076 CV" },
  ],
  areaServed: ["Amsterdam", "Haarlem", "Noord-Holland"],
};
