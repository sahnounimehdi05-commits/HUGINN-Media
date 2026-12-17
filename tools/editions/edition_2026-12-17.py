"""HUGINN Daily Brief — édition n° 025, jeudi 17 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-17.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Jeudi 17 décembre 2026"
ED = "Édition n° 025"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "025")




HEADLINE = ("Wall Street rebondit de 1,2 % grâce aux puces, à quelques heures des décisions "
            "de la BCE et de la Banque d’Angleterre")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Jeudi matin, avant l’ouverture européenne : dernière clôture américaine = mercredi 16/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Mercredi, le S&amp;P 500 a gagné 1,17 % à 6 974,08 et le Nasdaq 1,48 % à 23 448,50, tirés par Nvidia et Micron, après deux séances de baisse. "
         "La BCE est attendue en hausse jeudi et la Banque d’Angleterre pourrait la suivre ; le marché anticipe une hausse de la Fed en janvier. "
         "Donald Trump aurait dit à Xi Jinping être prêt à vendre davantage de puces à la Chine."),
    chart=dict(
        title="Variation des indices américains le mercredi 16 décembre (clôture, %)",
        note=("Clôtures du 16/12 : S&amp;P 500 +1,17 %, Nasdaq Composite +1,48 %, Dow Jones +0,43 %. "
              "Chiffres publiés par AP (via Stamford Advocate), Invezz et Eurasia Business News ; sources secondaires. Pas de photographie."),
        bars=[("S&P 500", 1.17, RED), ("Nasdaq Composite", 1.48, RED), ("Dow Jones", 0.43, RED)],
        xmin=-2, xmax=2, step=1),
    big=dict(value="23,77",
             label="Indice de volatilité VIX à la clôture du 16/12, en baisse de 6,4 % : l’inquiétude reste élevée malgré le rebond",
             note="Chiffre relevé dans un récapitulatif de clôture ; source secondaire."),
    stories=[
        ("Wall Street : S&amp;P +1,17 %, Nasdaq +1,48 %",
         "Les puces mènent le rebond ; le Nasdaq repasse en hausse sur 2026, le Dow reste en deçà de son niveau de début d’année."),
        ("BCE et Banque d’Angleterre : jeudi décisif",
         "Les 73 économistes d’un sondage attendent une hausse de la BCE ; celle de Londres est un pari serré."),
        ("Chine : Trump ouvre la porte aux puces",
         "Selon un récapitulatif, il aurait dit à Xi Jinping être prêt à exporter des puces, au lendemain de la suspension de quatre puces de Nvidia."),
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
items += item(1, "Wall Street : le rebond des puces", "Marchés", "probable",
              "Clôtures du 16/12 : S&amp;P 500 6 974,08 (+1,17 %), Dow 47 916,42 (+0,43 %), Nasdaq 23 448,50 (+1,48 %) ; le VIX recule de 6,4 % à 23,77. " + ref(1, 2, 3))
items += item(2, "Micron et Nvidia en tête", "Technologie", "probable",
              "Micron gagne environ 7 % après l’annonce d’un partenariat avec Apple (montant de 8,5 Md$ relevé dans une seule source) ; Nvidia progresse d’environ 3 %. " + ref(2, 4, 5))
items += item(3, "Chine : un signal contradictoire", "Géopolitique", "spéculatif",
              "Un récapitulatif écrit que Trump a dit à Xi être prêt à exporter des puces ; la veille, quatre puces de Nvidia avaient été suspendues vers la Chine. " + ref(4, 8))
items += item(4, "BCE : hausse attendue jeudi", "Économie", "probable",
              "Tous les 73 économistes d’un sondage Reuters du 9/12 attendent un relèvement ; l’attention se porte sur le message pour 2027. " + ref(6, 7))
items += item(5, "Banque d’Angleterre : pari serré", "Économie", "probable",
              "Taux à 4,00 % ; Goldman Sachs attend +25 pb, MUFG évalue la chance d’une hausse à environ 60 % (vote 5-4), Danske Bank prévoit un statu quo. " + ref(9, 10, 11))
items += item(6, "Fed : janvier dans les prix", "Économie", "spéculatif",
              "Un récapitulatif évoque des ventes au détail stables en novembre, des rendements en hausse et un marché qui anticipe un relèvement en janvier ; chiffres non retrouvés. " + ref(2, 4))
items += item(7, "Ormuz : tensions maritimes", "Géopolitique", "probable",
              "Lundi 14/12, les Gardiens de la révolution disent que cinq pétroliers ont pris feu, le Centcom dément avoir été visé ; Brent à 85,88 $ le matin du 14/12. " + ref(12, 13))
items += item(8, "Capital-risque : un seed de 475 M$", "Entrepreneuriat", "spéculatif",
              "Unconventional AI aurait bouclé un premier tour de 475 M$ en seed, pouvant atteindre 1 Md$ ; date non lue. " + ref(14))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Jeudi matin, les décisions de la BCE et de la Banque d’Angleterre ne sont pas connues ; les marchés américains sont fermés depuis mercredi soir : les chiffres sont ceux du 16/12. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant les décisions des banques centrales", "title"),
              Spacer(0, 2),
              P("Jeudi 17 décembre : les puces effacent la baisse de mardi, les banques centrales parlent aujourd’hui.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "6 974,08", "+1,17 %", "Clôture du 16/12 " + ref(1, 2, 3)],
    ["Nasdaq Composite", "23 448,50", "+1,48 %", "Clôture du 16/12 " + ref(1, 2, 3)],
    ["Dow Jones", "47 916,42", "+0,43 %", "Clôture du 16/12 " + ref(1, 2)],
    ["VIX", "23,77", "−6,4 %", "Clôture du 16/12, source unique " + ref(3)],
    ["Brent", "85,88 $", "+1,22 %", "Lundi 14/12, matin, séance " + ref(12)],
    ["Or, bitcoin", "non retrouvé", "—", "16/12 : « en baisse » selon un texte " + ref(4)],
    ["Rendement 10 ans US", "non retrouvé", "en hausse", "16/12, sens seul " + ref(4)],
], [96, 78, 56, FULLW - 230])

mk_cols = [
    P("Un rebond tiré par les semi-conducteurs", "sub"),
    P("Mercredi, le S&amp;P 500 a gagné 80,62 points à 6 974,08, le Dow 202,91 points à 47 916,42 et le Nasdaq 342,07 points à 23 448,50, après deux séances de baisse ; le Nasdaq repasse en hausse sur 2026, tandis que le Dow, qui avait glissé mardi sous son niveau de début d’année, y reste exposé. " + ref(1, 2, 3) + " " + conf("probable")),
    P("Micron, Nvidia et le signal chinois", "sub"),
    P("Micron a progressé d’environ 7 % après l’annonce d’un partenariat avec Apple ; Nvidia, d’environ 3 %, selon des récapitulatifs qui lient aussi le mouvement à des propos de Donald Trump à Xi Jinping sur l’export de puces. " + ref(2, 4, 5) +
      " Ces liens de cause à effet sont ceux des commentateurs ; le montant de 8,5 Md$ de l’accord Micron-Apple n’apparaît que dans un titre. " + conf("spéculatif")),
    P("Ce qui manque", "sub"),
    P("Les clôtures européennes et asiatiques, le cours de l’euro-dollar, les niveaux de l’or et du bitcoin et le rendement du 10 ans n’ont pas été retrouvés avec date et heure fiables. Nous ne les publions pas. Le Brent est celui de lundi."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Les puces relèvent Wall Street, mais le VIX reste à 23,77", "title"),
              Spacer(0, 2),
              P("Jeudi matin, avant l’ouverture : les chiffres sont ceux de la dernière clôture américaine, le mercredi 16 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire. Un récapitulatif donne un Russell 2000 vers 2 606,77 avec des variations contradictoires : non retenu.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un indice qui récupère en un jour l’essentiel de la baisse de la veille, sans que le VIX redescende sous 23, dit que <b>le marché achète les puces par réflexe et couvre son risque par prudence : un rebond, pas un retournement.</b> "
                       "Objection : une séance ne fait pas une tendance, et les explications sont celles de récapitulatifs. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["16 déc.", "Inflation britannique de novembre (ONS)", "Résultat non retrouvé " + ref(15)],
    ["17 déc.", "BCE : hausse attendue (3<sup>e</sup> de 2026)", "Aperçus de presse " + ref(6, 7)],
    ["17 déc.", "Banque d’Angleterre : +25 pb ou statu quo", "Aperçus de presse " + ref(9, 10, 11)],
    ["17 déc.", "Audition du ministre du Commerce, Sénat", "Un seul compte rendu (édition du 16/12)"],
    ["janv.", "Fed : réunion citée pour une hausse possible", "Date non relue"],
], [48, 126, (FULLW - 16) / 2 - 174])

eco_cols = [
    P("La BCE : une hausse consensuelle", "sub"),
    P("Un sondage Reuters publié le 9/12 donne les 73 économistes interrogés favorables à un relèvement ; les aperçus parlent d’une troisième hausse en 2026 pour clore une année agitée, à l’approche d’un changement de direction à la tête de l’institution. " + ref(6, 7) +
      " Le geste étant anticipé, la décision se jouera sur la formulation pour 2027. " + conf("probable")),
    P("Londres : un pari à 60 %", "sub"),
    P("Le taux directeur britannique est à 4,00 %. Goldman Sachs attend +25 points de base ; MUFG estime la probabilité d’une hausse à environ 60 % avec un vote de 5 voix contre 4 ; Danske Bank prévoit le statu quo ; la sous-gouverneure Sarah Breeden juge une hausse « en jeu mais pas acquise ». L’indice des prix britannique de novembre, publié la veille, était attendu à 3,9 %. " + ref(9, 10, 11) + " " + conf("probable")),
    P("La Fed, en arrière-plan", "sub"),
    P("Un récapitulatif écrit que le marché anticipe un relèvement de la Fed en janvier, après des ventes au détail stables en novembre ; le niveau du taux directeur américain diverge selon les textes consultés (4,00 % cité par l’un d’eux), nous ne le fixons pas ici. " + ref(2, 4) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Deux banques centrales, deux niveaux de certitude", "title"),
              Spacer(0, 2),
              P("La BCE ne surprendrait pas en relevant ses taux ; Londres, si.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand 73 économistes sur 73 voient la même décision, <b>le risque n’est plus dans le geste mais dans le ton : c’est la phrase sur 2027 qui déplacera les marchés.</b> "
                       "Objection : l’unanimité d’un sondage vieux de huit jours ne dit rien des divisions du Conseil. "
                       + conf("probable") + " pour les attentes ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["07/12/2026", "Araghchi : réouverture immédiate d’Ormuz si les demandes iraniennes sont satisfaites", ref(16)],
    ["14/12/2026", "Pétroliers : incendies annoncés par les Gardiens, démentis du Centcom", ref(12, 13)],
    ["14/12/2026", "Attaques houthies contre des installations énergétiques saoudiennes", ref(12)],
    ["13/12/2026", "Rencontre Trump-Xi près de Miami annoncée pour mardi 15/12", ref(8)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Ormuz : deux récits du même soir", "sub"),
    P("Lundi 14 décembre, les Gardiens de la révolution iraniens ont affirmé que cinq pétroliers avaient pris feu ; le Commandement central américain a déclaré qu’aucun navire n’avait été visé. Le Brent a rebondi de 1,22 % à 85,88 $ le matin après un plus bas de quatre mois, les attaques houthies contre les infrastructures énergétiques saoudiennes ajoutant à l’inquiétude. " + ref(12, 13) + " " + conf("probable")),
    P("Les conditions de Téhéran", "sub"),
    P("Le 7 décembre, le ministre iranien Abbas Araghchi disait que l’Iran rouvrirait immédiatement le détroit et reprendrait les négociations sur un accord final si ses demandes étaient satisfaites ; nous n’avons pas retrouvé de développement daté du 16/12. " + ref(16) + " " + conf("probable")),
    P("Washington et Pékin : une diplomatie des puces", "sub"),
    P("Selon la presse coréenne du 13/12, Donald Trump et Xi Jinping devaient se rencontrer mardi 15/12 près de Miami, pour la quatrième fois en moins de sept mois, avec des différends non réglés ; des parlementaires américains poussent à restreindre davantage l’accès de Pékin aux puces avancées. " + ref(8) + " " + conf("probable")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Ni compte rendu de la rencontre du 15/12, ni fait fiable daté du 16/12 sur l’Ukraine ou le commerce international. HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz et les puces : deux fronts, un même thermomètre", "title"),
              Spacer(0, 2),
              P("Le pétrole réagit aux tankers, les valeurs d’IA aux promesses faites à Pékin.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Mercredi, les semi-conducteurs ont mené le rebond : Micron a gagné environ 7 % après l’annonce d’un partenariat avec Apple, Nvidia environ 3 %, AMD plus de 9 % selon un récapitulatif de clôture. " + ref(2, 4, 17) + " " + conf("probable"))
tech1 += qa("2. Que dit la Maison-Blanche ?",
            "Plusieurs textes écrivent que Donald Trump a dit à Xi Jinping être prêt à exporter des puces vers la Chine ; nous n’avons retrouvé ni communiqué ni citation directe. " + ref(4, 8) + " " + conf("spéculatif"))
tech1 += qa("3. Quel contraste avec la veille ?",
            "Mardi, Nvidia avait suspendu quatre puces destinées à la Chine et cédé 3,6 % (édition du 16/12). Un jour plus tard, le titre remonte : le marché lit la politique d’export comme réversible. " + conf("probable"))
tech1 += qa("4. Quel reste de risque ?",
            "Le titre reste, selon une source, environ 35 % sous son sommet d’octobre ; le Sénat examine des textes plus stricts, et l’audition du ministre du Commerce est annoncée pour ce 17/12 par un seul compte rendu. " + ref(5) + " " + conf("spéculatif"))
tech1 += qa("5. Et le financement ?",
            "Des rendements en hausse pèsent sur le financement des centres de données, rappelle un récapitulatif du jour ; l’analyse approfondie suit. " + ref(4) + " " + conf("probable"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Un titre qui monte ou baisse de 3 % selon une phrase d’un président montre que l’IA se valorise aussi comme un actif politique. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Puces : le marché redevient preneur, la politique reste le prix", "title"), Spacer(0, 2),
              P("Un jour après la suspension de quatre puces vers la Chine, un mot de Trump suffit à relancer le secteur.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le même secteur a perdu 3 % mardi sur une suspension et regagné autant mercredi sur une déclaration : <b>le cours de Nvidia mesure moins la demande d’IA que la probabilité d’un accord sino-américain.</b> "
                       "Objection : un seul récit relaie les propos de Trump et le rebond peut être technique. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Les sujets du jour ne concernent ni Anthropic ni un autre éditeur d’outils utilisés par HUGINN. HUGINN n’a aucun conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("Le 16/12, les semi-conducteurs ont mené la hausse du Nasdaq (+1,48 %) alors que les rendements américains et le pétrole montaient et que l’or et les cryptomonnaies reculaient avec le dollar ; des commentateurs notent que des taux plus hauts pèsent sur le financement des centres de données. " + ref(2, 4)),
    P("Le mécanisme", "sub"),
    P("Un centre de données se finance largement par dette : plus le taux sans risque monte, plus le coût du capital de chaque mégawatt augmente, et plus les contrats de calcul doivent rapporter pour couvrir le service de la dette. <i>Raisonnement général de HUGINN, non chiffré faute de données du jour.</i>"),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les fabricants de puces ont intérêt à présenter la demande d’IA comme indépendante de la politique ; l’administration, à montrer qu’elle négocie ; les élus, à durcir le contrôle des exportations. Mardi et mercredi, ces trois discours se sont contredits en vingt-quatre heures. " + ref(4, 8) +
      " <i>Les mouvements de cours sont observés ; leurs causes restent des hypothèses.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Nasdaq Composite", "+1,48 % à 23 448,50", ref(1, 2)],
    ["Micron", "≈ +7 % (6,4 à 7,9 %)", ref(2, 5)],
    ["Nvidia", "≈ +3 %", ref(4)],
    ["Nvidia sur l’année", "≈ −35 % (source unique)", ref(5)],
], [88, (FULLW - 16) / 2 - 138, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Dégel</b> : un accord sino-américain élargit les licences, les valeurs de puces reprennent. " + conf("spéculatif")),
         P("<b>B. Va-et-vient</b> : suspensions et annonces alternent, la volatilité reste élevée. " + conf("spéculatif")),
         P("<b>C. Durcissement</b> : le Sénat impose des restrictions, et des taux plus hauts renchérissent les centres de données. " + conf("spéculatif")),
         P("<i>À surveiller : l’audition du ministre du Commerce, la décision de la BCE, les rendements américains et tout texte écrit de la Maison-Blanche.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("L’IA, actif politique et actif de crédit à la fois", "title"),
              Spacer(0, 2),
              P("Deux variables extérieures aux entreprises, la diplomatie et le taux sans risque, pèsent désormais plus que leurs carnets de commandes.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un secteur sensible à la fois au verbe d’un président et au rendement d’un bon du Trésor n’est plus seulement un pari technologique : <b>c’est un actif macroéconomique, et il se discutera comme tel en 2027.</b> "
                       "Objection : cette lecture repose sur deux séances et sur des commentaires de presse. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Une piste de B2B à tester : un outil de pilotage de la dette à taux variable pour les PME européennes. Besoin plausible, marché à démontrer."),
    opp("Signal", "Si la BCE relève son taux ce jeudi pour la troisième fois en 2026 et que la Banque d’Angleterre la suit, le coût du crédit des PME augmente encore. " + ref(6, 7, 9)),
    opp("Idée", "Un logiciel qui se connecte aux contrats de prêt et à la comptabilité d’une PME, simule l’effet d’une hausse de 25 ou 50 points de base sur ses échéances et signale les dettes à renégocier ou à couvrir."),
    opp("Client", "PME de 20 à 250 salariés avec plusieurs prêts indexés sur l’Euribor ou le taux britannique ; décideur : le dirigeant ou le directeur financier, souvent seul."),
    opp("Concurrence", "Banques, logiciels de trésorerie et experts-comptables proposent déjà des simulations ponctuelles ; la valeur de la niche serait l’alerte continue et la comparaison d’offres. <i>Appréciation HUGINN, non sourcée.</i>"),
    opp("Risque", "Les banques détiennent les données et peuvent bloquer l’accès ; une PME paie rarement pour un conseil qu’elle croit gratuit ; le cycle de hausse peut s’arrêter."),
    opp("Prochain test", "Interroger vingt dirigeants de PME : connaissent-ils l’échéance et l’indexation de leurs prêts, et paieraient-ils 50 € par mois pour une alerte ? Moins de cinq réponses positives : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Suivre le coût de la dette des PME : un besoin plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Quand les banques centrales relèvent leurs taux, la dette variable devient un sujet de direction.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Le capital-risque, lui, continue de parier gros sur l’IA (un tour de 475 M$ en seed pour Unconventional AI, date non lue) " + ref(14) + ", <b>mais l’opportunité du jour est ailleurs : dans l’outil banal qui aide les entreprises ordinaires à encaisser des taux plus élevés.</b> "
                       "Le test à retenir est la volonté de payer, non l’intérêt du sujet. "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("La <b>prime de terme</b> est le supplément de rendement qu’exigent les investisseurs pour détenir une obligation à long terme plutôt que de reconduire des placements à court terme. Elle rémunère l’incertitude sur l’inflation et les taux futurs, et l’offre de dette. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Mercredi, selon un récapitulatif, les rendements ont monté alors que les marchés anticipaient une hausse de la Fed en janvier ; ce mouvement renchérit le financement des centres de données. " + ref(2, 4) +
      " Si la hausse vient de la prime de terme et non des seules attentes de taux directeurs, elle pèse sur tous les emprunteurs à long terme."),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si le rendement à 10 ans passe de 4,0 % à 4,5 % sans que les attentes de taux directeurs changent, la prime de terme a monté d’environ 0,5 point. Sur un emprunt de 100 M€ à dix ans, cela représente environ 0,5 M€ de charge d’intérêt supplémentaire par an."),
    P("Ce que la prime n’explique pas", "sub"),
    P("Elle ne s’observe pas directement : elle est estimée par des modèles qui divergent. Elle ne dit pas non plus quelle partie de la hausse vient de l’inflation attendue ou de la politique monétaire."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni le taux directeur de la banque centrale, ni le rendement lui-même, ni la pente de la courbe : c’est une composante estimée du rendement long."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart entre rendements à 2 ans et à 10 ans après les décisions de jeudi.", "bodyl"),
    P("– Les émissions de dette des grands acteurs du calcul, et leur prix.", "bodyl"),
    P("– Le message de la BCE sur 2027.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La prime de terme : ce que coûte l’incertitude à long terme", "title"),
              Spacer(0, 2),
              P("Pourquoi le rendement à dix ans peut monter sans que la banque centrale ait bougé.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La prime de terme est le prix du doute : <b>quand elle monte, tous ceux qui empruntent longtemps, entreprises d’IA, États et ménages, paient une inquiétude qu’ils ne contrôlent pas.</b> "
                       "Reste qu’elle est estimée, non observée, et que les modèles divergent.", title="Pourquoi la retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un rebond d’un jour n’efface pas un VIX à 23,77. " + ref(1, 3), "bodyl"),
    P("– Le secteur des puces se négocie sur la diplomatie autant que sur la demande. " + ref(4, 8), "bodyl"),
    P("– Les taux pèsent aussi sur l’IA par le financement. " + ref(2, 4), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 17 : décisions de la BCE et de la Banque d’Angleterre ; audition du ministre du Commerce, selon un seul compte rendu. " + ref(6, 9)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Réunion de la Fed de janvier, citée dans les pronostics ; trajectoire des taux européens en 2027 ; suite des discussions sino-américaines sur les puces. " + ref(2, 6, 8)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une BCE ou une Banque d’Angleterre plus dure que prévu. " + ref(6, 9) + " " + conf("spéculatif"), "bodyl"),
    P("– Un revirement sur les puces après l’audition du Sénat. " + ref(8) + " " + conf("spéculatif"), "bodyl"),
    P("– Une escalade à Ormuz. " + ref(12, 13) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Pilotage de la dette des PME (page 8). " + ref(6, 9) + " " + conf("spéculatif"), "bodyl"),
    P("– Séparer, dans l’IA, les acteurs financés par leur trésorerie et ceux financés par la dette. " + ref(2, 4), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le coût du crédit avant les résultats des entreprises. " + ref(6), "bodyl"),
    P("– La politique d’export comme variable de cours. " + ref(4, 8), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "BCE mesurée, Londres en pause, signal conciliant sur les puces",
     "Poursuite du rebond des valeurs technologiques"],
    ["B. Surplace", "Hausse BCE attendue, message neutre, Fed attentiste",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Ton dur des banques centrales, restrictions d’export, tension à Ormuz",
     "Baisse des valeurs d’IA ; crédit plus cher"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des taux qui montent, une IA tributaire de la diplomatie, un détroit toujours disputé.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : jeudi, le marché attend deux hausses et un ton. "
               "<b>Un rebond de 1,2 % ne vaut pas confiance tant que la phrase des banquiers centraux sur 2027 n’est pas connue.</b> "
               "Objection : une partie des sources est indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Wednesday 12/16/2026", "AP via Stamford Advocate", "16/12/2026",
        "https://www.stamfordadvocate.com/business/article/how-major-us-stock-indexes-fared-wednesday-22584712.php", "secondaire"),
    src(2, "Nasdaq closes 1.4% higher as chipmakers rally, Micron jumps on Apple deal", "Invezz", "16/12/2026",
        "https://invezz.com/news/2026/12/16/nasdaq-closes-1-4-higher-as-chipmakers-rally-micron-jumps-on-apple-deal/", "secondaire"),
    src(3, "Stock Market Close December 16, 2026: S&P 500 6,974.08 (+1.17%)", "Portfolio Terminal", "16/12/2026",
        "https://portfolio-terminal.com/markets/stock-market-close/december-16-2026", "secondaire"),
    src(4, "Stock market at close, December 16, 2026: Nasdaq jumps 1.5% as Micron-Apple deal sparks tech rebound", "Eurasia Business News", "17/12/2026",
        "https://eurasiabusinessnews.com/2026/12/17/stock-market-at-close-december-16-2026-nasdaq-jumps-1-5-as-micron-apple-deal-sparks-tech-rebound/", "secondaire"),
    src(5, "Nasdaq Composite (IXIC) today: chip stocks rally as Fed rate risks persist", "Beinsure", "décembre 2026 (date non lue)",
        "https://beinsure.com/news/nasdaq-composite-ixic-today-chip-stocks-rally-as-fed-rate-risks-persist/", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "ECB set to close tumultuous year with third rate hike", "Khaleej Times", "décembre 2026 (date non lue)",
        "https://www.khaleejtimes.com/business/ecb-set-to-close-tumultuous-year-with-third-rate-hike-2", "secondaire"),
    src(7, "BoE, ECB, BoJ decide: three hikes, Fed on edge", "BabyPips", "14/12/2026 (d’après l’adresse)",
        "https://www.babypips.com/news/headline-boe-ecb-boj-decide-three-hikes-fed-edge-2026-12-14", "secondaire", reconstructed=True),
    src(9, "Bank of England: close call on a rate hike", "Saxo Bank", "14/12/2026 (d’après l’adresse)",
        "https://www.home.saxo/en-gb/content/articles/bonds/boe-dec-preview-14122026", "secondaire", reconstructed=True),
    src(10, "Goldman Sachs expects BoE to hike rates this week; hold likely in 2027", "Khaleej Times", "décembre 2026 (date non lue)",
        "https://www.khaleejtimes.com/business/goldman-sachs-expects-boe-to-hike-rates-this-week-hold-likely-in-2027-2", "secondaire"),
    src(11, "European macro, 14 December 2026: BoE", "MUFG Research", "14/12/2026 (d’après l’adresse)",
        "https://www.mufgresearch.com/macro/european-macro-14-december-2026-boe/", "secondaire", reconstructed=True),
    src(15, "Consumer price inflation, UK: November 2026", "Office for National Statistics", "16/12/2026 (publication annoncée)",
        "https://www.ons.gov.uk/releases/consumerpriceinflationuknovember2026timeseries", "primaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(8, "Trump, Xi prepare to meet again as Nvidia fallout leaves rockier path for US-China relations", "Korea Times", "13/12/2026",
        "https://www.koreatimes.co.kr/world/20261213/trump-xi-prepare-to-meet-again-as-nvidia-fallout-leaves-rockier-path-for-us-china-relations", "secondaire"),
    src(12, "Oil prices rise from four-month low over supply concerns amid escalating Hormuz attacks", "The National", "14/12/2026",
        "https://www.thenationalnews.com/business/energy/2026/12/14/oil-prices-today-hormuz-attacks/", "secondaire"),
    src(13, "Oil prices rebound amid tanker fires and shipping threats in Strait of Hormuz: 7 outlets compared", "Newscord", "14/12/2026 (d’après l’adresse)",
        "https://newscord.org/article/oil-prices-rebound-amid-tanker-fires-and-shipping-threats-in-strait-of-hormuz--Story_20261214_Oilreboundsfromfourmac25a206", "secondaire", reconstructed=True),
    src(16, "Oil prices lower; Iran says nuclear diplomacy remains possible", "TokenPost", "décembre 2026 (date non lue)",
        "https://www.tokenpost.com/news/regulation/70760", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(14, "Unconventional AI leads funding flurry with $475 million seed round", "PYMNTS", "décembre 2026 (date non lue)",
        "https://www.pymnts.com/?p=3296074", "secondaire"),
    src(17, "Stocks rebound as chips roar back: S&P 500 gains 1.17% on December 16, 2026", "VistaP Global", "16/12/2026 (d’après l’adresse)",
        "https://vistapglobal.com/stocks-rebound-as-chips-roar-back-sp-500-gains-1-17-on-december-16-2026-aapl-4ag-amd-amzn-ant-dis-eprx-googl-hl-jbl-modd-mu-nvda-panw-pltr-ser-spcx-tsla/", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 17 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les décisions de la BCE et de la Banque d’Angleterre du 17/12, "
             "l’inflation britannique de novembre, les clôtures hors États-Unis, l’euro-dollar, l’or, le bitcoin et le rendement du 10 ans n’ont pas été retrouvés ; le Brent est celui du 14/12 ; "
             "les propos de Trump à Xi et l’audition du 17/12 reposent sur un seul récit ; le montant de l’accord Micron-Apple vient d’un titre ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
