import { createFileRoute } from "@tanstack/react-router";
import CityLandingPage, { type CityLandingData } from "@/components/CityLandingPage";
import { SITE_URL, socialImageMeta } from "@/lib/site";

const TITLE = "Loopbaancoach Amsterdam, gratis kennismaken | Vizier op Scherp";
const DESCRIPTION =
  "Loopbaancoach in Amsterdam-Zuid of online. Loopbaanadvies en begeleiding door gecertificeerde coaches. Start met een gratis kennismaking.";
const OG_DESCRIPTION =
  "Vastgelopen in je werk of toe aan een volgende stap? Persoonlijke loopbaancoaching in Amsterdam, op locatie in Amsterdam-Zuid of online.";
const URL = `${SITE_URL}/loopbaancoach-amsterdam`;

const data: CityLandingData = {
  citySlug: "amsterdam",
  hero: {
    eyebrow: "Loopbaancoach · Amsterdam",
    title: (
      <>
        Loopbaancoach <span className="nowrap"><span className="idot">i</span>n</span> Amsterdam: kiezen voor werk dat bij je past
        <span className="slotpunt">.</span>
      </>
    ),
    lead:
      "Vastgelopen, toe aan iets nieuws, of biedt je werkgever een loopbaantraject aan? In Amsterdam-Zuid, vlakbij het Olympisch Stadion, of online praat je met een ervaren, gecertificeerde loopbaancoach. Samen bepaal je je volgende stap: sterker worden in je huidige rol of een andere richting kiezen.",
    primaryCta: { label: "Plan een kennismakingsgesprek" },
    secondaryCta: { label: "Bel 020 214 64 66", href: "tel:+31202146466" },
    note: "Gratis kennismaking · Een coachtraject vaak vergoed door je werkgever",
    hrNote: { text: "Zoekt u als werkgever een coach voor een medewerker?", linkLabel: "Bekijk hoe wij met organisaties werken", href: "/voor-werkgevers" },
    image: { src: "/assets/coaching-gesprek.jpg", alt: "Loopbaangesprek bij Vizier op Scherp in Amsterdam" },
  },
  recognise: {
    eyebrow: "Herken je dit?",
    title: "Tijd om stil te staan bij je werk",
    intro: "In Amsterdam is er veel drukte en afleiding. Juist dan schiet de vraag wat jij eigenlijk wilt er makkelijk bij in.",
    cards: [
      { label: "Talent", title: "Waar ben ik eigenlijk goed in?", body: "Je krijgt complimenten over je werk, maar kunt zelf niet goed zeggen wat je sterk maakt." },
      { label: "CARRIÈRESWITCH", title: "Iets heel anders gaan doen", body: "Het idee komt steeds terug, maar je weet niet hoe je eraan begint." },
      { label: "Betekenis", title: "Goed betaald, maar waar doe je het voor?", body: "Je carrière loopt, maar je mist het gevoel dat je werk ertoe doet." },
      { label: "ONTWIKKELING", title: "Het gevoel hebben dat je stilstaat", body: "Je wilt je blijven ontwikkelen, maar je loop hier in vast." },
      { label: "Leidinggevende", title: "Het schuurt met je leidinggevende", body: "Je wilt het goed doen, maar jullie gesprekken lopen steeds vast." },
      { label: "Ondernemen", title: "Zelf iets beginnen?", body: "Het idee om voor jezelf te beginnen blijft terugkomen, maar je wilt de zekerheid niet zomaar opgeven." },
    ],
    cta: { text: "Iets voor jou?", linkLabel: "Plan een gratis kennismaking →" },
  },
  location: {
    eyebrow: "In Amsterdam",
    title: "Coaching in Amsterdam-Zuid",
    lead:
      "Onze Amsterdamse locatie ligt aan het IJsbaanpad, in Amsterdam-Zuid bij het Olympisch Stadion. Goed bereikbaar met auto en openbaar vervoer; metrostation Amstelveenseweg ligt op loopafstand. Je gesprekken zijn hier of online.",
    cardTitle: "Waar en hoe we werken",
    cardText: "\n",
    rows: [
      { title: "Locatie Amsterdam", text: "IJsbaanpad 9, 1076 CV Amsterdam-Zuid" },
      { title: "Ook in Haarlem", text: "Klein Heiligland 84, 2011 EJ Haarlem" },
      { title: "Bereikbaar", text: "Twee minuten rijden van de A10 afrit S108 en op loopafstand van metrostation Amstelveenseweg" },
    ],
    sideLabel: "Ruimte voor je verhaal",
    sideText:
      "Een loopbaanvraag verdient rust en aandacht. Met een coach die de tijd neemt, ontstaat ruimte om te kijken naar wat er echt speelt en wat je wilt. In je eigen stad, dicht bij werk of huis, in jouw tempo.",
    sideList: [
      "Je maakt eerst kennis met je coach, voordat er iets vastligt",
      "Klikt het niet? Dan stellen we iemand anders voor",
      "Begeleiding in jouw tempo, op locatie of online",
    ],
  },
  steps: {
    eyebrow: "Zo werkt het",
    title: "Wat je kunt verwachten",
    intro:
      "Een traject bestaat meestal uit zes gesprekken, verspreid over drie tot zes maanden. Betaal je zelf, dan kost het vanaf € 1.650 inclusief btw, als zzp'er € 1.650 exclusief btw. Betaalt je werkgever, dan maken we een voorstel op maat. Je begint met een gratis kennismaking en beslist pas daarna.",
    cta: { label: "Plan een kennismakingsgesprek" },
    listLabel: "In vier stappen",
    items: [
      {
        num: "Stap 1 · Overzicht",
        title: "Helder krijgen waar je staat",
        text: "Je vertelt wat er speelt, in je werk en daarbuiten. Samen ordenen jullie je vraag, zodat duidelijk wordt waar het om gaat.",
      },
      {
        num: "Stap 2 · Inzicht",
        title: "Zicht op wat je kunt en wilt",
        text: "Je onderzoekt je talenten, je waarden en waar je energie van krijgt. Ook kijk je naar wat je tegenhoudt, zoals overtuigingen of gewoontes die je in de weg zitten.",
      },
      {
        num: "Stap 3 · Richting",
        title: "Een keuze die bij je past",
        text: "Met dat inzicht bepaal je je richting: blijven en je werk anders inrichten, of een stap buiten je huidige baan. Je neemt de tijd voor die keuze, zodat hij van jou is.",
      },
      {
        num: "Stap 4 · Actie",
        title: "In beweging komen",
        text: "Je zet concrete stappen: een gesprek met je leidinggevende, ander gedrag uitproberen, netwerken of solliciteren. Je rondt af als je zelf verder kunt.",
      },
    ],
  },
  why: {
    eyebrow: "Waarom Vizier op Scherp",
    title: "Een klein netwerk waar je op kunt bouwen",
    intro:
      "We werken met een vast, bewust klein netwerk van ervaren coaches. Je maakt altijd eerst kennis met je coach, zodat je weet wie er tegenover je zit.",
    stats: [
      { num: "1.000+", label: "trajecten begeleid door ons coachnetwerk, in uiteenlopende sectoren" },
      { num: "Sinds 2016", label: "begeleiden we mensen bij hun loopbaanvragen" },
      { num: "Gratis", label: "kennismaking, telefonisch of op locatie, voordat er iets vastligt" },
    ],
    quote:
      "“Al jaren was ik toe aan iets anders. Maar wat? … Ik wilde werk wat energie geeft en heb het gevonden. Er zit weer muziek in mijn werkleven.”",
    quotePhoto: { src: "/assets/chris.jpeg", alt: "Chris Hartman" },
    cite: "Chris Hartman",
  },
  coaches: [
    {
      name: "Zelah Dorrestijn",
      role: "Loopbaancoach & trainer",
      quote: "“Neem je volgende stap vanuit gevoel en het kennen van je behoeften.”",
      photo: "/assets/zelah-dorrestijn-loopbaancoach.webp",
    },
    {
      name: "Luc Buurman",
      role: "Loopbaancoach, trainer & eigenaar",
      label: "Noloc RL",
      quote: "“Krijg scherp waar je talenten liggen en wat je belangrijk vindt. Dan kun je gerichte keuzes maken.”",
      photo: "/assets/luc-buurman-loopbaancoach.webp",
    },
    {
      name: "Lianne Both",
      role: "Loopbaancoach, trainer & psycholoog",
      label: "Psycholoog",
      quote: "“Kom in beweging en ontdek waar je blij van wordt.”",
      photo: "/assets/lianne-both-loopbaancoach.webp",
    },
    {
      name: "Larissa Laan",
      role: "Loopbaancoach, trainer & vitaliteitscoach",
      label: "Noloc",
      quote: "“Neem jezelf serieus, maar neem het leven ook met een korreltje zout.”",
      photo: "/assets/larissa-laan-loopbaancoach.webp",
    },
  ],
  faq: {
    eyebrow: "Veelgestelde vragen",
    title: "Loopbaancoaching in Amsterdam: wat je wilt weten",
    items: [
      {
        q: "Waar vinden de gesprekken in Amsterdam plaats?",
        a: "Op onze locatie aan het IJsbaanpad 9 in Amsterdam-Zuid, bij het Olympisch Stadion, of online. Wat het beste past bij jouw situatie en agenda.",
        text: "Op onze locatie aan het IJsbaanpad 9 in Amsterdam-Zuid, bij het Olympisch Stadion, of online. Wat het beste past bij jouw situatie en agenda.",
      },
      {
        q: "Is de locatie goed bereikbaar?",
        a: "Ja. De locatie ligt in Amsterdam-Zuid bij het Olympisch Stadion, op loopafstand van metrostation Amstelveenseweg. Met de auto parkeer je betaald bij Sporthallen Zuid of op straat. Een gesprek online kan altijd.",
        text: "Ja. De locatie ligt in Amsterdam-Zuid bij het Olympisch Stadion, op loopafstand van metrostation Amstelveenseweg. Met de auto parkeer je betaald bij Sporthallen Zuid of op straat. Een gesprek online kan altijd.",
      },
      {
        q: "Kan ik ook terecht als ik buiten Amsterdam woon?",
        a: (
          <>
            De gesprekken zijn op onze locatie in Amsterdam-Zuid of online. Kom je uit Amstelveen, Diemen, Ouder-Amstel, Zaanstad of Almere, dan zit je bij ons dichtbij. Daarnaast hebben we{" "}
            <a href="/loopbaancoach-haarlem">een locatie in Haarlem</a>.
          </>
        ),
        text: "De gesprekken zijn op onze locatie in Amsterdam-Zuid of online. Kom je uit Amstelveen, Diemen, Ouder-Amstel, Zaanstad of Almere, dan zit je bij ons dichtbij. Daarnaast hebben we een locatie in Haarlem.",
      },
      {
        q: "Wat kost een loopbaantraject?",
        a: "Betaal je zelf, dan kost een traject vanaf € 1.650 inclusief btw: zes gesprekken, een talent- en drijfverenassessment en een rapportage. Werk je als zzp'er, dan is dat € 1.650 exclusief btw. Betaalt je werkgever, dan maken we een voorstel op maat. Na de gratis kennismaking weet je precies waar je aan toe bent.",
        text: "Betaal je zelf, dan kost een traject vanaf € 1.650 inclusief btw: zes gesprekken, een talent- en drijfverenassessment en een rapportage. Werk je als zzp'er, dan is dat € 1.650 exclusief btw. Betaalt je werkgever, dan maken we een voorstel op maat. Na de gratis kennismaking weet je precies waar je aan toe bent.",
      },
      {
        q: "Kan mijn werkgever het traject betalen?",
        a: "Ja, dat komt vaak voor. We maken dan een voorstel op maat voor je werkgever en denken mee over hoe je het aankaart. Ook als je werkgever betaalt, blijft de inhoud van de gesprekken tussen jou en je coach. Je werkgever hoort alleen of het traject loopt, nooit waarover het gaat.",
        text: "Ja, dat komt vaak voor. We maken dan een voorstel op maat voor je werkgever en denken mee over hoe je het aankaart. Ook als je werkgever betaalt, blijft de inhoud van de gesprekken tussen jou en je coach. Je werkgever hoort alleen of het traject loopt, nooit waarover het gaat.",
      },
      {
        q: "Wat is het verschil tussen een loopbaancoach, loopbaanadviseur en carrièrecoach?",
        a: "In de praktijk bedoelen mensen hetzelfde: iemand die je helpt bij vragen over je werk en je volgende stap. Loopbaanadvies en loopbaanbegeleiding zijn andere woorden voor wat wij loopbaancoaching noemen. Onze coaches in Amsterdam denken met je mee, begeleiden je en helpen je kiezen.",
        text: "In de praktijk bedoelen mensen hetzelfde: iemand die je helpt bij vragen over je werk en je volgende stap. Loopbaanadvies en loopbaanbegeleiding zijn andere woorden voor wat wij loopbaancoaching noemen. Onze coaches in Amsterdam denken met je mee, begeleiden je en helpen je kiezen.",
      },
      {
        q: "Zoek je een jobcoach in Amsterdam?",
        a: (<>Een jobcoach begeleidt je op de werkplek, vaak via UWV of de gemeente. Dat is iets anders dan loopbaancoaching. Als je een jobcoach zoekt verwijzen we je graag door.</>),
        text: "Een jobcoach begeleidt je op de werkplek, vaak via UWV of de gemeente. Dat is iets anders dan loopbaancoaching. Als je een jobcoach zoekt verwijzen we je graag door.",
      },
    ],
  },
  cta: {
    title: "Benieuwd of het klikt?",
    text:
      "Plan een gratis kennismaking. Daarna krijg je een voorstel: een coach die bij je past en een vaste prijs voor het hele traject.",
    button: { label: "Plan een kennismakingsgesprek" },
  },
};

export const Route = createFileRoute("/loopbaancoach-amsterdam")({
  head: () => ({
    meta: [
      { title: TITLE },
      { name: "description", content: DESCRIPTION },
      { property: "og:type", content: "website" },
      { property: "og:site_name", content: "Vizier op Scherp" },
      { property: "og:locale", content: "nl_NL" },
      { property: "og:url", content: URL },
      { property: "og:title", content: TITLE },
      { property: "og:description", content: OG_DESCRIPTION },
      { name: "twitter:card", content: "summary_large_image" },
      { name: "twitter:title", content: TITLE },
      { name: "twitter:description", content: OG_DESCRIPTION },
      ...socialImageMeta,
    ],
    links: [{ rel: "canonical", href: URL }],
    scripts: [
      {
        type: "application/ld+json",
        children: JSON.stringify({
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "ProfessionalService",
              "@id": `${SITE_URL}/#amsterdam`,
              name: "Vizier op Scherp, Loopbaancoaching Amsterdam",
              description:
                "Loopbaancoaching in Amsterdam: een klein netwerk van gecertificeerde coaches, op locatie in Amsterdam-Zuid of online.",
              url: URL,
              image: `${SITE_URL}/assets/social-share-v2.jpg`,
              telephone: "+31202146466",
              areaServed: [
                { "@type": "City", name: "Amsterdam" },
                { "@type": "City", name: "Amstelveen" },
                { "@type": "City", name: "Diemen" },
                { "@type": "City", name: "Ouder-Amstel" },
                { "@type": "City", name: "Zaanstad" },
              ],
              address: {
                "@type": "PostalAddress",
                streetAddress: "IJsbaanpad 9",
                postalCode: "1076 CV",
                addressLocality: "Amsterdam",
                addressCountry: "NL",
              },
              geo: { "@type": "GeoCoordinates", latitude: 52.3428, longitude: 4.8555 },
              sameAs: ["https://www.linkedin.com/company/10002759/"],
              parentOrganization: { "@id": `${SITE_URL}/#organization` },
            },
            {
              "@type": "BreadcrumbList",
              itemListElement: [
                { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
                { "@type": "ListItem", position: 2, name: "Loopbaancoach Amsterdam", item: URL },
              ],
            },
            {
              "@type": "FAQPage",
              mainEntity: data.faq.items.map((item) => ({
                "@type": "Question",
                name: item.q,
                acceptedAnswer: { "@type": "Answer", text: item.text },
              })),
            },
          ],
        }),
      },
    ],
  }),
  component: Page,
});


function Page() {
  return <CityLandingPage data={data} />;
}
