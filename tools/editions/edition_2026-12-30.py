"""HUGINN Daily Brief — édition n° 038, mercredi 30 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-30.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mercredi 30 décembre 2026"
ED = "Édition n° 038"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "038")

HEADLINE = ("Wall Street recule une seconde séance, le dix ans américain atteint 5,06 % à la veille des minutes de la Fed ; la frappe sur Cuba isole Washington")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mercredi 30/12, tôt le matin à Paris : dernières clôtures américaines du mardi 29/12/2026 ; bitcoin : cotation continue, dernier cours lu le 28/12",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Mardi, le S&P 500 a perdu 0,3 % et le Nasdaq 0,6 %, tirés vers le bas par Alphabet et par la remontée des rendements ; le dix ans a clos à 5,06 %. "
         "Les minutes de la Fed paraissent mercredi. La frappe américaine sur La Havane a suscité les condamnations de la Russie, de la Chine, de la France et de l’ONU, tandis que l’Argentine et la Colombie l’ont saluée. "
         "Côté puces, une enquête du ministère de la Justice sur l’accord Nvidia–Groq rappelle que l’antitrust suit l’IA."),
    chart=dict(
        title="Séance du mardi 29/12/2026 : variation des indices américains (%)",
        note=("Variations calculées par HUGINN à partir des clôtures du 28/12 et du 29/12 (AP, Reuters, d’après des extraits). "
              "Extraits de recherche, pages non ouvertes. Pas de photographie."),
        bars=[("Dow Jones", -0.05, INK), ("S&P 500", -0.34, INK), ("Nasdaq Comp.", -0.61, INK)],
        xmin=-1.0, xmax=0.0, step=1.0, decimals=2, signed=True),
    big=dict(value="5,06 %",
             label="Rendement des bons du Trésor américain à dix ans, clôture du mardi 29/12/2026",
             note="Hausse d’environ 2,8 points de base sur la séance (AP)."),
    stories=[
        ("Seconde séance en repli",
         "Alphabet −1,6 %, Netflix −2,4 % ; S&P 500 à 5,5 % de son record d’octobre."),
        ("Cuba : condamnations",
         "Moscou, Pékin, Paris, l’ONU contre ; Buenos Aires et Bogotá pour."),
        ("Nvidia–Groq sous enquête",
         "Le ministère de la Justice examine un accord de 20 Md$ sans rachat."),
    ],
    toc=("Résumé p. 2 · Marchés p. 3 · Économie p. 4 · Géopolitique p. 5 · Technologie et IA p. 6–7 · "
         "Opportunité p. 8 · Concept p. 9 · Perspectives p. 10 · Sources p. 11"),
    band_right=["Analyse éditoriale : ne constitue pas un conseil en investissement.",
                "Résumé exécutif : page 2 · Sources et références : page 11"],
)


def item(n, title, rubric, level, text):
    t = Table([[P(f'<font color="#8E252B">{n}</font>{NB}{NB}{title}', "item_t"),
                [P(rubric, "tag"), P(level, "tag2")]]], colWidths=[FULLW - 62, 62])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, P(text, "bodyl", leftIndent=12, rightIndent=62, spaceAfter=5.5)]


def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


items = []
items += item(1, "Wall Street : deuxième repli consécutif", "Marchés", "probable",
              "Clôtures du 29/12 : S&amp;P 500 7 393,40 (−0,3 %), Nasdaq Composite 24 936,33 (−0,6 %), Dow Jones 50 455,94 (environ −0,1 %). Alphabet −1,6 %, Netflix −2,4 %. L’indice reste à 5,5 % de son sommet d’octobre. " + ref(1, 2, 3, 5))
items += item(2, "Taux : le dix ans à 5,06 %", "Économie", "probable",
              "Le rendement a gagné environ 2,8 points de base, à 5,06 %, la veille de la publication des minutes de la Fed. " + ref(2, 10))
items += item(3, "Fed : minutes attendues mercredi", "Économie", "probable",
              "Les minutes de la réunion de décembre, qui a relevé les taux et laissé entendre d’autres hausses, paraissent mercredi 30/12 ; l’heure n’a pas été lue. " + ref(2, 11))
items += item(4, "Cuba : l’isolement diplomatique de Washington", "Géopolitique", "probable",
              "La Russie, la Chine, la France, le Mexique, le Brésil et l’ONU (Antonio Guterres : « violation du droit international ») condamnent la frappe ; l’Argentine et la Colombie l’applaudissent. Cuba demande une réunion d’urgence du Conseil de sécurité ; aucune réunion n’a été trouvée. " + ref(15, 16, 17, 18))
items += item(5, "Cuba : ce que l’on sait de la frappe", "Géopolitique", "probable",
              "Frappe avant 3 h, heure de La Havane, sur quatre entrepôts liés aux drones ; quatre F-35 et 32 bombes de petit diamètre, selon un média spécialisé. Díaz-Canel parle d’un blessé et de motif fallacieux. Les dégâts ne sont pas vérifiés. Notre édition d’hier évoquait une rupture diplomatique de Cuba : les extraits d’aujourd’hui ne la confirment pas. " + ref(12, 13, 14, 18))
items += item(6, "Nvidia–Groq : le ministère de la Justice enquête", "Technologie", "probable",
              "L’accord de 20 Md$ de décembre 2025, une licence non exclusive assortie de l’embauche de dirigeants de Groq, ferait l’objet d’une demande formelle d’information, selon le New York Times repris par la presse. L’issue n’est pas connue. " + ref(23, 24, 25))
items += item(7, "Puces d’IA : la loi du 1er janvier", "Technologie", "probable",
              "Donald Trump a annoncé le 27/12 qu’il ne signerait pas le texte, qui devient loi le 1er janvier sans sa signature. Aucun développement du 29/12 trouvé. " + ref(21, 22))
items += item(8, "Bitcoin et matières premières", "Marchés", "probable",
              "Bitcoin : environ 48 500 $ le 28/12, −2,3 % sur le jour ; aucun cours du 29/12 fiable trouvé. Or : 3 625,57 $ l’once le 21/12 ; Brent : 90,80 $ le 24/12 ; aucune clôture du 29/12 n’a été lue. " + ref(6, 7, 8, 9))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Édition arrêtée le mercredi 30/12 à 7 h (Paris), avant l’ouverture des marchés européens : les valeurs sont les dernières clôtures disponibles, datées. Aucun conflit d’intérêts identifié sur les sujets traités. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant l’ouverture des marchés", "title"),
              Spacer(0, 2),
              P("Mercredi 30 décembre : des taux à 5 %, une frappe contestée, un accord de puces examiné.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "50 455,94", "≈ −0,05 %", "Clôture mardi 29/12 ; veille " + ref(3, 4, 5)],
    ["S&amp;P 500", "7 393,40", "−0,34 %", "Clôture mardi 29/12 " + ref(1, 3)],
    ["Nasdaq Composite", "24 936,33", "−0,61 %", "Clôture mardi 29/12 " + ref(1, 3)],
    ["Rendement 10 ans (É.-U.)", "5,06 %", "+2,8 pb", "Clôture mardi 29/12 " + ref(2)],
    ["Brent", "90,80 $", "n. d.", "Dernier niveau lu : 24/12 " + ref(9)],
    ["Or (spot)", "3 625,57 $", "n. d.", "Dernier niveau lu : 21/12 " + ref(8)],
    ["Bitcoin", "≈ 48 500 $", "−2,3 %", "Cours du 28/12 " + ref(6, 7)],
], [96, 70, 100, FULLW - 266])

mk_cols = [
    P("Un repli de fin d’année, sans panique", "sub"),
    P("Les trois indices ont reculé pour la deuxième séance de suite. AP et Reuters mettent en avant les valeurs technologiques — Alphabet cède 1,6 % — et la remontée des rendements, alors que la frappe sur Cuba pèse peu. Les variations des indices sont calculées par HUGINN à partir des clôtures publiées ; le recul du Dow est de 0,05 %, arrondi à 0,1 % par AP, et une source indique une variation différente. " + ref(1, 3, 5) + " " + conf("probable")),
    P("Le dix ans au-dessus de 5 %", "sub"),
    P("Le rendement à dix ans a clos à 5,06 %, soit environ 2,8 points de base de plus que lundi soir. Ce niveau, déjà dépassé le 21/12, pèse sur les valorisations des actions de croissance. " + ref(2, 10) + " " + conf("probable")),
    P("Matières premières : angle mort", "sub"),
    P("Aucune clôture du 29/12 n’a été trouvée pour le pétrole, l’or ou le bitcoin : les niveaux ci-contre datent du 21 au 28 décembre. HUGINN préfère un blanc à un chiffre approximatif. " + ref(6, 8, 9) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Deux replis d’affilée : les taux reprennent la main", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : mardi 29 décembre. Les marchés américains seront fermés vendredi 1er janvier.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. « n. d. » : donnée non trouvée. pb : points de base.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un marché qui baisse deux jours de suite avec un dix ans à 5 % <b>réagit d’abord au prix de l’argent ; la géopolitique ne sert, ces jours-ci, que de décor.</b> "
                       "Objection : les volumes de fin d’année sont minces, et deux séances ne font pas une tendance. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["Mer. 30/12", "Minutes de la Fed (réunion de décembre)", "Récit " + ref(2, 11)],
    ["31/12-2/01", "Première trêve de Nouvel An, Ukraine", "Récit " + ref(19)],
    ["01/01/2027", "Entrée en vigueur de la loi sur les puces ; Bourse américaine fermée", "Récit " + ref(21)],
    ["6-8/01", "Seconde trêve annoncée", "Récit " + ref(19)],
    ["26-27/01", "Réunion de la Fed (dates de l’édition précédente)", "Non relu"],
], [56, 112, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Le coût de l’argent d’État", "sub"),
    P("À 5,06 %, le dix ans américain reste au-dessus de 5 % ; le 21/12, il l’avait déjà dépassé et fait reculer l’or. Un tel niveau renchérit le crédit hypothécaire et les emprunts d’entreprises, et réduit la valeur présente des profits lointains. " + ref(2, 8, 10) + " " + conf("probable")),
    P("Fed : ce que les minutes peuvent dire", "sub"),
    P("La réunion de décembre a relevé les taux et laissé entendre d’autres hausses. Les minutes détaillent le débat : combien de membres voulaient aller plus loin, quel poids a l’énergie dans leur lecture de l’inflation. Il s’agit d’un compte rendu, non d’une décision. " + ref(2, 11) + " " + conf("probable")),
    P("Énergie et inflation", "sub"),
    P("Le Brent s’est établi à 90,80 $ le 24/12 après un bond d’environ 10 $ la semaine précédente ; aucune donnée plus récente n’a été lue. Tant que cette prime pèse, la Fed lit l’inflation à travers des prix qu’elle ne contrôle pas. " + ref(9) + " " + conf("probable")),
    cal,
    P("Aucune publication macroéconomique majeure identifiée hors minutes. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Cinq pour cent : le seuil qui change les arbitrages", "title"),
              Spacer(0, 2),
              P("La politique monétaire de janvier se prépare dans un marché obligataire tendu.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un dix ans qui reste au-dessus de 5 % <b>fait de la Fed un acteur secondaire : c’est le marché obligataire qui fixe désormais le rythme de resserrement des conditions financières.</b> "
                       "Objection : le niveau peut refluer vite si les minutes se révèlent moins fermes. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["26/12/2026", "Un navire de guerre américain observé près de Cuba", ref(13)],
    ["28/12/2026", "Frappe américaine sur La Havane, avant 3 h locale", ref(12, 14)],
    ["28/12/2026", "Condamnations : Russie, Chine, France, ONU ; soutien : Argentine, Colombie", ref(16, 17)],
    ["28/12/2026", "Cuba demande une réunion d’urgence du Conseil de sécurité", ref(15)],
    ["À venir", "01/01 : loi sur les puces ; 31/12-2/01 : trêve en Ukraine", ref(19, 21)],
], [76, FULLW - 116, 40])

geo_cols = [
    P("Cuba : une frappe, des récits qui divergent", "sub"),
    P("Selon Al Jazeera et un média spécialiste de l’aviation, la frappe a eu lieu avant 3 h, heure locale, et visé quatre entrepôts liés au programme de drones ; Donald Trump parle d’une « frappe de précision ». Miguel Díaz-Canel affirme n’avoir aucune arme offensive destinée au territoire américain et fait état d’un blessé ; ni le programme allégué ni les dégâts ne sont vérifiés de façon indépendante. " + ref(12, 13, 14, 18) + " " + conf("probable")),
    P("Un camp occidental divisé", "sub"),
    P("Si la Russie, la Chine, la France, le Mexique et le Brésil condamnent, l’Allemagne dit ne pas voir de preuves suffisantes pour justifier la frappe au regard du droit international, tandis que l’Argentine et la Colombie l’approuvent. La Russie et la Chine offrent un soutien diplomatique, sans engagement de défense mutuelle. " + ref(15, 16, 17, 18) + " " + conf("probable")),
    P("Ukraine : les trêves en suspens", "sub"),
    P("Une pause de 48 heures est annoncée du 31/12 au 2/01, une autre du 6 au 8/01 ; la trêve de Noël a donné lieu à des accusations croisées (346 violations ukrainiennes selon Moscou, violations systématiques russes selon DeepState). Aucun développement du 29/12 trouvé. " + ref(19, 20) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Cuba : la frappe est faite, la bataille des légitimités commence", "title"),
              Spacer(0, 2),
              P("Les condamnations pleuvent, mais personne n’offre de riposte : le coût se paie en crédit diplomatique.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que dit-on de l’IA en Bourse ?",
            "Les valeurs technologiques ont mené la baisse de mardi : Alphabet −1,6 %, Netflix −2,4 %, et un titre de Stocktitan associe Nvidia et Micron au repli. La baisse touche donc le cœur de l’IA, mais le niveau de ces valeurs n’a pas été lu. " + ref(1, 5) + " " + conf("probable"))
tech1 += qa("2. Où en est la loi sur les puces ?",
            "Donald Trump a annoncé le 27/12 qu’il ne signerait pas le texte, qui devient loi le 1er janvier. Les règles d’application dépendent du département du Commerce. " + ref(21, 22) + " " + conf("probable"))
tech1 += qa("3. L’argent afflue-t-il vers les puces ?",
            "Selon Semiconductor Engineering, 80 start-up de semi-conducteurs ont levé 8,5 Md$ au troisième trimestre 2026, dont deux entreprises d’inférence à plus d’un milliard chacune. Le chiffre du quatrième trimestre n’est pas encore publié. " + ref(26) + " " + conf("probable"))
tech1 += qa("4. Quel lien avec la Fed ?",
            "Un dix ans à 5 % renchérit le capital des projets d’IA à longue maturité (centres de données, fonderies). C’est une hypothèse de HUGINN, non une relation mesurée aujourd’hui. " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "Les résultats de Micron attendus en début d’année, les règles du Commerce sur les puces, les prochaines levées de fonds des start-up d’inférence.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("L’IA en Bourse : un secteur sensible aux taux", "title"), Spacer(0, 2),
              P("Les géants de la technologie reculent avec les rendements, pendant que le financement des puces continue.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Une baisse des géants de l’IA un jour de hausse des taux <b>suggère que le marché ne conteste pas l’IA mais son prix, c’est-à-dire le taux d’actualisation.</b> "
                       "Objection : un seul jour ne permet pas de séparer les deux explications. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Ce que l’on sait", "sub"),
    P("Nvidia a annoncé en décembre 2025 un accord de 20 Md$ avec Groq, entreprise d’inférence : une licence non exclusive sur sa technologie et l’embauche de dirigeants, sans rachat de la société. Les sénateurs Elizabeth Warren et Richard Blumenthal ont demandé en mars 2026 si cette structure visait à éviter l’examen des concentrations. Le ministère de la Justice aurait envoyé une demande formelle d’information, selon deux personnes citées par le New York Times ; il peut conclure à l’absence de faute. " + ref(23, 24, 25)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Nvidia plaide que ce schéma illustre un système qui récompense les entrepreneurs ; les élus démocrates y voient un contournement ; les rivaux de Nvidia ont intérêt à une enquête qui rallongerait les montages similaires. <i>Lecture HUGINN.</i> " + ref(23, 25) + " " + conf("spéculatif")),
    P("Contradiction à signaler", "sub"),
    P("L’accord est présenté comme « non exclusif » et ne transfère pas la société, mais il capte les dirigeants et la technologie : l’enquête dira si cela équivaut à une acquisition. Les deux qualifications coexistent dans les sources, sans trancher. " + ref(23, 24) + " " + conf("spéculatif")),
]
deep_tbl = table([
    ["Élément", "Ce que dit l’accord", "Incertitude"],
    ["Montant", "20 Md$", "Répartition inconnue"],
    ["Structure", "Licence non exclusive + embauches", "Qualification juridique"],
    ["Enquête", "Demande d’information du DOJ", "Date et issue inconnues"],
], [88, (FULLW - 16) / 2 - 156, 68])
deep2 = [deep_tbl,
         P("Sources : " + ref(23, 24, 25), "note"),
         P("Analyse : le montage devient un risque réglementaire", "sub"),
         P("<i>Calcul HUGINN : si l’enquête aboutit à requalifier le schéma, tous les accords « licence plus recrutement » entre grands groupes et start-up deviennent examinables, ce qui renchérit la sortie des fondateurs et peut déplacer les valorisations vers les rachats classiques. Si elle se clôt sans suite, le schéma est validé et se répand. L’incertitude porte sur la position de l’administration, pas sur la technologie.</i>"),
         P("Trois scénarios pour 2027", "sub"),
         P("<b>A. Classement</b> : aucune poursuite, montage validé. " + conf("spéculatif")),
         P("<b>B. Précisions</b> : l’autorité demande des engagements sans bloquer. " + conf("spéculatif")),
         P("<b>C. Requalification</b> : l’accord est traité comme une concentration. " + conf("spéculatif")),
         P("<i>À surveiller : toute annonce du ministère de la Justice, la position de la Commission fédérale du commerce.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nvidia–Groq : une licence peut-elle valoir un rachat ?", "title"),
              Spacer(0, 2),
              P("Un accord de 20 Md$ sans acquisition, une enquête, et une question de droit qui dépasse le cas.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un droit de la concurrence conçu pour les rachats <b>se retrouve testé par des montages qui s’en approchent sans y entrer.</b> "
                       "Objection : les faits viennent de comptes rendus de presse, pas du dossier. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Une piste examinée, écartée."),
    opp("Piste", "Un cabinet ou un outil d’analyse de conformité pour les accords « licence plus recrutement » entre start-up d’IA et grands groupes, à l’heure où le ministère de la Justice examine le cas Nvidia–Groq. Le besoin est plausible, mais l’enquête n’a pas abouti, la doctrine n’est pas fixée, et les cabinets d’avocats spécialisés occupent déjà le terrain. " + ref(23, 24, 25)),
    opp("Pourquoi l’écarter", "Aucun acheteur identifié, aucun prix de marché, aucune règle publiée : la demande dépend d’une décision que personne n’a prise."),
    opp("Prochain test", "Si l’administration publie des lignes directrices sur ce type d’accord, vérifier si des start-up ou des fonds annoncent des budgets de conformité chiffrés. Sans cela, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : une piste écartée", "title"),
              Spacer(0, 2),
              P("Une enquête ouverte ne crée pas un marché de conformité.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Dire qu’une opportunité n’existe pas est aussi une information : <b>mieux vaut constater un vide que bâtir une thèse sur un besoin supposé.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("La <b>prime de terme</b> est la rémunération supplémentaire qu’exigent les investisseurs pour détenir une obligation longue plutôt que de réinvestir en titres courts successifs. Rendement à dix ans = moyenne des taux courts attendus sur dix ans + prime de terme. Elle ne s’observe pas directement : des modèles l’estiment. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Le dix ans a clos à 5,06 % alors que les minutes de la Fed approchent. Une hausse du rendement peut venir d’une attente de taux courts plus élevés (la Fed) ou d’une prime de terme plus forte (l’inquiétude sur la dette, l’inflation, la demande). Les minutes éclaireront la première ; la seconde reste à estimer. " + ref(2, 10)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Une prime qui monte durcit les conditions financières même sans nouvelle décision de la banque centrale, car elle augmente le taux auquel se financent l’État, les ménages et les entreprises. Mais les estimations varient d’un modèle à l’autre ; il faut comparer plusieurs séries avant de conclure."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : si les taux courts attendus sur dix ans valent en moyenne 4,2 % et que le dix ans rend 5,06 %, la prime vaut 0,86 point. Si les attentes montent à 4,5 % et le rendement à 5,36 %, la prime reste de 0,86 point : la hausse venait de la Fed, non de la prime."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les estimations publiées de la prime de terme.", "bodyl"),
    P("– L’écart entre le dix ans et les taux à deux ans.", "bodyl"),
    P("– Les adjudications du Trésor et la demande étrangère.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La prime de terme : ce que le marché exige pour attendre", "title"),
              Spacer(0, 2),
              P("Comment lire un dix ans à 5 %.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La prime de terme rappelle que <b>le rendement d’un État n’est pas seulement une prévision de politique monétaire : c’est aussi le prix du risque de détenir sa dette.</b> "
                       "L’exemple est un calcul d’école, non une mesure du marché du jour.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un dix ans à 5,06 % pèse sur les valorisations bien avant toute décision de la Fed. " + ref(2, 10), "bodyl"),
    P("– Une frappe contestée se paie en crédit diplomatique plus qu’en marché. " + ref(15, 16, 17), "bodyl"),
    P("– Un montage « licence plus recrutement » est devenu un sujet de concurrence. " + ref(23, 24), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("30/12 : minutes de la Fed ; 31/12-2/01 : trêve ; 01/01 : loi sur les puces et marchés américains fermés. " + ref(2, 19, 21)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("6-8/01 : seconde trêve ; règles du Commerce sur les puces ; fin janvier : réunion de la Fed. " + ref(19, 21)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un dix ans durablement au-dessus de 5 %. " + ref(2, 10) + " " + conf("probable"), "bodyl"),
    P("– Une nouvelle frappe ou une riposte autour de Cuba. " + ref(12, 18) + " " + conf("spéculatif"), "bodyl"),
    P("– Une requalification antitrust des accords de licence en IA. " + ref(23, 24) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le financement des start-up de puces d’inférence. " + ref(26), "bodyl"),
    P("– Le pétrole comme variable d’inflation importée. " + ref(9), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Détente des taux", "Minutes moins fermes que prévu",
     "Dix ans sous 5 %, actions soutenues"],
    ["B. Statu quo tendu", "Minutes conformes, pas de nouvelle crise",
     "Marchés étroits en fin d’année"],
    ["C. Choc de taux", "Minutes fermes, adjudications faibles",
     "Rendements plus hauts, actions sous pression"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un dix ans à 5 %, une frappe contestée, un montage examiné : l’année finit par les marges.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>l’année se jouera sur le prix de l’argent plus que sur la géopolitique</b> : si Cuba reste un épisode isolé, ce sont les minutes de la Fed et la prime de terme qui dicteront les valorisations de janvier. "
               "La donnée à attendre est la publication des minutes. "
               "Objection : une riposte contre les intérêts américains ferait passer la géopolitique devant. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "S&P 500, Nasdaq end lower as AI worries, rising yields stir caution", "The Standard (Hong Kong)", "29/12/2026 (titre lu dans la recherche)",
        "https://thestandard.com.hk/finance/article/352645/SP-500-Nasdaq-end-lower-as-AI-worries-rising-yields-stir-caution", "secondaire"),
    src(2, "US stocks retreat as bond yields rise ahead of Fed minutes", "France 24 (AFP)", "29/12/2026 (titre lu dans la recherche)",
        "https://www.france24.com/en/live-news/20261229-asian-markets-bounce-after-selloff-as-cuba-fears-subside-for-now", "secondaire"),
    src(3, "Stocks close lower on Wall Street as another pullback in big tech shares weighs on market", "Fox 16 (dépêche AP)", "29/12/2026 (titre lu dans la recherche)",
        "https://www.fox16.com/news/business/ap-asian-shares-advance-despite-losses-in-u-s-technology-stocks-after-strikes-on-cuba/", "secondaire"),
    src(4, "How major US stock indexes fared Monday, 12/28/2026", "La Nación (AP)", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-monday-12282026-nid28122026/", "secondaire"),
    src(5, "Alphabet, Nvidia and Micron Fall as US Stocks Close Lower for a Second Day", "Stocktitan", "29/12/2026 (titre lu dans la recherche)",
        "https://www.stocktitan.net/articles/stock-market-today-live-december-29-2026", "secondaire"),
    src(6, "Bitcoin slips to $48.5K as Christmas rally loses steam", "Cointelegraph", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://cointelegraph.com/news/bitcoin-slips-to-485k-as-christmas-rally-loses-steam", "secondaire"),
    src(7, "Bitcoin Price Today: BTC Falls to $48,000 as US Strikes Cuba and Mt. Gox Moves $1.66 Billion", "BBN Times", "28/12/2026 (titre lu dans la recherche)",
        "https://www.bbntimes.com/financial/bitcoin-price-today-btc-falls-to-48-000-as-us-strikes-cuba-and-mt-gox-moves-1-66-billion", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(8, "Gold slips to near three-week low as rate-hike bets lift yields", "Kitco (dépêche)", "21/12/2026",
        "https://www.kitco.com/news/off-the-wire/2026-12-21/gold-slips-near-three-week-low-rate-hike-bets-lift-yields", "secondaire"),
    src(9, "Brent steadies at US$90.80 a barrel on Christmas Eve", "Nation Thailand", "24/12/2026",
        "https://www.nationthailand.com/news/world/40075037", "secondaire"),
    src(10, "US Treasury yields near 5%: will crypto face more pain in 2027?", "The Coin Republic", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.thecoinrepublic.com/2026/12/28/us-treasury-yields-near-5-will-crypto-face-more-pain-in-2027/", "secondaire"),
    src(11, "Wall Street week ahead: Investors eye Fed minutes to close out volatile US stocks year", "Business Recorder (Reuters)", "décembre 2026 (date non lue)",
        "https://www.brecorder.com/news/40455582/wall-street-week-ahead-investors-eye-fed-minutes-to-close-out-volatile-us-stocks-year", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(12, "US launches strike against Cuba, Trump says", "Al Jazeera", "28/12/2026 (titre lu dans la recherche)",
        "https://aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba", "secondaire"),
    src(13, "US strikes Cuba in a major escalation after threatening the island for months", "OPB", "28/12/2026 (titre lu dans la recherche)",
        "https://opb.org/article/2026/12/28/us-strikes-cuba-in-a-major-escalation-after-threatening-the-island-for-months", "secondaire"),
    src(14, "Additional details emerge about U.S. strike against Cuba", "The Aviationist", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://theaviationist.com/2026/12/28/additional-details-emerge-about-u-s-strike-against-cuba/", "secondaire"),
    src(15, "World reacts to US military attack on Cuba", "Al Jazeera", "28/12/2026 (titre lu dans la recherche)",
        "https://aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba", "secondaire"),
    src(16, "Russia, France, Mexico condemn US strike on Cuba; Argentina, Colombia cheer", "The Washington Times", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://washingtontimes.com/news/2026/dec/28/russia-france-mexico-condemn-us-strike-cuba-argentina-colombia-cheer", "secondaire"),
    src(17, "China, Russia and France condemn US attack on Cuba as breach of international law", "The National", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://thenationalnews.com/news/2026/12/28/china-russia-and-france-condemn-us-attack-on-cuba-as-breach-of-international-law", "secondaire"),
    src(18, "‘Entirely unprovoked, threat to peace’: World outraged by US strikes on Cuban capital", "Dawn", "28/12/2026 (titre lu dans la recherche)",
        "https://dawn.com/news/2054364/entirely-unprovoked-threat-to-peace-world-outraged-by-us-strikes-on-cuban-capital", "secondaire"),
    src(19, "Russia, Ukraine begin Christmas ceasefire after a day of deadly strikes", "Al Jazeera", "24/12/2026 (titre lu dans la recherche)",
        "https://www.aljazeera.com/news/2026/12/24/russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes", "secondaire"),
    src(20, "As Christmas truce begins, Russia and Ukraine trade blame over ceasefire", "The Moscow Times", "24/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://themoscowtimes.com/2026/12/24/as-christmas-truce-begins-russia-and-ukraine-trade-blame-over-ceasefire-a812609", "secondaire"),
]))
G.append(("Technologie et IA", [
    src(21, "Trump says he won’t sign chips export control bill but it can become law without him", "CTV News (dépêche AP)", "27/12/2026 (titre lu dans la recherche)",
        "https://www.ctvnews.ca/business/article/trump-says-he-wont-sign-chips-export-control-bill-but-it-can-become-law-without-him/", "secondaire"),
    src(22, "Trump rejects bipartisan bill on chip security for foreign adversaries", "The Philadelphia Inquirer", "27/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.inquirer.com/news/nation-world/trump-reject-bipartisan-bill-chip-security-foreign-adversaries-lutnick-20261227.html", "secondaire"),
    src(23, "Nvidia is reportedly being investigated by the DOJ over its biggest ever deal, a $20 billion non-exclusive agreement with Groq", "PC Gamer", "2026 (date non lue)",
        "https://www.pcgamer.com/uk/hardware/nvidia-is-reportedly-being-investigated-by-the-doj-over-its-biggest-ever-deal-a-usd20-billion-non-exclusive-agreement-with-groq/", "secondaire"),
    src(24, "DOJ reportedly probes Nvidia-Groq deal for antitrust concerns", "TechTarget", "2026 (titre lu dans la recherche, date non lue)",
        "https://www.techtarget.com/it-infrastructure/news/366650378/DOJ-reportedly-probes-Nvidia-Groq-deal-for-antitrust-concerns", "secondaire"),
    src(25, "Warren, Blumenthal question whether Nvidia’s $20 billion Groq deal is attempt to avoid antitrust laws", "Sénat américain, bureau d’Elizabeth Warren", "23/03/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.warren.senate.gov/newsroom/press-releases/warren-blumenthal-question-whether-nvidias-20-billion-groq-deal-is-attempt-to-avoid-antitrust-laws", "primaire"),
    src(26, "Startup Funding: Q3 2026", "Semiconductor Engineering", "T3 2026 (titre lu dans la recherche)",
        "https://semiengineering.com/startup-funding-q3-2026/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme d’extraits de recherche le 30 décembre 2026. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Seule la source 25 est primaire, et elle n’a été lue que sous forme d’extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; pas de clôture du 29/12 pour le Brent, l’or ni le bitcoin ; le recul du Dow est calculé par HUGINN et une source donne une variation différente ; "
             "la source 4 est citée pour les clôtures du 28/12 sans que ses chiffres aient été relus ; les détails militaires de la frappe (quatre F-35, 32 bombes) viennent d’un seul média ; la rupture diplomatique de Cuba, évoquée hier, n’est pas confirmée ; l’enquête Nvidia–Groq vient de comptes rendus du New York Times que nous n’avons pas lus ; la définition de la page 9 est générale. Aucun conflit d’intérêts identifié.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
