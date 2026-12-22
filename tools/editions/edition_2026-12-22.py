"""HUGINN Daily Brief — édition n° 030, mardi 22 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-22.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mardi 22 décembre 2026"
ED = "Édition n° 030"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "030")

HEADLINE = ("Wall Street aligne une quatrième hausse (S&amp;P 500 +0,66 %) ; Anthropic, premier jour au Nasdaq-100, sans clôture vérifiée")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mardi, avant l’ouverture européenne : clôtures de Wall Street du lundi 21/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 a gagné 0,66 % lundi, à 7 349,16, et le Nasdaq Composite 0,52 % ; Alphabet (+2,7 %) et l’automobile tirent la séance. "
         "Pour son premier jour dans le Nasdaq-100, Anthropic aurait déçu selon un récit isolé, mais aucune clôture du titre n’a pu être vérifiée. "
         "Le vote de la Chambre sur les puces d’IA n’est pas confirmé ; le PCE américain sort mercredi."),
    chart=dict(
        title="Variation des indices américains, séance du 21/12/2026 (%)",
        note=("Clôtures du lundi 21/12 : S&amp;P 500 +0,66 % (7 349,16), Nasdaq Composite +0,52 % (25 017,28), Dow Jones +0,45 % (49 799,83). "
              "Chiffres d’extraits de recherche, cohérents avec les clôtures du 18/12 de l’édition précédente ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("S&P 500", 0.66, RED), ("Nasdaq", 0.52, RED), ("Dow Jones", 0.45, RED)],
        xmin=0, xmax=1, step=0.5, decimals=2, signed=False),
    big=dict(value="7 349,16",
             label="S&amp;P 500, clôture du lundi 21/12/2026 : quatrième hausse consécutive",
             note="+47,83 points sur la séance ; vendredi 18/12 : 7 301,33 (édition n° 029)."),
    stories=[
        ("Wall Street : quatre hausses d’affilée",
         "S&amp;P 500 7 349,16, Dow 49 799,83, Nasdaq 25 017,28 ; GM +7,44 %, Alphabet +2,7 %."),
        ("Anthropic : un premier jour opaque",
         "Un récit parle d’un début décevant et d’environ 1 900 Md$ de valeur ; clôture non retrouvée. Conflit d’intérêts signalé."),
        ("Puces : vote de la Chambre à confirmer",
         "Cinq textes prévus lundi ; un article évoque un vote à main levée, sans date ni liste vérifiées."),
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
items += item(1, "Wall Street : quatrième hausse consécutive", "Marchés", "probable",
              "Clôtures du lundi 21/12 : S&amp;P 500 7 349,16 (+0,66 %), Dow 49 799,83 (+0,45 %), Nasdaq Composite 25 017,28 (+0,52 %). Les écarts en points correspondent aux clôtures du 18/12 de l’édition n° 029. " + ref(1, 2, 3))
items += item(2, "Anthropic : premier jour au Nasdaq-100", "Technologie", "spéculatif",
              "Un récit unique juge ce premier jour décevant et cite une valeur d’environ 1 900 Md$ (WSJ) ; le Nasdaq-100 serait resté à peu près stable tôt dans la séance. Aucune clôture du titre n’a été retrouvée. <b>Conflit d’intérêts : page 7.</b> " + ref(3, 16))
items += item(3, "L’automobile et Alphabet tirent la séance", "Marchés", "probable",
              "GM +7,44 %, Alphabet +2,7 %, Meta +1,4 % ; un site classe l’automobile en tête du S&amp;P 500 ce jour-là. Cause de la hausse de GM non établie. " + ref(2, 3, 5))
items += item(4, "Puces d’IA : la Chambre a-t-elle voté ?", "Géopolitique", "spéculatif",
              "Cinq textes étaient inscrits lundi à la majorité des deux tiers ; un article de Bloomberg Government parle d’un vote à main levée sur des textes technologiques, sans que date ni liste soient vérifiées. Résultat non confirmé. " + ref(12, 13))
items += item(5, "PCE américain : mercredi 23/12", "Économie", "probable",
              "L’indicateur d’inflation de novembre sort mercredi (14 h 30 à Paris). Un aperçu attend une hausse de 0,2 % de l’indice sous-jacent sur le mois et 3,3 % sur un an ; un autre prévoit un peu plus. " + ref(9, 10))
items += item(6, "Rendement à dix ans : 4,88 % le 14/12", "Marchés", "spéculatif",
              "Dernier relevé daté retrouvé : 4,88 % le 14/12. Un titre de dépêche parle d’un rendement « au-dessus de 5 % » le 21/12 ; les deux ne concordent pas et rien n’est vérifié. " + ref(4, 6))
items += item(7, "Bitcoin : sous 44 000 $ le 16/12", "Marchés", "probable",
              "Le 16/12, le bitcoin stagnait sous 44 000 $ (43 956,63 $ selon un relevé) et les fonds cotés américains cumulaient des sorties ; aucun prix du 21 ou 22/12 n’a été retrouvé. " + ref(7, 8))
items += item(8, "Pétrole : aucun relevé du 21/12", "Géopolitique", "spéculatif",
              "Dernier niveau lu : Brent à 88,75 $ le 18/12 (extrait sans éditeur identifié), après des attaques de pétroliers le 17/12. Rien de daté de lundi n’a été retrouvé. " + ref(11))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le mardi 22/12 à 7 h (Paris) : les indices sont les clôtures du lundi 21/12, les autres valeurs portent leur date. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant le PCE de mercredi", "title"),
              Spacer(0, 2),
              P("Mardi 22 décembre : les indices américains montent, mais les deux dossiers du week-end, Anthropic et les puces, restent sans dénouement vérifié.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 349,16", "+0,66 %", "Clôture lundi 21/12 " + ref(1, 2)],
    ["Nasdaq Composite", "25 017,28", "+0,52 %", "Clôture lundi 21/12 " + ref(1, 3)],
    ["Dow Jones", "49 799,83", "+0,45 %", "Clôture lundi 21/12 " + ref(1, 3)],
    ["Alphabet", "—", "+2,7 %", "Séance du 21/12 " + ref(3)],
    ["General Motors", "—", "+7,44 %", "Séance du 21/12 " + ref(2)],
    ["Anthropic (ANT)", "≈ 1 900 Md$ (valeur)", "—", "Cité par un récit, clôture inconnue " + ref(3)],
    ["Rendement 10 ans", "4,88 %", "—", "Relevé du 14/12, ancien " + ref(6)],
    ["Brent", "88,75 $", "—", "Relevé du 18/12, éditeur non identifié " + ref(11)],
    ["Bitcoin", "43 956,63 $", "—", "Relevé du 16/12, ancien " + ref(8)],
], [96, 78, 56, FULLW - 230])

mk_cols = [
    P("Une hausse portée par quelques titres", "sub"),
    P("Alphabet a pris 2,7 % et Meta 1,4 % ; GM a bondi de 7,44 %, ce qui place l’automobile en tête du S&amp;P 500 selon un site allemand. L’extrait ne dit pas pourquoi GM monte autant : nous ne l’avons pas établi. Le Dow gagne moins (+0,45 %) que le Nasdaq (+0,52 %) et le S&amp;P (+0,66 %). " + ref(2, 3, 5) + " " + conf("probable")),
    P("Nasdaq-100 : le grand absent des chiffres", "sub"),
    P("Les extraits donnent les clôtures du Composite, pas celle du Nasdaq-100, l’indice où Anthropic entrait lundi. Un récit cite le Wall Street Journal : l’indice serait resté presque stable tôt dans la séance pendant que les autres progressaient, la capitalisation d’Anthropic voisinant 1 900 Md$. Sans clôture, on ne peut pas dire si l’entrée a pesé. " + ref(3) + " " + conf("spéculatif")),
    P("Taux longs et bitcoin : des données périmées", "sub"),
    P("Le dernier rendement à dix ans daté est de 4,88 % (14/12) ; un titre évoque plus de 5 % lundi, sans chiffre lisible. Le bitcoin cotait 43 957 $ le 16/12 avec des sorties de fonds cotés ; rien de plus récent n’a été retrouvé. " + ref(4, 6, 7, 8) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Quatrième hausse pour le S&amp;P 500, à 7 349 points, sur une séance de Noël", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : lundi 21 décembre ; prochaine séance américaine mardi 22 à 15 h 30 (Paris).", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. Rendement, Brent et bitcoin sont plus anciens que les indices.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Quatre hausses d’affilée avec des volumes de veille de Noël <b>disent peu de l’appétit des investisseurs : la séance est tirée par quelques titres, et le seul événement structurel du jour, l’entrée d’Anthropic dans l’indice, n’a pas de chiffre de clôture lisible.</b> "
                       "Objection : la hausse du Dow et du Nasdaq est large. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["22/12", "Séance américaine ordinaire", "Calendrier général"],
    ["23/12", "PCE de novembre, 14 h 30 Paris", "Plusieurs sources " + ref(9, 10)],
    ["23/12", "Taux préférentiel chinois, CPI Tokyo", "Source unique " + ref(9)],
    ["24/12", "Séance américaine écourtée", "Calendrier général"],
    ["25/12", "Bourses américaines fermées", "Calendrier général"],
], [40, 150, (FULLW - 16) / 2 - 190])

eco_cols = [
    P("Le PCE de mercredi, seule donnée majeure", "sub"),
    P("Le calendrier de la semaine du 21 au 24/12 compte le PCE américain, le taux préférentiel chinois, l’inflation de Tokyo et les comptes rendus de la Banque de réserve d’Australie et de la Banque du Canada. Un aperçu attribué à Oxford Economics attend, pour le PCE, +0,1 % sur le mois en indice d’ensemble et +0,2 % en sous-jacent, soit 3,3 % sur un an ; un autre prévisionniste table sur +0,26 % en sous-jacent. L’écart est faible, mais il suffit à décider d’une surprise. " + ref(9, 10) + " " + conf("probable")),
    P("Le contexte de taux", "sub"),
    P("Selon l’édition n° 029, la Fed est à 4,00–4,25 % après une hausse le 9/12 et la Banque du Japon à 1,50 % depuis le 21/12 ; HUGINN n’a pas rouvert ces données aujourd’hui. Une chronique de fin d’année résume les paris des opérateurs en trois thèmes : géopolitique et pétrole, la Fed, les actions d’IA mondiales. " + ref(11) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale ni de statistique officielle n’a été ouverte. Calendrier de Noël : règle générale des places américaines.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Un indicateur d’inflation à 0,06 point près décide de la semaine", "title"),
              Spacer(0, 2),
              P("Le PCE de mercredi arrive dans un marché fin ; l’écart entre prévisions est minime.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand les prévisions du PCE sous-jacent vont de 0,2 à 0,26 % sur le mois, <b>l’information n’est pas dans le niveau mais dans l’écart : une surprise de quelques centièmes pèse sur les anticipations de taux d’autant plus que le sous-jacent annuel (3,3 %) reste loin de la cible de 2 %.</b> "
                       "Objection : les prévisions citées viennent d’aperçus secondaires. "
                       + conf("probable") + " pour le calendrier ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["10/12/2026", "La Chambre rejette (197-224) le vote de procédure sur la loi de défense contenant trois textes sur les puces", ref(15)],
    ["10/12/2026", "Un vote de la Chambre sur des mesures anti-Chine est annoncé, dans l’affaire Nvidia et Megaspeed", ref(14)],
    ["21/12/2026", "Cinq textes inscrits au vote (deux tiers requis)", ref(13)],
    ["21/12/2026 ?", "Vote à main levée de textes technologiques (date et liste non vérifiées)", ref(12)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Puces : un vote annoncé, un résultat inconnu", "sub"),
    P("Après l’échec du 10/12 (197 voix contre 224), les mesures sur les puces ont été reprises en cinq textes soumis lundi à la procédure de suspension des règles, qui exige les deux tiers des voix. Un article de Bloomberg Government évoque l’adoption à main levée de textes technologiques bipartisans, dont l’un interdirait à certaines sociétés d’acheter du matériel de fabrication à des rivaux américains ; il ne donne ni date lisible ni liste complète, et ne permet pas d’affirmer que les cinq textes sont passés. " + ref(12, 13, 15) + " " + conf("spéculatif")),
    P("Nvidia, Megaspeed : l’enquête sert de levier", "sub"),
    P("Un extrait attribue à l’affaire Megaspeed, client de Nvidia à Singapour, soupçonné d’avoir contribué à la contrebande de puces vers la Chine, le regain de soutien aux textes ; Megaspeed dit mener une enquête interne et coopérer. Une disposition citée interdirait l’exportation des puces Blackwell vers la Chine pendant dix-huit mois. Nous n’avons lu aucun texte. " + ref(14) + " " + conf("spéculatif")),
    P("Ukraine et Golfe : rien de daté d’hier", "sub"),
    P("Aucune information datée du 21/12 sur les pourparlers russo-ukrainiens ni sur le détroit d’Ormuz n’a été retrouvée ; les derniers faits connus restent ceux de l’édition n° 029 (attaques de pétroliers du 17/12, Brent à 88,75 $ le 18/12 selon un extrait). " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces d’IA : la Chambre a voté ou va voter, le résultat manque", "title"),
              Spacer(0, 2),
              P("Le Congrès ferme sa session sur un durcissement vis-à-vis de la Chine, dont nous ne pouvons pas encore mesurer l’ampleur.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Les accusations visant Megaspeed sont des affirmations rapportées, non établies ici.", "note")]),
])

tech1 = []
tech1 += qa("1. Que sait-on du premier jour ?",
            "Anthropic (ANT) devait rejoindre le Nasdaq-100 avant l’ouverture du 21/12, selon la règle d’entrée rapide annoncée par Nasdaq le 3/12. Un récit juge la séance décevante et cite le Wall Street Journal pour une valeur d’environ 1 900 Md$ ; la clôture du titre n’a pas été retrouvée. " + ref(3, 16, 18) + " " + conf("spéculatif"))
tech1 += qa("2. Que valait le titre avant ?",
            "Le titre a clôturé à un record de 121,04 $ le 3/12 (+8,28 %) et, d’après l’édition n° 029, près de 155 $ le 18/12 pour environ 2 000 Md$. Introduction à 83 $ le 19/11. Si la valeur de 1 900 Md$ est exacte, elle représente un recul d’environ 5 % depuis cette référence : calcul HUGINN, dont le nombre d’actions n’est pas vérifié. " + ref(16, 18) + " " + conf("spéculatif"))
tech1 += qa("3. Pourquoi cela compte-t-il ?",
            "Les analystes avaient prévenu que l’entrée dans un indice n’assure pas la hausse : SpaceX avait reculé d’environ 7 % le jour de son entrée au Nasdaq-100 en juillet. Une analyse parle d’une demande réelle mais d’une offre en surplomb, c’est-à-dire des déblocages d’actions à venir. " + ref(16, 17) + " " + conf("probable"))
tech1 += qa("4. Qu’est-ce qui manque ?",
            "Ni la clôture, ni le volume, ni la pondération réelle d’Anthropic dans l’indice ne sont connus. Les estimations d’achats forcés (19 Md$ chez JPMorgan, la moitié selon une autre analyse) citées en édition n° 029 n’ont pas pu être rapprochées d’un chiffre d’exécution. " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "La clôture de lundi et de mardi, le volume de la séance, les déblocages d’actions annoncés (5/01 selon l’édition n° 029) et tout communiqué de Nasdaq sur le rééquilibrage.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Anthropic : un premier jour au Nasdaq-100 qui n’a laissé aucun chiffre vérifiable", "title"), Spacer(0, 2),
              P("Entrée dans l’indice, valeur d’environ 1 900 milliards, récit de déception ; la clôture reste à retrouver.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le plus instructif est ce que l’on <b>ne sait pas : sans clôture ni volume, l’hypothèse d’une « vente sur la nouvelle » reste une hypothèse, mais elle est désormais plausible, car l’achat indiciel était connu à l’avance.</b> "
                       "Objection : une séance ne tranche rien sur la tendance. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour le calendrier.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action fait l’objet de cette page. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés et des mécanismes généraux. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Entrée prévue au Nasdaq-100 le 21/12 ; record à 121,04 $ le 3/12 ; un récit isolé de séance décevante ; une valeur citée d’environ 1 900 Md$. " + ref(3, 16, 18)),
    P("Le mécanisme du « jour J »", "sub"),
    P("Un fonds indiciel achète le titre à la clôture du jour d’entrée, quelle que soit la valorisation. Les arbitragistes qui l’ont anticipé en amont ont intérêt à vendre à ce moment, quand la demande forcée est maximale : le cours peut alors fléchir précisément le jour de l’achat. Mécanisme général, non tiré d’une source du jour ; l’analyse sur l’offre en surplomb va dans ce sens. " + ref(17) + " " + conf("spéculatif")),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un récit de « déception » nourrit la thèse de la vente sur la nouvelle ; les détenteurs libérés ont intérêt à un titre fort avant les déblocages ; les fonds indiciels n’ont aucun choix. Personne n’a été interrogé. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Repère", "Valeur", "Source"],
    ["Introduction (19/11)", "83 $", ref(18)],
    ["Record du 3/12", "121,04 $", ref(18)],
    ["Cours du 18/12", "≈ 155 $ (éd. n° 029)", "—"],
    ["Valeur citée le 21/12", "≈ 1 900 Md$", ref(3)],
], [96, (FULLW - 16) / 2 - 146, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : lire l’écart", "sub"),
         P("<i>Calcul HUGINN : de 121,04 $ à 155 $, le titre gagne environ 28 % en deux semaines ; de 83 $ à 155 $, environ 87 %. Un recul de 5 % depuis 2 000 Md$ resterait donc petit face à la hausse précédente. Un indice ne retient pas un titre sur une séance : il fixe un acheteur ponctuel et révèle la profondeur du marché.</i>"),
         P("Trois scénarios pour les prochains jours", "sub"),
         P("<b>A. Digestion</b> : le titre se stabilise après la séance d’entrée. " + conf("spéculatif")),
         P("<b>B. Correction</b> : la baisse se prolonge tant que l’offre l’emporte. " + conf("spéculatif")),
         P("<b>C. Rebond</b> : l’indice donne un nouvel appui, les volumes de Noël amplifient. " + conf("spéculatif")),
         P("<i>À surveiller : clôtures du 21 et du 22/12, volumes, dates de déblocage.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("L’entrée à l’indice : quand l’achat connu d’avance se retourne contre le titre", "title"),
              Spacer(0, 2),
              P("Un événement attendu par tous peut se transformer en moment de vente : mécanisme, chiffres connus et inconnues.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un flux d’achat connu d’avance <b>ne soutient pas le cours : il offre une liquidité à ceux qui veulent sortir, et son effet se mesure sur plusieurs séances, pas sur une.</b> "
                       "Objection : nous n’avons aucun chiffre de clôture. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité n’est assez solide aujourd’hui.</b> Candidate examinée puis écartée : un calendrier de déblocages d’actions et d’événements d’indice pour investisseurs individuels."),
    opp("Le besoin", "Le cas d’Anthropic montre que le calendrier d’offre (déblocages) et la demande forcée (indices) pèsent sur un titre. Le besoin d’information existe ; il n’est pas démontré qu’il soit payant. " + ref(16, 17)),
    opp("Le client", "Investisseurs individuels actifs et petits gestionnaires. Estimation non chiffrée ; ils disposent déjà de calendriers gratuits publiés par les courtiers et les médias."),
    opp("Concurrence", "Terminaux de données, courtiers, agrégateurs et sites de calendriers existent déjà ; aucune comparaison de tarifs n’a été faite. La barrière à l’entrée est faible."),
    opp("Risque", "Un outil qui signale quand vendre ou acheter peut relever du conseil en investissement et d’une réglementation que HUGINN n’a pas étudiée. Risque élevé."),
    opp("Prochain test", "Si l’idée vous intéresse : interroger dix investisseurs actifs pour savoir s’ils paieraient pour ce calendrier ; moins de trois réponses positives, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Aucune opportunité assez solide ; une idée examinée et écartée", "title"),
              Spacer(0, 2),
              P("Dire qu’il n’y a rien de convaincant est une information aussi utile qu’une idée de plus.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un besoin d’information <b>n’est une opportunité que s’il est assorti d’une disposition à payer et d’un avantage que les courtiers n’ont pas déjà.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>PCE</b> (<i>personal consumption expenditures</i>) est l’indice de prix des dépenses de consommation des ménages américains, calculé par le Bureau d’analyse économique. Sa version « sous-jacente » exclut l’alimentation et l’énergie. C’est l’indice d’inflation que la Fed utilise pour sa cible de 2 %. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Il sort mercredi et les prévisions du PCE sous-jacent sont serrées (0,2 à 0,26 % sur le mois ; 3,3 % sur un an). " + ref(9, 10)),
    P("Différence avec l’indice des prix à la consommation", "sub"),
    P("Le CPI mesure le panier d’achats des ménages ; le PCE couvre un champ plus large, y compris des dépenses payées par des tiers (santé), et se met à jour plus vite quand les consommateurs changent d’achats. Il en résulte en général un chiffre un peu plus bas que le CPI."),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si le sous-jacent est à 3,3 % sur un an et la cible à 2 %, l’écart est de 1,3 point ; une hausse mensuelle de 0,26 % correspond à environ 3,2 % en rythme annualisé, 0,2 % à 2,4 %."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit rien sur les anticipations d’inflation ni sur le marché du travail, et un mois isolé est bruité."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le sous-jacent mensuel plutôt que l’indice d’ensemble.", "bodyl"),
    P("– L’écart avec les prévisions, plus que le niveau.", "bodyl"),
    P("– La réaction du rendement à dix ans le jour de la publication.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le PCE sous-jacent : la jauge d’inflation de la Fed", "title"),
              Spacer(0, 2),
              P("Pourquoi quelques centièmes de point font bouger les marchés.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le PCE rappelle qu’une banque centrale <b>ne réagit pas à un prix mais à un indice choisi</b> : la cible de 2 % porte sur celui-ci, et l’écart se lit en centièmes. "
                       "Reste qu’un mois ne fait pas une tendance.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un événement d’indice sans clôture lisible ne se commente pas, il se suit. " + ref(3), "bodyl"),
    P("– Une adoption « annoncée » n’est pas un vote : vérifier le résultat. " + ref(12, 13), "bodyl"),
    P("– Quand les prévisions sont serrées, l’écart décide, non le niveau. " + ref(9, 10), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mardi 22 : séance américaine ordinaire ; mercredi 23 à 14 h 30 (Paris) : PCE de novembre ; jeudi 24 : séance écourtée ; vendredi 25 : Bourses américaines fermées (calendrier général). " + ref(9, 10)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Déblocages d’actions d’Anthropic à partir du 5 janvier 2027 selon l’édition n° 029 ; prochaine réunion de la Fed, dont la date divergeait déjà entre sources (27/01 ou 17/03/2027) : non revérifiée."),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un recul prolongé d’Anthropic qui entraîne les introductions récentes. " + ref(16) + " " + conf("spéculatif"), "bodyl"),
    P("– Un PCE plus fort que prévu qui fait remonter les taux longs. " + ref(9, 10) + " " + conf("spéculatif"), "bodyl"),
    P("– Une séance de Noël sans liquidité qui amplifie les mouvements. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide aujourd’hui (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les achats indiciels contre l’offre libérée. " + ref(17), "bodyl"),
    P("– Les contrôles à l’exportation comme levier politique. " + ref(13, 14), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Séance calme", "PCE conforme, volumes réduits avant Noël",
     "Indices stables, rendement à dix ans inchangé"],
    ["B. Vente sur la nouvelle", "Prolongation du recul d’Anthropic après l’entrée à l’indice",
     "Pression sur les valeurs d’IA récentes"],
    ["C. Choc extérieur", "PCE élevé, riposte chinoise sur les puces, attaque dans le Golfe",
     "Taux longs ou Brent en hausse, pression sur la croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un événement d’indice sans chiffre, un vote sur les puces sans résultat et un indicateur d’inflation attendu mercredi.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché monte sur quelques titres, et <b>la semaine testera moins l’appétit pour l’IA que la capacité d’Anthropic à absorber la sortie de ceux qui avaient acheté l’entrée à l’indice.</b> "
               "La donnée à attendre est le PCE du 23 décembre. "
               "Objection : la clôture d’Anthropic n’est pas connue. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "S&P 500 climbs 0.66% to 7,349.16, extends four-session winning streak", "CEO Economy", "21/12/2026 (d’après l’adresse)",
        "https://ceoeconomy.com/article/nyse-market-close-2026-12-21", "secondaire"),
    src(2, "US Close 21 Dec 2026: S&P 500 +0.66%, GM +7.44%", "Swingfolio", "21/12/2026",
        "https://swingfolio.com/daily/us/2026-12-21/afternoon", "secondaire"),
    src(3, "U.S. Stocks Rise as AI Risks, Fed Rates and Oil Weigh", "Eurasia Business News", "22/12/2026 (d’après l’adresse)",
        "https://eurasiabusinessnews.com/2026/12/22/stock-market-today-december-21-2026-dow-sp-500-and-nasdaq-extend-rally-to-four-straight-gains/", "secondaire"),
    src(4, "Wall Street opens Christmas week higher as tech rebound extends and the 10-year yield holds above 5 %…", "Vistap Global", "21/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://vistapglobal.com/wall-street-opens-christmas-week-higher-as-tech-rebound-extends-and-the-10-year-yield-holds-above-5-ant-apo-asts-eprx-googl-hack-modd-nvda-ser-spcx/", "secondaire"),
    src(5, "S&P 500 of the Day: Auto Stocks Outperform the Market", "Aktiencheck", "21/12/2026 (d’après l’adresse)",
        "https://aktiencheck.de/en/artikel/sp-500-analyse-des-tages-21-12-2026", "secondaire"),
    src(6, "US Treasury Yield Falls to 4.88% as Stocks Set to Rise", "Journal Arta", "14/12/2026 (d’après l’adresse)",
        "https://journalarta.com/en/2026/12/14/us-treasury-yield-falls-stocks-inflation-data/", "secondaire"),
    src(7, "Bitcoin stalls below $44,000 as ETF outflows raise doubts over sustained demand", "The Block", "16/12/2026 (d’après l’adresse)",
        "https://theblock.co/news/markets/2026-12-16-bitcoin-stalls-below-44000-etf-outflows-raise-doubts-over-sustained-demand-455803", "secondaire"),
    src(8, "Price of Bitcoin 12/16/2026", "Fortune", "16/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://fortune.com/article/price-of-bitcoin-12-16-2026/", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(9, "Week in Focus – 21st-24th December 2026: Highlights include US PCE, Chinese LPR, Tokyo CPI, Minutes from RBA and BoC", "Newsquawk", "décembre 2026",
        "https://www.newsquawk.com/headlines/week-in-focus--21st-24th-december-2026-highlights-include-us-pce-chinese-lpr-tokyo-cpi-minutes-from-rba-and-boc", "secondaire"),
    src(10, "Week ahead: could the US PCE report fuel a last-minute Santa rally?", "FXStreet", "18/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.fxstreet.com/analysis/week-ahead-could-the-us-pce-report-fuel-a-last-minute-santa-rally-202612180934", "secondaire"),
    src(11, "Take Five: festive cheer or time to lie down", "Euronext (texte de presse)", "18/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://live.euronext.com/en/financial-news/take-five-festive-cheer-or-time-lie-down", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(12, "House approves AI chip control legislation in lame duck push", "Bloomberg Government", "date non lue",
        "https://news.bgov.com/bloomberg-government-news/house-approves-ai-chip-control-legislation-in-lame-duck-push", "secondaire"),
    src(13, "House Votes Monday on 5 Chip Bills; One Would 4x a Fine Cap", "FourWeekMBA", "décembre 2026 (date non lue)",
        "https://fourweekmba.com/ai-house-votes-monday-on-5-chip-bills-one-would-4x-a-fine-cap/", "secondaire"),
    src(14, "US House to consider bill with new China tech curbs amid Nvidia scandal", "Korea Times", "10/12/2026 (d’après l’adresse)",
        "https://www.koreatimes.co.kr/world/20261210/us-house-to-consider-bill-with-new-china-tech-curbs-amid-nvidia-scandal", "secondaire"),
    src(15, "House Stalls NDAA Chip Curbs 197-224; 14 Republicans Defect", "FourWeekMBA", "décembre 2026 (date non lue)",
        "https://fourweekmba.com/ai-house-stalls-ndaa-chip-curbs-197-224-14-republicans-defect/", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(16, "Anthropic shares rise as Nasdaq-100 inclusion is scheduled for December 21 under fast entry rule", "Finviz", "décembre 2026 (date non lue)",
        "https://finviz.com/news/430113/anthropic-shares-rise-as-nasdaq-100-inclusion-is-scheduled-for-december-21-under-fast-entry-rule", "secondaire"),
    src(17, "Anthropic’s Nasdaq-100 entry: the demand is real but so is the supply overhang", "HackerNoon", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://hackernoon.com/anthropics-nasdaq-100-entry-the-demand-is-real-but-so-is-the-supply-overhang", "secondaire"),
    src(18, "Anthropic Stock Hits a Record as It Gets Fast-Tracked Into the Nasdaq-100", "24/7 Wall St.", "04/12/2026 (d’après l’adresse)",
        "https://247wallst.com/investing/2026/12/04/anthropic-stock-hits-a-record-as-it-gets-fast-tracked-into-the-nasdaq-100/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 22 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; la clôture d’Anthropic du 21/12, la clôture du Nasdaq-100, le résultat du vote de la Chambre, les textes de loi, les statistiques officielles et les communiqués de banques centrales n’ont pas été lus ; "
             "le Brent à 88,75 $ (18/12) provient d’un extrait dont l’éditeur n’est pas identifié, et la valeur d’environ 1 900 Md$ d’Anthropic d’un récit unique citant le Wall Street Journal ; "
             "le rendement à dix ans diverge (4,88 % le 14/12, « au-dessus de 5 % » dans un titre du 21/12) ; les faits sur l’Ukraine, le Golfe, l’or et le yen n’ont pas pu être actualisés ; la définition de la page 9 est générale. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
