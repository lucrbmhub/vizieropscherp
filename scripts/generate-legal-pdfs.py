#!/usr/bin/env python3
"""Maak de vaste pdf-downloads voor de juridische pagina's.

Draaien vanuit de projectmap:
  python scripts/generate-legal-pdfs.py

Vereist: reportlab, fontTools en brotli. De uitvoer komt in public/downloads/.
"""
from pathlib import Path
import tempfile

from fontTools.ttLib import TTFont as FontToolsTTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "public" / "fonts"
OUT_DIR = ROOT / "public" / "downloads"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PETROL = colors.HexColor("#1F3D3B")
KORAAL = colors.HexColor("#E8714A")
GOUD = colors.HexColor("#CFA24E")
PAPER = colors.HexColor("#F5EFE3")
LINNEN = colors.HexColor("#FAF7F0")
BODY = colors.HexColor("#344B48")
MUTED = colors.HexColor("#657874")
LINE = colors.HexColor("#D8E2D9")
WHITE = colors.white
PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT = RIGHT = 19 * mm
TOP = 22 * mm
BOTTOM = 19 * mm
CONTENT_WIDTH = PAGE_WIDTH - LEFT - RIGHT


def register_fonts(tmp: Path) -> None:
    fonts = [
        ("InstrumentSans", "instrument-sans-400.woff2", 400),
        ("InstrumentSans-Medium", "instrument-sans-500.woff2", 500),
        ("InstrumentSans-Semibold", "instrument-sans-600.woff2", 600),
        ("Bricolage", "bricolage-grotesque-400.woff2", 400),
        ("Bricolage-Medium", "bricolage-grotesque-500.woff2", 500),
        ("Bricolage-Semibold", "bricolage-grotesque-600.woff2", 600),
    ]
    for name, filename, weight in fonts:
        source = FONT_DIR / filename
        target = tmp / f"{name}.ttf"
        font = FontToolsTTFont(source)
        if "fvar" in font:
            instantiateVariableFont(font, {"wght": weight}, inplace=True)
        font.flavor = None
        font.save(target)
        pdfmetrics.registerFont(TTFont(name, target))
    pdfmetrics.registerFontFamily(
        "InstrumentSans",
        normal="InstrumentSans",
        bold="InstrumentSans-Semibold",
        italic="InstrumentSans",
        boldItalic="InstrumentSans-Semibold",
    )
    pdfmetrics.registerFontFamily(
        "Bricolage",
        normal="Bricolage",
        bold="Bricolage-Semibold",
        italic="Bricolage",
        boldItalic="Bricolage-Semibold",
    )


def make_styles():
    styles = getSampleStyleSheet()
    return {
        "eyebrow": ParagraphStyle(
            "Eyebrow",
            parent=styles["Normal"],
            fontName="InstrumentSans-Semibold",
            fontSize=8.2,
            leading=10,
            textColor=KORAAL,
            spaceAfter=7,
            uppercase=True,
            letterSpacing=1.1,
        ),
        "title": ParagraphStyle(
            "Title",
            parent=styles["Title"],
            fontName="Bricolage-Medium",
            fontSize=27,
            leading=31,
            alignment=TA_LEFT,
            textColor=PETROL,
            spaceAfter=7,
        ),
        "meta": ParagraphStyle(
            "Meta",
            parent=styles["Normal"],
            fontName="InstrumentSans-Medium",
            fontSize=9,
            leading=12,
            textColor=MUTED,
            spaceAfter=18,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=styles["Heading2"],
            fontName="Bricolage-Semibold",
            fontSize=14.2,
            leading=18,
            textColor=PETROL,
            spaceBefore=12,
            spaceAfter=6,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=styles["Heading3"],
            fontName="InstrumentSans-Semibold",
            fontSize=10.5,
            leading=14,
            textColor=PETROL,
            spaceBefore=9,
            spaceAfter=4,
            keepWithNext=True,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=styles["BodyText"],
            fontName="InstrumentSans",
            fontSize=9.35,
            leading=13,
            textColor=BODY,
            spaceAfter=5,
            splitLongWords=False,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=styles["BodyText"],
            fontName="InstrumentSans",
            fontSize=9.35,
            leading=13,
            textColor=BODY,
            leftIndent=12,
            firstLineIndent=0,
            bulletIndent=1,
            spaceAfter=2.5,
            splitLongWords=False,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=styles["BodyText"],
            fontName="InstrumentSans",
            fontSize=8.4,
            leading=12,
            textColor=MUTED,
        ),
        "table_header": ParagraphStyle(
            "TableHeader",
            parent=styles["BodyText"],
            fontName="InstrumentSans-Semibold",
            fontSize=8.4,
            leading=12,
            textColor=WHITE,
        ),
        "form_intro": ParagraphStyle(
            "FormIntro",
            parent=styles["BodyText"],
            fontName="InstrumentSans",
            fontSize=9.2,
            leading=13.4,
            textColor=BODY,
            backColor=LINNEN,
            borderColor=LINE,
            borderWidth=0.6,
            borderPadding=9,
            spaceBefore=4,
            spaceAfter=10,
        ),
        "footer": ParagraphStyle(
            "Footer",
            parent=styles["Normal"],
            fontName="InstrumentSans",
            fontSize=7.8,
            leading=9,
            textColor=MUTED,
        ),
        "footer_right": ParagraphStyle(
            "FooterRight",
            parent=styles["Normal"],
            fontName="InstrumentSans",
            fontSize=7.8,
            leading=9,
            alignment=TA_RIGHT,
            textColor=MUTED,
        ),
    }


class LegalDocTemplate(BaseDocTemplate):
    def __init__(self, filename: Path, title: str, short_title: str, styles):
        self.short_title = short_title
        self.pdf_title = title
        self.styles = styles
        super().__init__(
            str(filename),
            pagesize=A4,
            leftMargin=LEFT,
            rightMargin=RIGHT,
            topMargin=TOP,
            bottomMargin=BOTTOM,
            title=title,
            author="Vizier op Scherp",
            subject=title,
            creator="Vizier op Scherp",
        )
        frame = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id="legal-content",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates([PageTemplate(id="legal", frames=frame, onPage=self.draw_page)])

    def draw_page(self, canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.55)
        canvas.line(LEFT, PAGE_HEIGHT - 13 * mm, PAGE_WIDTH - RIGHT, PAGE_HEIGHT - 13 * mm)
        canvas.setFont("InstrumentSans-Semibold", 7.6)
        canvas.setFillColor(PETROL)
        canvas.drawString(LEFT, PAGE_HEIGHT - 10 * mm, "VIZIER OP SCHERP")
        canvas.setFont("InstrumentSans", 7.6)
        canvas.setFillColor(MUTED)
        canvas.drawRightString(PAGE_WIDTH - RIGHT, PAGE_HEIGHT - 10 * mm, self.short_title)
        canvas.setStrokeColor(LINE)
        canvas.line(LEFT, 12.5 * mm, PAGE_WIDTH - RIGHT, 12.5 * mm)
        canvas.setFont("InstrumentSans", 7.6)
        canvas.setFillColor(MUTED)
        canvas.drawString(LEFT, 8.5 * mm, "vizieropscherp.nl")
        canvas.drawRightString(PAGE_WIDTH - RIGHT, 8.5 * mm, f"Pagina {doc.page}")
        canvas.restoreState()


class FormLine(Flowable):
    def __init__(self, label: str, width=CONTENT_WIDTH - 20, height=18 * mm):
        super().__init__()
        self.label = label
        self.width = width
        self.height = height

    def draw(self):
        self.canv.setFont("InstrumentSans-Medium", 8.2)
        self.canv.setFillColor(PETROL)
        self.canv.drawString(0, self.height - 4 * mm, self.label)
        self.canv.setStrokeColor(colors.HexColor("#AABBB5"))
        self.canv.setLineWidth(0.6)
        self.canv.line(0, 3 * mm, self.width, 3 * mm)


def p(text: str, styles, style="body") -> Paragraph:
    return Paragraph(text, styles[style])


def bullet(text: str, styles) -> Paragraph:
    return Paragraph(text, styles["bullet"], bulletText="•")


def bullets(items, styles):
    return [bullet(item, styles) for item in items]


def title_block(title: str, version: str, styles):
    return [
        p("JURIDISCH", styles, "eyebrow"),
        p(title, styles, "title"),
        p(version, styles, "meta"),
    ]


def build_terms(styles):
    story = title_block("Algemene voorwaarden<span color='#CFA24E'>.</span>", "Versie 1.1, juli 2026", styles)

    def article(number, text):
        story.append(p(f"<b>{number}</b> {text}", styles))

    def heading(text):
        story.append(p(text, styles, "h2"))

    heading("Artikel 1. Definities")
    article("1.1", "<b>Vizier op Scherp:</b> de onderneming Vizier op Scherp, gevestigd aan Klein Heiligland 84, 2011 EJ Haarlem, met een tweede locatie aan IJsbaanpad 9, 1076 CV Amsterdam, ingeschreven bij de Kamer van Koophandel onder nummer 81088701.")
    article("1.2", "<b>Opdrachtgever:</b> de organisatie of natuurlijke persoon die aan Vizier op Scherp een opdracht verstrekt.")
    article("1.3", "<b>Deelnemer:</b> de natuurlijke persoon die de coaching, loopbaanbegeleiding of het gesprek daadwerkelijk ontvangt. Bij particuliere opdrachten zijn Opdrachtgever en Deelnemer dezelfde persoon.")
    article("1.4", "<b>Coach:</b> de zelfstandige professional die is aangesloten bij het netwerk van Vizier op Scherp en die de begeleiding uitvoert.")
    article("1.5", "<b>Consument:</b> de Opdrachtgever die een natuurlijke persoon is en niet handelt in de uitoefening van een beroep of bedrijf.")
    article("1.6", "<b>Overeenkomst:</b> iedere overeenkomst tussen Vizier op Scherp en Opdrachtgever, waaronder losse coachtrajecten, rondes proactieve loopbaangesprekken, trainingen en coachingpool-jaarafspraken.")
    article("1.7", "<b>Training:</b> een training, workshop of andere groepsbijeenkomst die op een overeengekomen datum plaatsvindt.")
    article("1.8", "<b>Gedragscode:</b> de Gedragscode van Noloc, de beroepsvereniging voor loopbaanprofessionals en jobcoaches, die Vizier op Scherp als leidraad hanteert voor de beroepsuitoefening binnen haar netwerk.")

    heading("Artikel 2. Toepasselijkheid")
    article("2.1", "Deze voorwaarden zijn van toepassing op alle offertes, aanbiedingen en Overeenkomsten van Vizier op Scherp.")
    article("2.2", "Vizier op Scherp verklaart deze voorwaarden in haar offertes en opdrachtbevestigingen van toepassing en stelt ze daarbij ter beschikking, in elk geval door verzending per e-mail of door verwijzing naar de vindplaats op vizieropscherp.nl. Op verzoek sturen wij ze kosteloos toe.")
    article("2.3", "Afwijkingen van deze voorwaarden gelden alleen als ze schriftelijk zijn overeengekomen. Bij strijdigheid tussen deze voorwaarden en een Overeenkomst gaat de Overeenkomst voor.")
    article("2.4", "De toepasselijkheid van inkoop- of andere voorwaarden van Opdrachtgever wordt uitdrukkelijk van de hand gewezen, tenzij schriftelijk anders is overeengekomen.")
    article("2.5", "Voor trajecten die worden uitgevoerd in opdracht van UWV gelden in aanvulling op deze voorwaarden de afspraken en voorwaarden van UWV. Bij strijdigheid gaan de afspraken met UWV voor.")

    heading("Artikel 3. Offertes en totstandkoming")
    article("3.1", "Offertes van Vizier op Scherp zijn vrijblijvend en 30 dagen geldig, tenzij anders vermeld. Ze zijn gebaseerd op de informatie die Opdrachtgever heeft verstrekt.")
    article("3.2", "Een Overeenkomst komt tot stand door schriftelijke of digitale aanvaarding van de offerte (waaronder per e-mail), door ondertekening van een opdrachtbevestiging, of doordat Vizier op Scherp op verzoek van Opdrachtgever met de uitvoering is begonnen.")

    heading("Artikel 4. Uitvoering van de dienstverlening")
    article("4.1", "Vizier op Scherp voert de Overeenkomst zorgvuldig en professioneel uit, naar beste inzicht en vermogen en overeenkomstig de eisen van goed vakmanschap. Op Vizier op Scherp rust een inspanningsverplichting, geen resultaatsverplichting: de uitkomst van coaching en loopbaanbegeleiding hangt mede af van de inzet van de Deelnemer en van omstandigheden buiten de invloed van Vizier op Scherp.")
    article("4.2", "De aangesloten Coaches zijn gecertificeerd en aangesloten bij een erkende beroepsvereniging of kwaliteitsregister, zoals Noloc, NOBCO of een vergelijkbaar register, en werken volgens de daarbij behorende beroeps- en gedragscodes.")
    article("4.3", "Vizier op Scherp hanteert daarnaast de Gedragscode als leidraad voor de beroepsuitoefening binnen haar gehele netwerk. Alle Coaches werken volgens de uitgangspunten van deze code, ook wanneer zij zelf niet bij Noloc zijn aangesloten. Waar een Coach is aangesloten bij een beroepsvereniging of kwaliteitsregister, geldt de gedragscode van die vereniging daarnaast rechtstreeks voor die Coach.")
    article("4.4", "Coaching en loopbaanbegeleiding zijn geen (para)medische, psychologische of psychotherapeutische behandeling en vervangen die ook niet. De Deelnemer blijft zelf verantwoordelijk voor zijn of haar keuzes, gezondheid en welzijn. Als de vraag van de Deelnemer buiten de reikwijdte van de dienstverlening valt, verwijst Vizier op Scherp zorgvuldig door.")
    article("4.5", "Vizier op Scherp mag de inhoud en vorm van de begeleiding in overleg aanpassen als dat de kwaliteit of het doel van het traject ten goede komt.")

    heading("Artikel 5. Inzet van coaches")
    article("5.1", "Vizier op Scherp voert de dienstverlening uit met zelfstandige Coaches uit haar netwerk. Vizier op Scherp blijft daarbij de contractspartij en het aanspreekpunt van Opdrachtgever.")
    article("5.2", "De Deelnemer maakt voorafgaand aan het traject kennis met de voorgestelde Coach. Als de samenwerking tussen Deelnemer en Coach niet goed verloopt, stelt Vizier op Scherp kosteloos een andere Coach voor.")
    article("5.3", "Bij ziekte of uitval van een Coach zorgt Vizier op Scherp in overleg voor passende vervanging of een aangepaste planning.")
    article("5.4", "De toepasselijkheid van de artikelen 7:404 en 7:407 lid 2 van het Burgerlijk Wetboek is uitgesloten.")

    heading("Artikel 6. Verplichtingen van Opdrachtgever en Deelnemer")
    article("6.1", "Opdrachtgever en Deelnemer verstrekken tijdig de informatie die voor een goede uitvoering van de Overeenkomst nodig is, en melden relevante wijzigingen zo snel mogelijk.")
    article("6.2", "De Deelnemer verschijnt op de geplande afspraken of zegt deze tijdig af volgens artikel 10.")
    article("6.3", "Vinden gesprekken plaats op locatie van Opdrachtgever, dan zorgt Opdrachtgever voor een geschikte, rustige gespreksruimte waarin vertrouwelijk gesproken kan worden.")

    heading("Artikel 7. Vertrouwelijkheid, terugkoppeling en persoonsgegevens")
    article("7.1", "Partijen gaan vertrouwelijk om met alle informatie die zij in het kader van de Overeenkomst over elkaar verkrijgen.")
    article("7.2", "De inhoud van de gesprekken tussen Deelnemer en Coach is vertrouwelijk. Aan Opdrachtgever wordt uitsluitend op procesniveau teruggekoppeld: deelname, voortgang in algemene zin en afronding. Inhoudelijke informatie wordt alleen gedeeld met voorafgaande, uitdrukkelijke instemming van de Deelnemer.")
    article("7.3", "Rapportages over rondes proactieve loopbaangesprekken zijn geaggregeerd en niet herleidbaar tot individuele deelnemers.")
    article("7.4", "De vertrouwelijkheid geldt niet voor zover een wettelijke plicht tot bekendmaking bestaat, of als er een situatie is waarin de veiligheid van de Deelnemer of van anderen acuut in het geding is. In dat geval handelt de Coach zorgvuldig en volgens de Gedragscode en de beroepscode waaraan hij of zij gebonden is.")
    article("7.5", "Vizier op Scherp is verwerkingsverantwoordelijke voor de persoonsgegevens die in het kader van de Overeenkomst worden verwerkt. De Coaches verwerken persoonsgegevens uitsluitend in opdracht en volgens de instructies van Vizier op Scherp; met elke Coach is daartoe een verwerkersovereenkomst gesloten.")
    article("7.6", "Voor de verwerking van persoonsgegevens geldt de <a href='https://vizieropscherp.nl/privacyverklaring' color='#1F3D3B'><u>privacyverklaring</u></a> van Vizier op Scherp, gepubliceerd op vizieropscherp.nl.")

    heading("Artikel 8. Tarieven")
    article("8.1", "Alle tarieven zijn exclusief btw, tenzij anders vermeld. Aan Consumenten worden prijzen inclusief btw gecommuniceerd.")
    article("8.2", "Vizier op Scherp mag haar tarieven jaarlijks per 1 januari aanpassen. Voor lopende Overeenkomsten met een vaste prijs geldt de overeengekomen prijs.")
    article("8.3", "Reis- en locatiekosten worden alleen in rekening gebracht als dat vooraf is afgesproken.")

    heading("Artikel 9. Facturering en betaling")
    article("9.1", "Facturering verloopt via Vizier op Scherp, ook wanneer de begeleiding door een aangesloten Coach wordt uitgevoerd.")
    article("9.2", "De betalingstermijn is 14 dagen na factuurdatum, tenzij anders overeengekomen.")
    article("9.3", "Blijft betaling uit, dan ontvangt Opdrachtgever eerst een betalingsherinnering. Een Consument ontvangt een kosteloze aanmaning met een termijn van 14 dagen voordat incassokosten in rekening worden gebracht. Bij uitblijvende betaling zijn de wettelijke (handels)rente en de wettelijke buitengerechtelijke incassokosten verschuldigd.")
    article("9.4", "Bij aanhoudende wanbetaling mag Vizier op Scherp de dienstverlening opschorten, nadat Opdrachtgever daarop schriftelijk is gewezen en een redelijke termijn heeft gekregen om alsnog te betalen.")

    heading("Artikel 10. Verzetten en annuleren van afspraken en trainingen")
    article("10.1", "Een geplande individuele afspraak kan tot 48 uur van tevoren kosteloos worden verzet of geannuleerd.")
    article("10.2", "Bij afzegging binnen 48 uur voor de afspraak, of bij niet verschijnen zonder bericht, wordt het volledige tarief van de afspraak in rekening gebracht. Binnen een traject met een vast aantal gesprekken geldt de afspraak dan als genoten.")
    article("10.3", "Voor annulering van een Training door Opdrachtgever geldt de volgende regeling, berekend over de overeengekomen prijs van de Training:")
    story.extend(bullets([
        "tot 8 weken voor de geplande datum: kosteloos;",
        "tussen 8 en 4 weken voor de geplande datum: 50%;",
        "tussen 4 en 2 weken voor de geplande datum: 75%;",
        "binnen 2 weken voor de geplande datum: 100%.",
    ], styles))
    article("10.4", "Verplaatsing van een Training naar een andere datum geldt niet als annulering wanneer dit in onderling overleg gebeurt; al gemaakte kosten kunnen daarbij worden doorbelast.")
    article("10.5", "Bij overmacht, zoals plotselinge ziekte, zoeken partijen in redelijkheid samen naar een passende oplossing.")
    article("10.6", "Voor afspraken binnen UWV-trajecten gelden daarnaast de afspraken die met UWV zijn gemaakt.")

    heading("Artikel 11. Annulering en tussentijdse beëindiging van opdrachten")
    article("11.1", "Annuleert Opdrachtgever een Overeenkomst vóór aanvang, dan worden de al gemaakte kosten en de al verrichte voorbereiding in rekening gebracht.")
    article("11.2", "Bij tussentijdse beëindiging is Opdrachtgever de vergoeding verschuldigd voor het al uitgevoerde deel van de Overeenkomst, waaronder de intake en voorbereiding.")
    article("11.3", "Heeft een Consument een pakketprijs vooruitbetaald, dan wordt bij tussentijdse beëindiging het niet-genoten deel naar evenredigheid gerestitueerd, onder aftrek van het al uitgevoerde deel.")
    article("11.4", "De Deelnemer kan de begeleidingsrelatie op ieder moment beëindigen, met inachtneming van de hierover gemaakte afspraken en van dit artikel.")
    article("11.5", "Vizier op Scherp mag de Overeenkomst beëindigen als voortzetting in redelijkheid niet van haar kan worden gevergd, bijvoorbeeld bij het herhaaldelijk niet nakomen van afspraken door Opdrachtgever of Deelnemer, of als het doel van de begeleiding redelijkerwijs niet meer te bereiken is. Vizier op Scherp deelt dat besluit schriftelijk en onderbouwd mee en brengt alleen het al uitgevoerde deel in rekening.")

    heading("Artikel 12. Coachingpool-jaarafspraken")
    article("12.1", "Voor een coachingpool-jaarafspraak worden looptijd, omvang, prijsafspraken, verlenging en opzegging vastgelegd in de betreffende Overeenkomst. Die afspraken gaan voor op deze voorwaarden.")
    article("12.2", "Deze voorwaarden blijven van toepassing op alles wat in de jaarafspraak niet is geregeld.")

    heading("Artikel 13. Bedenktijd voor Consumenten")
    article("13.1", "Sluit een Consument de Overeenkomst op afstand (bijvoorbeeld via e-mail, telefoon of de website), dan geldt een wettelijke bedenktijd van 14 dagen na totstandkoming. Binnen die termijn kan de Consument de Overeenkomst zonder opgave van redenen herroepen.")
    article("13.2", "Herroepen kan met een bericht aan <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a> of met het modelformulier voor herroeping dat als bijlage bij deze voorwaarden is opgenomen. Het gebruik van het formulier is niet verplicht; elke ondubbelzinnige verklaring volstaat. Vizier op Scherp bevestigt de ontvangst van een herroeping onverwijld.")
    article("13.3", "Wil de Consument dat de dienstverlening al tijdens de bedenktijd start, dan verzoekt hij daar uitdrukkelijk om. Herroept de Consument daarna alsnog, dan is een evenredige vergoeding verschuldigd voor het deel dat al is geleverd.")
    article("13.4", "Het herroepingsrecht vervalt als de Overeenkomst binnen de bedenktijd volledig is uitgevoerd, met uitdrukkelijke voorafgaande instemming van de Consument en nadat deze heeft verklaard afstand te doen van het herroepingsrecht.")
    article("13.5", "Bij herroeping betaalt Vizier op Scherp reeds ontvangen bedragen, onder aftrek van een eventuele evenredige vergoeding als bedoeld in 13.3, binnen 14 dagen terug.")

    heading("Artikel 14. UWV-trajecten")
    article("14.1", "Werkfit- en Naar Werk-trajecten worden uitgevoerd in opdracht van UWV. Voor de Deelnemer zijn aan deze trajecten geen kosten verbonden.")
    article("14.2", "Op deze trajecten zijn de voorwaarden, rapportageafspraken en kwaliteitseisen van UWV van toepassing. Deze voorwaarden gelden aanvullend, voor zover ze daarmee niet in strijd zijn.")

    heading("Artikel 15. Intellectueel eigendom")
    article("15.1", "Alle rechten op materialen van Vizier op Scherp, waaronder werkboeken, leidraden, formats, modellen en rapportages, blijven bij Vizier op Scherp of haar licentiegevers.")
    article("15.2", "Deelnemer en Opdrachtgever mogen deze materialen gebruiken voor het doel waarvoor ze zijn verstrekt. Verspreiding buiten de eigen organisatie of commercieel gebruik is alleen toegestaan met voorafgaande schriftelijke toestemming van Vizier op Scherp.")

    heading("Artikel 16. Aansprakelijkheid")
    article("16.1", "Vizier op Scherp is niet aansprakelijk voor indirecte schade, waaronder gevolgschade, gederfde winst, gemiste besparingen en schade door bedrijfsstagnatie.")
    article("16.2", "Iedere aansprakelijkheid van Vizier op Scherp is beperkt tot het bedrag dat Opdrachtgever voor de betreffende Overeenkomst aan Vizier op Scherp heeft betaald, en bij duurovereenkomsten tot de vergoeding over de laatste drie maanden. Is de aansprakelijkheid gedekt door een verzekering van Vizier op Scherp, dan is de aansprakelijkheid beperkt tot het bedrag dat de verzekeraar in het betreffende geval uitkeert.")
    article("16.3", "De beperkingen in dit artikel gelden niet bij opzet of bewuste roekeloosheid van Vizier op Scherp, en niet voor schade door dood of lichamelijk letsel. Voor Consumenten gelden de beperkingen alleen voor zover de wet dat toestaat.")
    article("16.4", "Vorderingen en verweren die zijn gegrond op de stelling dat Vizier op Scherp is tekortgeschoten, vervallen door verloop van zes maanden na het einde van de Overeenkomst waarop zij betrekking hebben. Voor de Consument is deze termijn twaalf maanden.")

    heading("Artikel 17. Overmacht")
    article("17.1", "Bij overmacht worden de verplichtingen van Vizier op Scherp opgeschort zolang de overmacht duurt. Onder overmacht valt iedere omstandigheid buiten de invloed van Vizier op Scherp waardoor nakoming redelijkerwijs niet kan worden gevergd, zoals ziekte zonder vervangingsmogelijkheid, storingen bij leveranciers of overheidsmaatregelen.")
    article("17.2", "Duurt de overmacht langer dan 60 dagen, dan mogen beide partijen de Overeenkomst schriftelijk beëindigen voor het nog niet uitgevoerde deel, zonder verplichting tot schadevergoeding. Het al uitgevoerde deel wordt afgerekend.")

    heading("Artikel 18. Klachten")
    article("18.1", "Partijen streven ernaar ontevredenheid zo snel mogelijk bespreekbaar te maken en samen op te lossen.")
    article("18.2", "Een formele klacht over de dienstverlening of de factuur wordt schriftelijk gemeld via <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>, zo spoedig mogelijk en uiterlijk binnen 21 dagen nadat het handelen of nalaten waarop de klacht ziet zich voordeed, dan wel binnen 21 dagen nadat dit redelijkerwijs kon worden geconstateerd.")
    article("18.3", "Vizier op Scherp bevestigt de ontvangst van een klacht binnen één week en geeft uiterlijk drie weken daarna een onderbouwde schriftelijke reactie. Klachten worden vertrouwelijk behandeld en geregistreerd.")
    article("18.4", "Acht Vizier op Scherp de klacht terecht, dan doet zij, met inachtneming van wat in artikel 16 en 17 is bepaald, een voorstel voor herstel of compensatie.")
    article("18.5", "Betreft de klacht het handelen van een Coach die is aangesloten bij een beroepsvereniging of kwaliteitsregister, dan kan de klacht na de afhandeling door Vizier op Scherp ook worden voorgelegd aan de klachtinstantie van die vereniging. Voor Coaches die zijn aangesloten bij Noloc is dat de Raad voor Klachtenbehandeling van Noloc; voor Coaches die zijn aangesloten bij NOBCO geldt de klachtenprocedure van die vereniging. Deze regelingen zien op het handelen van de betrokken Coach.")
    article("18.6", "Is de betrokken Coach niet bij een beroepsvereniging of kwaliteitsregister aangesloten, dan toetst Vizier op Scherp de klacht aan dezelfde maatstaf, namelijk de uitgangspunten van de Gedragscode als bedoeld in artikel 4.3.")
    article("18.7", "Een klacht schort de betalingsverplichting niet op, behoudens de wettelijke rechten van de Consument.")

    heading("Artikel 19. Wijziging van deze voorwaarden")
    article("19.1", "Vizier op Scherp mag deze voorwaarden wijzigen. Op lopende Overeenkomsten blijft de versie van toepassing die gold bij het sluiten van de Overeenkomst, tenzij de wijziging redelijk is en tijdig is aangekondigd. Een Consument mag de Overeenkomst opzeggen als een wijziging voor hem of haar een wezenlijke verzwaring betekent.")

    heading("Artikel 20. Toepasselijk recht en geschillen")
    article("20.1", "Op alle Overeenkomsten is Nederlands recht van toepassing.")
    article("20.2", "Geschillen worden voorgelegd aan de rechtbank Noord-Holland, locatie Haarlem, tenzij de wet dwingend anders bepaalt. Een Consument mag binnen een maand nadat Vizier op Scherp zich op deze bepaling beroept, kiezen voor de volgens de wet bevoegde rechter.")

    story.append(Spacer(1, 5 * mm))
    story.append(p("Bijlage: Modelformulier voor herroeping", styles, "h2"))
    story.append(Spacer(1, 2 * mm))
    story.append(p("Dit formulier alleen invullen en terugsturen als u de overeenkomst wilt herroepen. Gebruik van dit formulier is niet verplicht; een eigen, ondubbelzinnig bericht volstaat ook.", styles, "form_intro"))
    address = [
        p("<b>Aan:</b>", styles),
        p("<b>Vizier op Scherp</b><br/>Klein Heiligland 84, 2011 EJ Haarlem<br/><a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>", styles),
        p("Ik deel u hierbij mede dat ik onze overeenkomst betreffende de levering van de volgende dienst herroep:", styles),
    ]
    form_fields = [
        FormLine("Omschrijving van de dienst"),
        FormLine("Datum waarop de overeenkomst is gesloten"),
        FormLine("Naam consument"),
        FormLine("Adres consument"),
        FormLine("Datum"),
        FormLine("Handtekening consument (alleen als dit formulier op papier wordt ingediend)"),
    ]
    form_table = Table([[address + form_fields]], colWidths=[CONTENT_WIDTH])
    form_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LINNEN),
        ("BOX", (0, 0), (-1, -1), 0.7, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(form_table)
    return story


def build_privacy(styles):
    story = title_block("Privacyverklaring<span color='#CFA24E'>.</span>", "Versie 1.4, november 2026", styles)
    story.append(p("Vizier op Scherp organiseert loopbaancoaching voor werkgevers en hun medewerkers, voor particulieren en voor mensen die via UWV een traject volgen. Daarbij verwerken wij persoonsgegevens. In deze verklaring lees je welke gegevens dat zijn, waarvoor we ze gebruiken, waar ze vandaan komen, met wie we ze delen en welke rechten je hebt. We schrijven in de je-vorm; de verklaring geldt vanzelfsprekend ook voor zakelijke contactpersonen.", styles))

    def h2(text):
        story.append(p(text, styles, "h2"))

    def h3(text):
        story.append(p(text, styles, "h3"))

    def para(text):
        story.append(p(text, styles))

    h2("1. Wie zijn wij")
    para("Vizier op Scherp is verantwoordelijk voor de verwerking van persoonsgegevens zoals beschreven in deze verklaring (de “verwerkingsverantwoordelijke” in de zin van de AVG).")
    address = Table([[p("<b>Vizier op Scherp</b><br/>Klein Heiligland 84, 2011 EJ Haarlem<br/>IJsbaanpad 9, 1076 CV Amsterdam<br/>KvK 81088701<br/>E-mail: <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a><br/>Telefoon: <a href='tel:+31202146466' color='#1F3D3B'><u>020 214 64 66</u></a>", styles)]], colWidths=[CONTENT_WIDTH])
    address.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LINNEN),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(address)
    story.append(Spacer(1, 3 * mm))
    para("Wij hebben geen Functionaris Gegevensbescherming aangesteld en zijn daartoe ook niet verplicht. Vragen over privacy kun je stellen via <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>.")

    h2("2. Van wie verwerken wij gegevens")
    para("Wij verwerken persoonsgegevens van:")
    story.extend(bullets([
        "bezoekers van onze website;",
        "mensen die contact met ons opnemen via het formulier, e-mail, telefoon of WhatsApp;",
        "deelnemers aan coaching en loopbaanbegeleiding (particulier of via een werkgever);",
        "contactpersonen bij opdrachtgevers;",
        "mensen die via UWV een Werkfit- of Naar Werk-traject volgen;",
        "coaches en professionals die zich bij ons netwerk (willen) aansluiten.",
    ], styles))

    h2("3. Welke gegevens wij verwerken, waarvoor en op welke grondslag")
    h3("Als je contact met ons opneemt")
    para("<b>Gegevens:</b> je naam, e-mailadres, telefoonnummer (als je dat geeft), in welke hoedanigheid je contact opneemt (voor jezelf, namens een medewerker, voor een organisatie of via UWV) en de inhoud van je bericht.")
    para("<b>Doel:</b> je vraag beantwoorden, een kennismakingsgesprek plannen en het contact opvolgen.")
    para("<b>Grondslag:</b> ons gerechtvaardigd belang om te reageren op jouw verzoek en, als het contact tot een overeenkomst leidt, de voorbereiding van die overeenkomst.")
    para("<b>Bewaartermijn:</b> maximaal 12 maanden na het laatste contact. Leidt het contact tot een traject of opdracht, dan bewaren we de gegevens als onderdeel van dat dossier.")
    para("Neem je contact op via WhatsApp, dan verloopt dat bericht via de dienst van WhatsApp (Meta). Op dat berichtenverkeer is ook het privacybeleid van WhatsApp van toepassing.")

    h3("Als je deelneemt aan een coachtraject")
    para("<b>Gegevens:</b> je naam en contactgegevens, informatie over je werk en loopbaan (zoals je functie, werkgever en cv), de informatie uit de intake, de doelen en werkafspraken van het traject, de aantekeningen die je coach maakt voor jouw begeleiding, en de evaluatie na afloop.")
    para("<b>Doel:</b> het uitvoeren van je traject: intake, matching met een passende coach, begeleiding, evaluatie en afronding. Daarnaast gebruiken we gegevens voor kwaliteitsbewaking binnen ons netwerk en voor de administratie en facturatie.")
    para("<b>Grondslag:</b> de uitvoering van de overeenkomst. Willen we een citaat uit jouw evaluatie gebruiken, dan vragen we daarvoor altijd eerst je toestemming.")
    para("<b>Bewaartermijn:</b> het inhoudelijke dossier bewaren we tot twee jaar na afronding van het traject; daarna wordt het verwijderd of geanonimiseerd. Administratieve gegevens zoals offertes en facturen bewaren we zeven jaar vanwege de wettelijke bewaarplicht.")

    h3("Als je contactpersoon bent bij een opdrachtgever")
    para("<b>Gegevens:</b> je naam, functie, zakelijke contactgegevens en onze correspondentie en afspraken.")
    para("<b>Doel:</b> het uitvoeren en beheren van de opdracht, relatiebeheer en facturatie.")
    para("<b>Grondslag:</b> de uitvoering van de overeenkomst met jouw organisatie en ons gerechtvaardigd belang bij een goede zakelijke relatie.")
    para("<b>Bewaartermijn:</b> gedurende de zakelijke relatie en tot twee jaar daarna; facturen en offertes zeven jaar vanwege de wettelijke bewaarplicht.")

    h3("Als je via UWV een traject volgt")
    para("<b>Gegevens:</b> de gegevens die UWV met ons deelt of die je zelf met ons deelt, voor zover die nodig zijn voor je traject, en de voortgangsinformatie die wij aan UWV rapporteren.")
    para("<b>Doel:</b> het uitvoeren van je Werkfit- of Naar Werk-traject en het rapporteren aan UWV volgens de afspraken die bij deze trajecten horen.")
    para("<b>Grondslag:</b> de uitvoering van de overeenkomst en de voorwaarden die UWV aan deze trajecten stelt.")
    para("<b>Bewaartermijn:</b> volgens de termijnen die met UWV zijn afgesproken; administratieve gegevens zeven jaar.")
    para("Je coach legt je bij de start van het traject precies uit welke informatie wel en niet met UWV wordt gedeeld, en blijft daarover met je in gesprek.")

    h3("Als je een werkboek of leidraad downloadt of je hele uitslag van de talentenscan bekijkt")
    para("<b>Gegevens:</b> je e-mailadres, je naam als je die invult, en of je het vakje voor e-mail aanvinkt.")
    para("<b>Doel:</b> je toegang geven tot de download of tot je hele uitslag van de talentenscan, en bijhouden wie dat doet. Alleen als je het vakje aanvinkt, mailen we je af en toe met een tip of vervolg. Bij de talentenscan gaat dat over je uitslag of over coaching.")
    para("<b>Grondslag:</b> jouw toestemming. Je vult het formulier zelf in en kiest met een apart vakje of we je mogen mailen. Die toestemming kun je altijd intrekken via de link in elke e-mail of met een bericht aan <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>.")
    para("<b>Bewaartermijn:</b> heb je het vakje aangevinkt, dan bewaren we je gegevens tot je je afmeldt. Zonder vinkje bewaren we ze maximaal 12 maanden.")

    h3("Als je de talentenscan invult")
    para("Je antwoorden blijven in je eigen browser. Ze worden niet naar ons verstuurd en je hebt geen account nodig. We tellen alleen hoeveel mensen de scan starten en afronden. Daarbij bewaren we alleen of de scan is gestart of afgerond en wanneer, zonder naam, IP-adres of cookie. Je drie sterkste gebieden zie je meteen. Voor je hele uitslag vul je je e-mailadres in. Daarvoor geldt wat hierboven staat. Je antwoorden en je uitslag sturen we niet mee.")

    h3("Als je onze website bezoekt")
    para("Met jouw toestemming meten we hoe onze website wordt gebruikt. Zie hierover paragraaf 10.")

    h2("4. Waar je gegevens vandaan komen")
    para("De meeste gegevens krijgen we rechtstreeks van jou: via het contactformulier, in een gesprek, per e-mail of telefoon, of tijdens je traject.")
    para("Soms krijgen we gegevens van iemand anders:")
    story.extend(bullets([
        "<b>Van je werkgever of opdrachtgever</b>, als die jouw traject regelt en betaalt. Het gaat dan om je naam, contactgegevens, functie en de aanleiding voor het traject in algemene zin.",
        "<b>Van UWV</b>, als je via UWV een Werkfit- of Naar Werk-traject volgt. Het gaat dan om de gegevens die UWV nodig acht voor de opdracht, zoals je contactgegevens en de opdrachtomschrijving.",
    ], styles))
    para("In beide gevallen leggen we bij de start van het traject uit welke informatie we hebben ontvangen en wat we ermee doen. Wij verzamelen geen persoonsgegevens uit openbare bronnen om er profielen mee op te bouwen.")

    h2("5. Moet je je gegevens geven?")
    para("Je bent nooit verplicht ons gegevens te geven, maar sommige gegevens hebben we simpelweg nodig:")
    story.extend(bullets([
        "<b>Voor een coachtraject</b> hebben we je naam, contactgegevens en de informatie uit de intake nodig. Zonder die gegevens kunnen we geen coach matchen en het traject niet uitvoeren.",
        "<b>Voor een offerte of factuur</b> hebben we de zakelijke gegevens van je organisatie nodig. Zonder die gegevens kunnen we geen overeenkomst sluiten of factureren.",
        "<b>Voor een UWV-traject</b> hebben we de gegevens nodig die UWV voor de uitvoering en rapportage vraagt.",
        "<b>Voor een werkboek, leidraad, je hele uitslag van de talentenscan of onze e-mails</b> is het geven van je gegevens vrijwillig. Geef je ze niet, dan kun je het document niet downloaden of je hele uitslag niet bekijken, maar verder heeft dat geen gevolgen. De talentenscan zelf kun je altijd invullen, en je drie sterkste gebieden zie je zonder gegevens te geven.",
    ], styles))
    para("Wat je in de gesprekken zelf deelt, bepaal je altijd zelf.")

    h2("6. Bijzondere persoonsgegevens")
    para("In coaching kan gezondheid ter sprake komen, bijvoorbeeld bij terugkeer na een periode van ziekte of in een UWV-traject. Wij verwerken zulke gevoelige gegevens alleen als jij ze zelf deelt en alleen voor zover dat nodig is voor je begeleiding. Waar de wet dat vraagt, doen we dit op basis van jouw uitdrukkelijke toestemming. Je coach legt alleen vast wat voor het traject nodig is.")

    h2("7. Terugkoppeling aan je werkgever")
    para("Betaalt je werkgever jouw traject, dan koppelen wij uitsluitend op procesniveau terug: of het traject is gestart, of het loopt en wanneer het is afgerond. De inhoud van je gesprekken delen wij nooit met je werkgever. Deze afspraak leggen we bij de start van het traject expliciet vast, met jou en met je werkgever.")
    para("Bij een ronde proactieve loopbaangesprekken ontvangt de werkgever een geaggregeerde rapportage over terugkerende thema’s. Die rapportage is niet herleidbaar tot individuele deelnemers.")

    h2("8. Met wie delen wij gegevens")
    story.extend(bullets([
        "<b>De coach die jou begeleidt.</b> Onze coaches zijn zelfstandige professionals die jouw begeleiding in opdracht van Vizier op Scherp uitvoeren. Zij verwerken je gegevens uitsluitend voor jouw traject en volgens onze instructies; met elke coach sluiten wij daarvoor een verwerkersovereenkomst. Daarnaast werkt ons hele netwerk volgens de uitgangspunten van de Gedragscode van Noloc, ook wanneer een coach zelf niet bij Noloc is aangesloten. Vertrouwelijkheid is daarin een kernpunt.",
        "<b>UWV</b>, alleen als je een UWV-traject volgt, en alleen de voortgangsinformatie die daarvoor nodig is.",
        "<b>Leveranciers die ons ondersteunen</b>, zoals onze e-mail- en documentomgeving (Google Workspace), onze websitehost en formulierverwerking, onze boekingsagenda en onze boekhouder. Met partijen die in onze opdracht persoonsgegevens verwerken sluiten wij verwerkersovereenkomsten.",
    ], styles))
    para("Wij verkopen nooit persoonsgegevens. Alleen met jouw toestemming delen we gegevens met Google voor het meten van advertenties (zie paragraaf 10).")

    h2("9. Doorgifte buiten de Europese Economische Ruimte")
    para("Sommige van onze leveranciers, zoals Google, verwerken gegevens deels buiten de Europese Economische Ruimte. Dat gebeurt alleen met passende waarborgen, zoals een adequaatheidsbesluit van de Europese Commissie (bijvoorbeeld het EU-VS Data Privacy Framework) of de Europese standaardcontractbepalingen.")

    h2("10. Cookies")
    para("Onze website gebruikt functionele en technisch noodzakelijke cookies om de site goed te laten werken. Daarvoor vragen we geen toestemming.")
    para("Daarnaast gebruiken we Google Tag Manager. Alleen als jij daar toestemming voor geeft, plaatsen we daarmee cookies voor websitestatistieken (Google Analytics) en, als je ook advertenties toestaat, voor het meten van onze advertenties (Google Ads). Zonder toestemming plaatsen we deze cookies niet. Google ontvangt dan alleen beperkte, technische signalen zonder cookies.")
    para("Je kiest zelf via de cookiebanner en kunt je keuze altijd aanpassen via Cookie-instellingen onderaan elke pagina. We bewaren je keuze 12 maanden in je browser; daarna vragen we het opnieuw.")
    para("Daarnaast bewaart je browser een paar dingen op je eigen apparaat: je voortgang in de talentenscan, zodat je later verder kunt, en na het invullen van het formulier je e-mailadres en wat je al hebt ontgrendeld, zodat je die gegevens niet opnieuw hoeft in te vullen. Dit is functionele opslag en wordt niet naar ons verstuurd.")
    h3("Bezoekstatistieken zonder cookies")
    para("Lovable meet bezoeken aan onze website zonder cookies, slaat hiervoor niets op je apparaat op, bewaart geen IP-adressen en identificeert bezoekers niet. Lovable verzamelt deze gegevens voor ons. In <a href='https://lovable.dev/privacy' color='#1F3D3B'><u>de privacyverklaring van Lovable</u></a> lees je hoe Lovable daarmee omgaat.")
    para("Deze statistieken bevatten de bezochte pagina’s, waar bezoekers vandaan kwamen, hun land, browser, besturingssysteem en type apparaat, hoe lang ze blijven, hoe snel pagina’s laden en fouten. Gedetailleerde gegevens worden 90 dagen bewaard en dagelijkse samenvattingen een jaar.")
    para("Klikken op knoppen en links worden pas gemeten nadat je statistieken toestaat. Geeft je browser het privacysignaal Global Privacy Control door, dan worden klikken nooit gemeten, ook niet na toestemming. Paginaweergaven, tijd op de pagina, laadsnelheid en fouten worden voor iedere bezoeker geregistreerd, zonder cookies en zonder iemand te identificeren.")
    h3("Google en onze boekingsagenda")
    para("Google ontvangt bij toegestane statistiek- en advertentiecookies gegevens over bezoeken, interacties, apparaat en browser en advertentiemetingen. Deze cookies kunnen een browser herkennen. Zonder toestemming kunnen beperkte technische signalen zonder cookies naar Google worden gestuurd. Lees meer over de verwerking door Google in <a href='https://business.safety.google/privacy/' color='#1F3D3B'><u>het privacybeleid van Google</u></a>.")
    para("Op de kennismakingspagina gebruiken we de agenda van Cal.com. Bij het laden ontvangt Cal.com technische verbindingsgegevens, zoals je IP-adres en browserinformatie. Als je een afspraak maakt, ontvangt Cal.com je ingevulde contactgegevens en de afspraakgegevens om de boeking te verwerken. De agenda kan functionele opslag gebruiken. Lees hierover <a href='https://cal.com/privacy' color='#1F3D3B'><u>het privacybeleid van Cal.com</u></a>. Het contactformulier en het downloadformulier worden via Lovable Cloud verwerkt; welke gegevens en bewaartermijnen daarbij horen, staat in paragraaf 3.")

    h2("11. Geautomatiseerde besluitvorming")
    para("Wij nemen geen besluiten over jou op basis van geautomatiseerde verwerking of profilering.")

    h2("12. Beveiliging")
    para("Wij nemen passende technische en organisatorische maatregelen om je gegevens te beschermen. Denk aan beveiligde verbindingen (https), toegangsbeveiliging en tweestapsverificatie op onze systemen, duidelijke afspraken met coaches en leveranciers, en het beperken van toegang tot degenen die de gegevens nodig hebben. Wij houden een register bij van onze verwerkingen. Bij een (vermoeden van een) datalek handelen wij zorgvuldig en melden wij dit waar nodig bij de Autoriteit Persoonsgegevens en bij jou.")

    h2("13. Overzicht bewaartermijnen")
    table_data = [
        [p("Gegevens", styles, "table_header"), p("Bewaartermijn", styles, "table_header")],
        [p("Contactaanvragen zonder vervolg", styles, "small"), p("Maximaal 12 maanden na laatste contact", styles, "small")],
        [p("Inhoudelijk coachdossier", styles, "small"), p("Tot 2 jaar na afronding van het traject", styles, "small")],
        [p("UWV-trajectgegevens", styles, "small"), p("Volgens de afspraken met UWV", styles, "small")],
        [p("Offertes, facturen en administratie", styles, "small"), p("7 jaar (wettelijke bewaarplicht)", styles, "small")],
        [p("Gegevens voor downloads en updates", styles, "small"), p("Met vinkje tot afmelding, zonder vinkje maximaal 12 maanden", styles, "small")],
    ]
    table = Table(table_data, colWidths=[68 * mm, CONTENT_WIDTH - 68 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PETROL),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("BACKGROUND", (0, 1), (-1, -1), LINNEN),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [LINNEN, WHITE]),
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(table)

    h2("14. Jouw rechten")
    para("Je hebt het recht om:")
    story.extend(bullets([
        "je gegevens in te zien;",
        "onjuiste gegevens te laten corrigeren;",
        "je gegevens te laten verwijderen;",
        "de verwerking te laten beperken;",
        "je gegevens overgedragen te krijgen (dataportabiliteit);",
        "bezwaar te maken tegen een verwerking;",
        "een gegeven toestemming op elk moment in te trekken.",
    ], styles))
    para("Stuur je verzoek naar <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>. We reageren binnen een maand. Om zeker te weten dat we met de juiste persoon spreken, kunnen we vragen om aanvullende informatie ter identificatie; we vragen nooit meer dan daarvoor nodig is. Sommige gegevens moeten wij wettelijk bewaren, zoals facturen. In dat geval leggen we uit wat wel en niet mogelijk is.")

    h2("15. Klacht")
    para("Heb je een klacht over hoe wij met je gegevens omgaan? Laat het ons weten via <a href='mailto:hallo@vizieropscherp.nl' color='#1F3D3B'><u>hallo@vizieropscherp.nl</u></a>; we zoeken graag samen naar een oplossing. Komen we er niet uit, dan heb je het recht een klacht in te dienen bij de Autoriteit Persoonsgegevens (<a href='https://autoriteitpersoonsgegevens.nl' color='#1F3D3B'><u>autoriteitpersoonsgegevens.nl</u></a>).")

    h2("16. Wijzigingen")
    para("Wij kunnen deze privacyverklaring aanpassen, bijvoorbeeld bij nieuwe diensten of gewijzigde regelgeving. De meest recente versie staat altijd op onze website. Deze versie is vastgesteld in november 2026.")
    return story


def main():
    with tempfile.TemporaryDirectory(prefix="vizier-legal-fonts-") as tmp:
        styles = make_styles()
        register_fonts(Path(tmp))
        documents = [
            (
                OUT_DIR / "vizier-op-scherp-algemene-voorwaarden.pdf",
                "Algemene voorwaarden | Vizier op Scherp",
                "Algemene voorwaarden · versie 1.1",
                build_terms(styles),
            ),
            (
                OUT_DIR / "vizier-op-scherp-privacyverklaring.pdf",
                "Privacyverklaring | Vizier op Scherp",
                "Privacyverklaring · versie 1.4",
                build_privacy(styles),
            ),
        ]
        for filename, title, short_title, story in documents:
            doc = LegalDocTemplate(filename, title, short_title, styles)
            doc.build(story)
            print(f"klaar: {filename.relative_to(ROOT)} ({filename.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
