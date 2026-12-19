"""HUGINN Daily Brief — édition n° 027, samedi 19 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-19.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 19 décembre 2026"
ED = "Édition n° 027"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "027")

HEADLINE = ("La Bourse américaine gagne trois séances de suite, mais Micron chute de 6 % et le pétrole bondit de 5 % sur la semaine")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Samedi, marchés fermés : dernières clôtures du vendredi 18/12/2026 et décision de la Banque du Japon",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Vendredi, le S&amp;P 500 a gagné 1,46 % à 7 301,33 points, sa troisième hausse consécutive et +3,3 % sur la semaine, tandis que Micron cédait 6,2 % malgré des résultats records. "
         "La Banque du Japon a relevé son taux à 1,50 % par 7 voix contre 2 sans calmer le yen, autour de 161 pour un dollar. "
         "Les attaques de pétroliers du Golfe ont porté le Brent près de 90 dollars."),
    chart=dict(
        title="Taux directeurs au 18/12/2026 (%)",
        note=("Banque du Japon 1,50 % (décision du 18/12) ; BCE, taux de dépôt 2,75 % (17/12) ; Banque d’Angleterre 4,00 % (maintenu le 17/12, d’après l’édition précédente) ; "
              "Fed, borne haute de la fourchette 4,00–4,25 % (source unique, voir [24]). Chiffres issus de la presse ; aucun communiqué n’a pu être ouvert. Pas de photographie."),
        bars=[("Japon", 1.50, RED), ("BCE", 2.75, RED), ("Royaume-Uni", 4.00, RED), ("Fed (haut)", 4.25, RED)],
        xmin=0, xmax=5, step=1, decimals=2, signed=False),
    big=dict(value="−6,2 %",
             label="Variation de Micron à la clôture de vendredi (806,37 $), au lendemain d’un chiffre d’affaires record de 63,6 Md$",
             note="Deux sources donnent −6,22 % et −6,7 % (cours en séance) ; nous retenons la clôture."),
    stories=[
        ("Wall Street : trois séances de hausse",
         "S&amp;P 500 à 7 301,33 (+1,46 %), Nasdaq à 24 888,18 (+1,92 %), Dow à 49 574,63 (+1,23 %) ; les onze secteurs progressent."),
        ("Tokyo : 1,50 %, et le yen n’en profite pas",
         "Hausse de 25 pb par 7 voix contre 2, plus haut niveau depuis 1995 ; le dollar reste autour de 161 yens."),
        ("Golfe : huit pétroliers frappés en un jour",
         "Brent à 89,66 $ jeudi (+4 %), plus de 5 % de hausse sur la semaine ; l’IRGC annonce une « nouvelle phase » de contrôle d’Ormuz."),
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
items += item(1, "Wall Street : troisième hausse d’affilée", "Marchés", "probable",
              "Clôture du vendredi 18/12 : S&amp;P 500 7 301,33 (+1,46 %, +3,3 % sur la semaine), Nasdaq 24 888,18 (+1,92 %), Dow 49 574,63 (+1,23 %) ; les onze secteurs du S&amp;P 500 progressent. Un autre article donne un Dow et un Nasdaq légèrement différents. " + ref(1, 2, 3))
items += item(2, "Micron : record, puis −6,2 %", "Technologie", "probable",
              "Chiffre d’affaires de 63,6 Md$ contre 61,5 Md$ prévus par la société, prévision à 68 Md$ pour le trimestre suivant ; le titre clôture à 806,37 $ après une baisse intraséance de plus de 11 %, et l’indice des semi-conducteurs ne gagne que 0,1 %. " + ref(2, 4, 5))
items += item(3, "Banque du Japon : 1,50 %, vote 7-2", "Économie", "probable",
              "Hausse de 25 pb, plus haut niveau depuis 1995, en vigueur le 21/12 ; deux membres (Asada, Sato) votent contre ; pas de calendrier annoncé pour la suite. " + ref(7, 8, 9))
items += item(4, "Le yen reste faible", "Marchés", "probable",
              "Le dollar a touché près de 160,80 yens à l’annonce, puis est remonté vers 161,5–161,7 ; Tokyo promet une action « décisive » sans intervenir, d’après les articles lus. " + ref(10, 11, 12))
items += item(5, "Pétrole : plus de 5 % en une semaine", "Géopolitique", "probable",
              "Brent à 89,66 $ à la clôture de jeudi (+4 %), WTI à 81,51 $ ; environ 90 $ vendredi en séance ; au moins huit pétroliers frappés en 24 heures, de Bassora à Fujairah. " + ref(13, 14, 15, 18))
items += item(6, "Cybersécurité : la rotation", "Technologie", "probable",
              "CrowdStrike gagne 5,8 % à 255,14 $ ; l’ETF BUG +6,7 % ; causes citées : relèvement d’objectif de Wells Fargo, rotation hors du matériel d’IA, violations récentes. Aucune cause unique. " + ref(2, 20, 21))
items += item(7, "Taux américains élevés", "Marchés", "spéculatif",
              "Le 10 ans américain aurait clôturé à 4,99 % jeudi, mais une autre note donne 4,85 % ; le PCE de novembre sort le mercredi 23/12 à 14 h 30, heure de Paris. Données contradictoires. " + ref(23, 24, 25))
items += item(8, "Bitcoin et or : repères du matin", "Marchés", "spéculatif",
              "Bitcoin autour de 44 400–44 800 $ et or autour de 3 650–3 700 $ l’once vendredi matin ; sources divergentes d’environ 50 $ pour l’or, aucune clôture retrouvée. " + ref(26, 27, 28))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Samedi, les marchés sont fermés : toutes les valeurs sont des clôtures du vendredi 18/12, sauf mention contraire. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations au terme d’une semaine de rebond", "title"),
              Spacer(0, 2),
              P("Samedi 19 décembre : les actions ont rebondi, la Banque du Japon a monté sans soutenir le yen, et le pétrole renchérit avec les attaques de navires.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 301,33", "+1,46 %", "Clôture vendredi 18/12 " + ref(2, 3)],
    ["Nasdaq Composite", "24 888,18", "+1,92 %", "Clôture vendredi 18/12 " + ref(1, 3)],
    ["Dow Jones", "49 574,63", "+1,23 %", "Clôture vendredi 18/12 " + ref(1, 3)],
    ["Micron", "806,37 $", "−6,22 %", "Clôture vendredi 18/12 " + ref(2, 4)],
    ["Brent", "89,66 $", "+4,04 %", "Règlement jeudi 17/12 (vendredi : ≈ 90 $, séance) " + ref(18, 19)],
    ["Dollar / yen", "≈ 161", "—", "Vendredi 18/12, séance, 160,8 à 161,7 " + ref(10, 11, 12)],
    ["Bitcoin · or (once)", "≈ 44 700 $ · ≈ 3 650 $", "—", "Vendredi matin, instantanés, sources divergentes " + ref(26, 27)],
], [96, 86, 52, FULLW - 234])

mk_cols = [
    P("Une semaine à +3,3 %, un secteur qui se désolidarise", "sub"),
    P("Le S&amp;P 500 progresse de 3,33 % sur la semaine depuis 7 066,17 ; le Nasdaq et le S&amp;P 500 affichent leur plus forte hausse sur trois séances depuis avril 2025, selon un article. La progression est large : onze secteurs sur onze en hausse, et les titres en hausse l’emportent par 2,62 contre 1 à la Bourse de New York. " + ref(1, 2, 3) + " " + conf("probable")),
    P("Micron : un record qui ne suffit pas", "sub"),
    P("Après un chiffre d’affaires de 63,6 Md$ et une prévision de 68 Md$ (consensus : 67,4 Md$), le titre perd 6,22 % ; il avait gagné environ 19 % la semaine précédente, et les analystes relèvent des marges plafonnées vers 87 %. L’indice des semi-conducteurs ne gagne que 0,1 % malgré un marché porté par le reste. " + ref(2, 4, 5) + " " + conf("probable")),
    P("Rotation vers la cybersécurité", "sub"),
    P("CrowdStrike (+5,8 %) et Palo Alto (+6 % vers un record) profitent d’un relèvement de Wells Fargo et de la sortie du matériel d’IA ; les sources ne s’accordent pas sur la cause principale. " + ref(20, 21, 22) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le marché monte, mais punit la déception d’un seul fabricant de puces", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : vendredi 18 décembre ; les marchés rouvrent lundi.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; deux articles divergent légèrement sur le Dow et le Nasdaq, nous suivons la majorité ; aucun prix n’a été vérifié sur une source primaire.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une hausse de 1,5 % de l’indice avec la baisse de 6 % de la valeur vedette de la mémoire dit que <b>le marché n’achète plus « l’IA » en bloc : il trie les bénéficiaires et reprend de l’exposition là où la surprise reste possible.</b> "
                       "Objection : une séance de vendredi, jour d’échéances d’options, est un test fragile. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["09/12", "Fed : hausse, fourchette 4,00–4,25 %", "Source unique " + ref(24)],
    ["17/12", "BCE : dépôt à 2,75 % ; BoE : statu quo", "Édition précédente " + ref(29)],
    ["18/12", "Banque du Japon : 1,50 %, vote 7-2", "Presse " + ref(7, 8, 9)],
    ["21/12", "Entrée en vigueur du taux japonais", "Presse " + ref(8)],
    ["23/12", "PCE de novembre et PIB final du T3 (États-Unis)", "Calendrier " + ref(23)],
], [40, 140, (FULLW - 16) / 2 - 180])

eco_cols = [
    P("Tokyo : monter sans convaincre", "sub"),
    P("La Banque du Japon a relevé son taux directeur de 1,25 % à 1,50 %, le plus haut niveau depuis 1995, par 7 voix contre 2 ; Toichiro Asada et Ayano Sato souhaitaient attendre. Le gouverneur Ueda n’a donné ni rythme ni calendrier, en rappelant que le yen pèse sur l’inflation. Le rendement du JGB à 10 ans a gagné environ 4 à 5 points de base, vers 2,70 %. " + ref(7, 8, 9, 10) + " " + conf("probable")),
    P("Pourquoi le yen ne réagit pas", "sub"),
    P("L’écart avec les États-Unis, où la Fed serait à 4,00–4,25 %, reste d’environ 2,75 points ; le dollar a oscillé entre 160,80 et 161,7 yens, et les positions spéculatives en faveur du yen sont devenues quasi nulles. Une source indique que les autorités n’ont pas agi malgré une rhétorique ferme ; une autre cite une tolérance américaine à une intervention seule de Tokyo. " + ref(11, 12, 24) + " " + conf("spéculatif")),
    P("États-Unis : le PCE devient le rendez-vous", "sub"),
    P("Le PCE de novembre sort mercredi 23 à 14 h 30 (Paris) : consensus de PCE total vers 3,7–3,8 % et de PCE sous-jacent vers 3,3–3,4 % selon les prévisions, qui divergent. Le 10 ans américain est donné à 4,99 % jeudi par une source et à 4,85 % par une autre. " + ref(23, 24, 25) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Banque du Japon monte, le yen ne suit pas : l’écart de taux commande", "title"),
              Spacer(0, 2),
              P("Troisième hausse de l’année à Tokyo ; la devise reste près des niveaux qui déclenchent les interventions.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une banque centrale qui monte et dont la monnaie baisse montre que <b>le niveau absolu du taux compte moins que son écart avec celui des autres, et que la bataille du yen se joue à Washington autant qu’à Tokyo.</b> "
                       "Objection : le taux de la Fed vient d’une source unique que nous n’avons pas pu recouper. "
                       + conf("probable") + " pour la décision ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["05/12/2026", "Cinq pétroliers en feu dans le détroit d’Ormuz, selon l’IRGC", ref(16)],
    ["15/12/2026", "Brent à environ 83 $, plus bas depuis quatre mois", ref(19)],
    ["17/12/2026", "Huit pétroliers frappés en 24 h ; Brent +4,04 % à 89,66 $", ref(14, 18)],
    ["18/12/2026", "L’IRGC annonce une « nouvelle phase » de contrôle d’Ormuz", ref(16)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Une guerre qui se déplace vers les routes", "sub"),
    P("Selon les sources de sécurité maritime citées par la presse, au moins huit pétroliers ont été touchés jeudi, de Bassora à Fujairah en passant par Ormuz, le plus grand nombre en une journée depuis le début de la guerre ; plus de la moitié des attaques de décembre visent des navires hors du détroit. Les analystes y voient l’effet du blocus naval américain sur les recettes de Téhéran. " + ref(15, 17, 18) + " " + conf("probable")),
    P("Les récits divergent", "sub"),
    P("L’armée iranienne affirme que les navires ont pénétré une zone interdite ou heurté des mines ; Washington rejette cette version. Un analyste de DBS situe les exportations du Golfe à 80–90 % de leur niveau d’avant-guerre, JPMorgan à 110 % : le baril manquant est donc contesté. " + ref(13, 16) + " " + conf("spéculatif")),
    P("Ce que cela coûte", "sub"),
    P("Le Brent a regagné environ 5,5 % en une semaine depuis un plus bas de quatre mois ; plusieurs articles évoquent un excédent mondial attendu en 2027, qui limiterait la hausse. " + ref(13, 15, 19) + " " + conf("probable")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Le pétrole paie la peur plus que le baril manquant", "title"),
              Spacer(0, 2),
              P("Les attaques sur les pétroliers s’étendent bien au-delà d’Ormuz ; les chiffres d’approvisionnement restent contestés.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Les récits de guerre sont des affirmations de parties au conflit.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Micron a publié jeudi après la clôture un chiffre d’affaires record de 63,6 Md$, au-dessus de sa propre prévision de 61,5 Md$ ; son action a perdu 6,22 % vendredi après une chute intraséance de plus de 11 %. " + ref(2, 4, 5) + " " + conf("probable"))
tech1 += qa("2. Pourquoi cela a-t-il déçu ?",
            "La prévision de 68 Md$ et de 43,50 $ par action dépasse le consensus (67,4 Md$ et 42,21 $), mais le trimestre de décembre était attendu comme le point bas de la marge brute, autour de 86 % ; une marge stable a été lue comme un sommet. " + ref(5, 6) + " " + conf("probable"))
tech1 += qa("3. Quel contexte de cours ?",
            "L’action avait gagné environ 19 % la semaine précédant la publication ; elle clôture à 806,37 $. " + ref(4, 5) + " " + conf("probable"))
tech1 += qa("4. Qui en a profité ?",
            "La cybersécurité : CrowdStrike +5,8 % à 255,14 $, Palo Alto près d’un record ; CrowdStrike rachète Zscaler en échange d’actions, de sorte que son cours détermine le prix de l’opération. " + ref(2, 20, 22) + " " + conf("probable"))
tech1 += qa("5. Et les agents d’IA ?",
            "Le 7 décembre, Bloomberg a rapporté que Nvidia, Microsoft, OpenAI et Notion préparaient un consortium sur l’interopérabilité des agents ; nous n’avons retrouvé aucun développement daté du 18/12. " + ref(30) + " " + conf("spéculatif"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Une publication record suivie d’une baisse de 6 % indique que le prix intégrait déjà davantage que le meilleur chiffre publié. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Micron : un record qui ne suffit plus", "title"), Spacer(0, 2),
              P("Chiffres supérieurs aux prévisions, marge jugée au plafond : le marché a vendu.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le même vendredi, la mémoire baisse et les logiciels de sécurité montent : <b>l’argent ne quitte pas l’IA, il se déplace de ce qui est cher et au sommet des marges vers ce qui bénéficie de ses effets secondaires.</b> "
                       "Objection : la rotation vient aussi d’un relèvement d’analyste et peut s’inverser lundi. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Les sujets du jour ne concernent ni Anthropic ni un autre éditeur d’outils utilisés par HUGINN. HUGINN n’a aucun conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("Micron : 63,6 Md$ de chiffre d’affaires, 68 Md$ prévus, titre à −6,22 %. Le S&amp;P 500 monte de 1,46 % le même jour, avec 11 secteurs sur 11 en hausse. " + ref(2, 4, 5)),
    P("Le mécanisme", "sub"),
    P("Un titre qui a gagné 19 % en une semaine intègre une forte surprise ; si la marge prévue est seulement stable, l’investisseur qui parie sur l’accélération vend. <i>Raisonnement général de HUGINN, non chiffré faute de données détaillées.</i>"),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Micron souligne le record et la prévision supérieure au consensus ; les critiques insistent sur la marge plafonnée et les dépenses d’investissement ; les analystes qui relèvent un objectif sur la sécurité y trouvent un thème pour 2027. Les causes des mouvements restent des hypothèses. " + ref(5, 6, 20) + " " + conf("spéculatif")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Chiffre d’affaires (trim.)", "63,6 Md$ (prév. 61,5)", ref(5, 6)],
    ["Prévision février", "68,0 Md$ ; 43,50 $/action", ref(5)],
    ["Micron, clôture 18/12", "806,37 $ (−6,22 %)", ref(2, 4)],
    ["CrowdStrike, clôture", "255,14 $ (+5,8 %)", ref(2)],
], [88, (FULLW - 16) / 2 - 138, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Digestion</b> : la mémoire se stabilise lundi, la rotation reste limitée. " + conf("spéculatif")),
         P("<b>B. Extension</b> : les ventes gagnent les autres fabricants de puces. " + conf("spéculatif")),
         P("<b>C. Reprise</b> : une demande confirmée des grands acheteurs ravive le secteur. " + conf("spéculatif")),
         P("<i>À surveiller : l’ouverture de lundi, le PCE du 23/12, les dépenses des grands clients d’IA.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("La mémoire d’IA : jusqu’où peut monter une marge à 86 % ?", "title"),
              Spacer(0, 2),
              P("Quand le meilleur trimestre de l’histoire ne fait pas monter le titre, c’est la durée des marges qui est en jeu.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un cycle de la mémoire se lit dans ses marges : <b>quand elles cessent de monter alors que les prix baissent à peine, le marché commence à parier sur le sommet, même si les ventes continuent de progresser.</b> "
                       "Objection : une marge stable pendant un trimestre ne prouve pas un sommet. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Une piste B2B à tester, mais sur un marché encombré : sécurité informatique managée pour les PME de 20 à 200 salariés. Besoin réel, différenciation à démontrer."),
    opp("Signal", "Les valeurs de cybersécurité ont mené la hausse du 18/12, avec des violations récentes aux États-Unis et des attaques facilitées par l’IA ; une grande opération (CrowdStrike–Zscaler) consolide le haut du marché. " + ref(2, 20, 22)),
    opp("Idée", "Un abonnement mensuel clé en main pour PME : sauvegardes testées, authentification forte, surveillance des comptes et exercice d’hameçonnage trimestriel, vendu via les cabinets comptables ou les assureurs."),
    opp("Client", "PME et cabinets de services de 20 à 200 salariés sans équipe sécurité ; décideur : dirigeant ou directeur administratif et financier."),
    opp("Concurrence", "Prestataires informatiques locaux, éditeurs de sécurité et assureurs cyber proposent déjà des offres ; la niche serait la vente par un prescripteur de confiance. <i>Appréciation HUGINN, non sourcée.</i>"),
    opp("Risque", "Responsabilité en cas d’incident, concentration des éditeurs, recrutement d’analystes rares, et clients qui ne paient qu’après une attaque."),
    opp("Prochain test", "Proposer l’offre à dix cabinets comptables et vingt dirigeants de PME : combien paient un audit de départ ? Moins de cinq engagements : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Protéger les PME des attaques assistées par l’IA : un besoin réel, un marché dense", "title"),
              Spacer(0, 2),
              P("Les grands éditeurs montent en Bourse ; la PME, elle, reste mal équipée.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("La rotation du 18/12 désigne la sécurité comme thème, mais <b>une action qui monte ne prouve pas qu’une PME paiera : le test à retenir est l’engagement prépayé.</b> "
                       "Les sources sur les violations sont indirectes. "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("La <b>prime de risque géopolitique</b> est la part du prix d’une matière première qui rémunère l’incertitude sur l’approvisionnement futur plutôt que la pénurie constatée aujourd’hui. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Les exportations du Golfe seraient à 80–90 % du niveau d’avant-guerre selon DBS, à 110 % selon JPMorgan, mais le Brent a gagné plus de 5 % en une semaine : le prix intègre la crainte d’un blocage, pas seulement un manque mesuré. " + ref(13, 15, 18)),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si le Brent monte de 83 à 90 dollars alors que les volumes livrés ne baissent pas, les 7 dollars de hausse mesurent la prime, soit environ 8 % du prix de départ."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas si la prime est justifiée : elle se réduit si le risque disparaît, et grimpe si une attaque touche une infrastructure. Elle ne se mesure qu’indirectement, par différence avec un prix de fondamentaux."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni le coût du fret ou de l’assurance maritime, qui rémunère un risque couru, ni la tension sur les stocks, qui rémunère un manque réel."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les volumes réels exportés, plus que les communiqués militaires.", "bodyl"),
    P("– Les primes d’assurance maritime dans le Golfe.", "bodyl"),
    P("– L’écart entre les échéances rapprochées et lointaines du Brent.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La prime de risque géopolitique : payer l’incertitude, pas le baril manquant", "title"),
              Spacer(0, 2),
              P("Ce que mesure un Brent qui monte quand les volumes exportés ne baissent pas forcément.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La prime de risque est l’endroit où la guerre entre dans le prix avant d’entrer dans les cuves : <b>elle monte vite sur une attaque, retombe vite sur une accalmie, et c’est pourquoi un baril à 90 dollars ne dit pas à lui seul combien de pétrole manque.</b> "
                       "Reste qu’elle ne se mesure que par comparaison avec un prix de référence discutable.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un marché qui monte peut punir un résultat record si la marge n’accélère plus. " + ref(2, 4, 5), "bodyl"),
    P("– Une hausse de taux ne soutient pas une devise quand l’écart reste large. " + ref(8, 11), "bodyl"),
    P("– Le pétrole intègre la peur avant le manque, et les chiffres d’offre sont contestés. " + ref(13, 18), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 21 : réouverture après les échéances d’options ; mercredi 23 à 14 h 30 (Paris) : PCE de novembre ; jeudi 24 : séance écourtée. " + ref(23)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Prochaine décision de la Fed : un article cite 80 % de chances d’une hausse le 27 janvier ; départ de Christine Lagarde en février selon une édition précédente. " + ref(24)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une intervention de change au Japon si le yen glisse vers 162–165. " + ref(11, 12) + " " + conf("spéculatif"), "bodyl"),
    P("– Un PCE plus fort que prévu qui relance les taux longs. " + ref(23, 24) + " " + conf("spéculatif"), "bodyl"),
    P("– Une extension des attaques de navires hors du Golfe. " + ref(15, 17) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Sécurité managée pour PME (page 8). " + ref(20, 22) + " " + conf("spéculatif"), "bodyl"),
    P("– Distinguer la demande réelle d’IA de la valorisation. " + ref(4, 5), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– La rotation entre matériel d’IA et logiciels. " + ref(20, 21), "bodyl"),
    P("– Le niveau de l’écart de taux dollar-yen. " + ref(11, 12), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Calme de fin d’année", "PCE conforme, pas de nouvelle attaque majeure, volumes réduits",
     "Indices stables, Brent vers 85–90 $"],
    ["B. Tension sur les taux", "PCE élevé, rendement à 10 ans américain au-dessus de 5 %",
     "Pression sur les valeurs de croissance et sur le yen"],
    ["C. Choc d’offre", "Attaques sur des installations ou un blocage prolongé d’Ormuz",
     "Brent nettement au-dessus de 90 $, inflation relancée"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des actions portées par le rebond, un yen sous pression, un pétrole qui intègre la peur.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché a repris des risques sur trois séances, mais <b>ses réactions à Micron, au yen et au baril montrent qu’il paie désormais l’incertitude plus cher que la croissance.</b> "
               "La donnée à attendre est le PCE du 23 décembre. "
               "Objection : plusieurs chiffres reposent sur des sources uniques. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Friday 12/18/2026", "Yahoo Finance (AP)", "18/12/2026",
        "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-212032624.html", "secondaire"),
    src(2, "Stocks close higher a third day: Nasdaq up 1.9%, S&P 500 gains 3.3% on the week", "The Company Chronicle", "18/12/2026 (d’après l’adresse)",
        "https://thecompanychronicle.com/story/stocks-close-nasdaq-up-1-9-percent-sp500-3-3-percent-week-micron-falls-6-2-percent-december-18-2026", "secondaire", reconstructed=True),
    src(3, "Stocks close higher for third day but Micron weighs on chip rally", "WHBL (dépêche)", "18/12/2026 (d’après l’adresse)",
        "https://whbl.com/2026/12/18/equities-climb-in-broad-rally-but-micron-warning-weighs-on-semis/", "secondaire", reconstructed=True),
    src(23, "Forecasting the upcoming week: US PCE inflation before the Christmas break", "FXStreet", "18/12/2026 (d’après l’adresse)",
        "https://www.fxstreet.com/analysis/forecasting-the-upcoming-week-us-pce-inflation-before-the-christmas-break-202612181729", "secondaire", reconstructed=True),
    src(24, "US PCE preview: inflation seen near 3.8% in the Fed's last read before a December hike", "investingLive", "décembre 2026 (date non lue)",
        "https://investinglive.com/central-banks/us-pce-preview-inflation-seen-near-3-8-in-the-fed-s-last-read-before-a-december-hike/", "secondaire", reconstructed=True),
    src(25, "Weekly Recap", "Longbridge", "décembre 2026 (date non lue)",
        "https://longbridge.com/en/news/309248462", "secondaire", reconstructed=True),
    src(26, "Bitcoin Price 18 Dec 2026: Why BTC Is Stuck at $44,700", "Admiral Markets", "18/12/2026",
        "https://admiralmarkets.com/analytics/traders-blog/bitcoin-price-today-18-december-2026", "secondaire", reconstructed=True),
    src(27, "Gold Price Today on December 18, 2026", "Yahoo Finance", "18/12/2026",
        "https://finance.yahoo.com/markets/commodities/articles/gold-price-today-december-18-110926001.html", "secondaire", reconstructed=True),
    src(28, "Current price of Bitcoin for Dec. 18, 2026", "Fortune", "18/12/2026",
        "https://fortune.com/article/price-of-bitcoin-12-18-2026/", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(7, "Bank of Japan raises rates to 1.5% in 7-2 vote and signals more hikes", "MLQ.ai", "18/12/2026 (d’après l’adresse)",
        "https://mlq.ai/news/bank-of-japan-raises-rates-to-15-in-7-2-vote-and-signals-more-hikes/", "secondaire", reconstructed=True),
    src(8, "Bank of Japan signals more rate hikes after 7-2 vote: how soon is the next one?", "investingLive", "18/12/2026 (d’après l’adresse)",
        "https://investinglive.com/central-banks/bank-of-japan-signals-more-rate-hikes-after-7-2-vote-how-soon-is-the-next-one-alt-headlines/", "secondaire", reconstructed=True),
    src(9, "BoJ Hikes Rate to 1.50% in Dec 2026, as Expected", "1Trader", "18/12/2026 (d’après l’adresse)",
        "https://1trader.com/en/boj-decision-2026-12-18/", "secondaire", reconstructed=True),
    src(10, "BoJ hikes and Yen yawns", "FXStreet", "18/12/2026 (d’après l’adresse)",
        "https://www.fxstreet.com/analysis/boj-hikes-and-yen-yawns-202612181159", "secondaire", reconstructed=True),
    src(11, "Yen slips as BOJ’s Ueda struggles to ‘out-hawk’ Fed", "The Japan Times", "19/12/2026 (d’après l’adresse)",
        "https://japantimes.co.jp/business/2026/12/19/markets/yen-slips-boj-ueda-fed", "secondaire", reconstructed=True),
    src(12, "USD/JPY at 161.48 Tests the Limits of US-Japan Intervention Tolerance", "Investing.com", "décembre 2026 (date non lue)",
        "https://www.investing.com/analysis/usdjpy-at-16148-tests-the-limits-of-usjapan-intervention-tolerance-200692795", "secondaire", reconstructed=True),
    src(29, "Daily Financial Breakfast 18 December 2026: 1.5% for BoJ and 2.75% for ECB as Both Raise Rates", "TMGM", "18/12/2026",
        "https://www.tmgm.com/eng/analysis/market-insight/morning-brief-2026-12-17", "secondaire", reconstructed=True),
]))
G.append(("Géopolitique et stratégie", [
    src(13, "Oil gains more than 5% this week as Iranian tanker attacks spread beyond Strait of Hormuz", "CNBC", "18/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/18/oil-prices-brent-wti-crude-iran-war.html", "secondaire", reconstructed=True),
    src(14, "Oil prices surge 4% as Iran escalates attacks on Middle East tankers", "CNBC", "17/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/17/oil-price-iran-war-strait-hormuz-tanker-attack.html", "secondaire", reconstructed=True),
    src(15, "Oil prices on pace for 5 per cent weekly gain as Iran escalates Hormuz attacks", "The National", "18/12/2026 (d’après l’adresse)",
        "https://www.thenationalnews.com/business/energy/2026/12/18/oil-prices-on-pace-for-5-per-cent-weekly-gain-as-iran-escalates-hormuz-attacks/", "secondaire", reconstructed=True),
    src(16, "At least six tankers hit near Hormuz as IRGC announces 'new phase' of control", "Euronews", "18/12/2026 (d’après l’adresse)",
        "https://www.euronews.com/2026/12/18/at-least-six-tankers-hit-near-hormuz-as-irgc-announces-new-phase-of-control", "secondaire", reconstructed=True),
    src(17, "Tanker Attacks Hit One-Day High as Iran Targets Gulf Oil Routes", "The Defense Post", "18/12/2026 (d’après l’adresse)",
        "https://thedefensepost.com/2026/12/18/iran-eight-oil-tankers/", "secondaire", reconstructed=True),
    src(18, "Oil recap: crude jumps circa 4% after at least 8 tanker attacks in 24 hours", "investingLive", "17/12/2026 (d’après l’adresse)",
        "https://investinglive.com/commodities/oil-recap-crude-jumps-circa-4-after-at-least-8-tanker-attacks-in-24-hours/", "secondaire", reconstructed=True),
    src(19, "Oil Price 18 Dec 2026: Brent Near $90 After Tanker Attacks", "Admiral Markets", "18/12/2026 (d’après l’adresse)",
        "https://admiralmarkets.com/analytics/traders-blog/oil-price-brent-90-tanker-attacks", "secondaire", reconstructed=True),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(4, "Stock Market Today, Dec. 18: Micron Stock Finds Its Footing After Post-Earnings Plunge Despite Record Results", "The Motley Fool", "18/12/2026 (d’après l’adresse)",
        "https://www.fool.com/coverage/stock-market-today/2026/12/18/stock-market-today-dec-18-micron-stock-finds-its-footing-after-post-earnings-plunge-despite-record-results/", "secondaire", reconstructed=True),
    src(5, "Micron earnings analysis: questions answered and next catalysts", "Investing.com", "18/12/2026 (date non lue)",
        "https://uk.investing.com/news/stock-market-news/micron-earnings-analysis-questions-answered-and-next-catalysts-93CH-5044577", "secondaire", reconstructed=True),
    src(6, "Micron Earnings 17 December 2026: Apple Rally vs $61.5bn", "Admiral Markets", "17/12/2026 (d’après l’adresse)",
        "https://admiralmarkets.com/analytics/traders-blog/micron-earnings-17-december-2026", "secondaire", reconstructed=True),
    src(20, "CrowdStrike Shares Rise as Investors Rotate Out of AI Hardware, Cyber Breaches Mount", "Benzinga", "18/12/2026 (d’après l’adresse)",
        "https://www.benzinga.com/trading-ideas/movers/26/12/64299934/crowdstrike-shares-rise-as-investors-rotate-out-of-ai-hardware-cyber-breaches-mount", "secondaire", reconstructed=True),
    src(21, "Stocks moving the most today: Live updates", "CNBC", "18/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/18/stocks-moving-the-most-today-live-updates.html", "secondaire", reconstructed=True),
    src(22, "The Market Keeps Rebounding Led by the Cybersecurity Sector. Stocks Climbed For a Third Straight Session.", "IBTimes", "18/12/2026 (date non lue)",
        "https://ibtimes.com/stocks-rise-cybersecurity-nike-disney-micron-3811092", "secondaire", reconstructed=True),
    src(30, "Nvidia, OpenAI, Microsoft Form Consortium to Boost AI Agent Interoperability", "Bloomberg", "07/12/2026 (d’après l’adresse)",
        "https://www.bloomberg.com/news/articles/2026-12-07/nvidia-openai-microsoft-unite-to-make-ai-agents-more-useful", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 19 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; le communiqué de la Banque du Japon, les données de la Fed et le communiqué de Micron n’ont pas été lus ; "
             "les clôtures du Dow et du Nasdaq diffèrent selon les articles ; le rendement du 10 ans américain (4,85 % ou 4,99 %), la fourchette de la Fed, l’or et le bitcoin reposent sur des sources uniques ou divergentes ; "
             "les chiffres d’offre pétrolière et les récits d’attaques sont ceux de parties ou d’analystes ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
