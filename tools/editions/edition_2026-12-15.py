"""HUGINN Daily Brief — édition n° 023, mardi 15 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-15.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mardi 15 décembre 2026"
ED = "Édition n° 023"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "023")


HEADLINE = ("Wall Street recule de plus de 1 % avant les résultats d’Oracle, "
            "le budget américain est sauvé et Nvidia découvre l’ampleur des enquêtes")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mardi matin, avant l’ouverture européenne : dernière clôture américaine = lundi 14/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Lundi, le S&amp;P 500 a effacé un gain de près de 1 % pour finir à 6 984,58 (−1,15 %), la veille des résultats d’Oracle. "
         "Le Sénat a évité la paralysie budgétaire vendredi ; la Fed a relevé ses taux le 9 décembre et la BCE est attendue en hausse jeudi. "
         "Le 10-Q tardif de Nvidia révèle enquêtes fédérales et faiblesses de contrôle."),
    chart=dict(
        title="Variation des indices américains le lundi 14 décembre (clôture, %)",
        note=("Clôtures du 14/12 : Nasdaq Composite −1,18 %, S&amp;P 500 −1,15 %, Dow Jones −1,01 %, Russell 2000 −0,97 %. "
              "Calculs HUGINN à partir des points publiés par AP/Yahoo et Portfolio Terminal. Pas de photographie."),
        bars=[("Russell 2000", -0.97, RED), ("Dow Jones", -1.01, RED),
              ("S&P 500", -1.15, RED), ("Nasdaq Composite", -1.18, RED)],
        xmin=-2, xmax=2, step=1),
    big=dict(value="4,25 %",
             label="Borne haute de la fourchette cible de la Fed (4,00-4,25 %) depuis le 9 décembre : +25 points de base, 12 voix contre 0",
             note="Source secondaire ; aucun site de la Fed ouvert."),
    stories=[
        ("Wall Street : −1,15 % lundi",
         "Un gain initial de près de 1 % s’est évanoui ; puces, grandes valeurs technologiques et banques ont pesé avant Oracle."),
        ("Budget américain : fermeture évitée",
         "Le Sénat a voté vendredi le texte de la Chambre jusqu’au 19 mars (82 voix contre 14, selon un compte rendu)."),
        ("Nvidia : enquêtes SEC, DOJ, Commerce",
         "Le 10-Q tardif mentionne aussi une assignation d’un grand jury et des faiblesses de contrôle interne."),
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
items += item(1, "Wall Street : un gain effacé lundi", "Marchés", "probable",
              "Clôtures du 14/12 : S&amp;P 500 6 984,58 (−1,15 %), Dow 48 499,55 (−1,01 %), Nasdaq 23 308,75 (−1,18 %), Russell 2000 2 620,58 (environ −1 %) ; le VIX aurait gagné 5,9 % à 24,61 selon un seul récapitulatif. " + ref(1, 2, 3))
items += item(2, "Oracle publie après la clôture", "Marchés", "spéculatif",
              "Les résultats d’Oracle étaient attendus lundi après la séance ; aucun compte rendu n’a été retrouvé et nous ne savons rien de la réaction des cours. " + ref(4))
items += item(3, "La Fed relève ses taux à 4,00-4,25 %", "Économie", "probable",
              "Le 9/12, hausse de 25 points de base, 12 voix contre 0 ; les projections médianes placent le taux de 2027 à 4,6 % et plusieurs responsables voient de nouvelles hausses. " + ref(6, 7))
items += item(4, "BCE : décision attendue jeudi 17", "Économie", "spéculatif",
              "Les aperçus attendent +25 points de base, à 2,75 % pour le taux de dépôt, et une nouvelle hausse en mars ; la BoE n’a pas pu être recoupée aujourd’hui. " + ref(8, 9))
items += item(5, "Budget fédéral : fermeture évitée", "Géopolitique", "probable",
              "Le Sénat a adopté le 11/12 le texte de la Chambre, qui finance l’État jusqu’au 19 mars ; la signature présidentielle reste à confirmer. " + ref(10, 11, 12))
items += item(6, "Nvidia : un 10-Q qui ouvre le dossier", "Technologie", "probable",
              "Déposé avec retard, le 10-Q décrit des enquêtes de la SEC, du DOJ, du Commerce et d’États, une assignation de grand jury et des faiblesses de contrôle interne. " + ref(13, 14, 15))
items += item(7, "Brent : environ 84 $ vendredi", "Marchés", "spéculatif",
              "Un marché de prédiction affiche 83,80 $ le 11/12 (−5,7 % en 24 h) ; un autre relevé non daté donne 85,06 $ ; aucun cours du lundi. " + ref(5))
items += item(8, "Capital-risque et rachats d’IA", "Entrepreneuriat", "spéculatif",
              "Rien de solide n’a été retrouvé aujourd’hui sur les levées ou rachats ; HUGINN ne comble pas le vide avec des rumeurs.")

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche. "
          "Mardi matin, les marchés européens et américains n’ont pas encore ouvert : les chiffres sont ceux de lundi. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant la semaine des banques centrales européennes", "title"),
              Spacer(0, 2),
              P("Mardi 15 décembre : Wall Street a cédé lundi, le budget américain est sauvé, Nvidia affronte un front judiciaire.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "6 984,58", "−1,15 %", "Clôture du 14/12 " + ref(1, 2)],
    ["Nasdaq Composite", "23 308,75", "−1,18 %", "Clôture du 14/12 " + ref(1, 2)],
    ["Dow Jones", "48 499,55", "−1,01 %", "Clôture du 14/12 " + ref(1, 2)],
    ["Russell 2000", "2 620,58", "≈ −1 %", "Clôture du 14/12 " + ref(2)],
    ["Rendement 10 ans US", "4,883 %", "—", "Vendredi 11/12, séance " + ref(4)],
    ["Brent", "≈ 83,80 $", "−5,7 % (24 h)", "Vendredi 11/12, marché de prédiction " + ref(5)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Un gain d’ouverture qui s’évapore", "sub"),
    P("Lundi, le S&amp;P 500 a gagné près de 1 % à l’ouverture avant de terminer en baisse de 81,59 points, à 6 984,58 ; il reste environ 2 % au-dessus de son niveau de début d’année. Le Dow a perdu 494,33 points et le Nasdaq 279,21. " + ref(1, 2, 3) +
      " Les récapitulatifs attribuent le retournement aux puces, aux grandes valeurs technologiques et aux banques, entre doutes sur le financement de l’IA et inquiétudes sur les taux ; ces explications sont celles des commentateurs, non vérifiées. " + conf("probable")),
    P("Oracle : le test de la veille", "sub"),
    P("Oracle devait publier ses résultats trimestriels lundi après la clôture ; la presse financière le présente comme le prochain test du débat sur le coût de l’IA. " + ref(4) +
      " Nous n’avons trouvé aucun chiffre publié ni aucune réaction après séance : HUGINN s’abstient. " + conf("spéculatif")),
    P("Ce qui manque", "sub"),
    P("Les cours de l’or, du bitcoin, de l’euro-dollar, les rendements du lundi et les marchés asiatiques de mardi n’ont pas été retrouvés avec date et heure fiables. Nous ne les publions pas. Les repères de vendredi (rendement, Brent) sont donnés comme tels."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Une baisse de plus de 1 % la veille d’un test sur l’IA", "title"),
              Spacer(0, 2),
              P("Mardi matin, avant l’ouverture : les chiffres sont ceux de la dernière clôture américaine, le lundi 14 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire. Brent : marché de prédiction, non un cours de référence.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une séance qui commence en hausse et finit en baisse dit plus sur la nervosité que sur le niveau : <b>les investisseurs vendent la force avant d’avoir lu les résultats d’Oracle.</b> "
                       "Objection : une séance ne fait pas une tendance, et le VIX à 24,6 reste loin d’une panique. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["9 déc.", "Fed : hausse de 25 pb à 4,00-4,25 %", "Fait rapporté " + ref(6, 7)],
    ["17 déc.", "BCE : décision attendue", "Aperçus de presse " + ref(8, 9)],
    ["17 déc.", "Banque d’Angleterre : décision", "Repris de l’éd. 022, non recoupé"],
    ["26-27 janv.", "Réunion de la Fed", "Repris de l’éd. 021, non revérifié"],
], [48, 118, (FULLW - 16) / 2 - 166])

eco_cols = [
    P("Ce que la Fed a fait", "sub"),
    P("Le 9 décembre, la Fed a relevé sa cible de 25 points de base, à 4,00-4,25 %, par 12 voix contre 0, la deuxième hausse de 2026. Les projections médianes situent le taux de 2027 à 4,6 %, contre 4,1 % en septembre, et près de la moitié des responsables voient trois hausses l’an prochain. " + ref(6, 7) +
      " Le président Kevin Warsh n’a pas déposé de point au diagramme et a dit « être sur la bonne voie ». " + ref(7) + " " + conf("probable")),
    P("Les marchés ce jour-là", "sub"),
    P("Selon Reuters repris par Kitco, les rendements ont reculé et la courbe 2-10 ans s’est aplatie ; le S&amp;P 500 a lâché jusqu’à 1,4 % avant de finir à peu près inchangé. D’autres comptes rendus divergent sur le sens des rendements juste après l’annonce. " + ref(6) + " " + conf("probable")),
    P("L’étape européenne", "sub"),
    P("Un aperçu attend jeudi une hausse de 25 points de base de la BCE, à 2,75 % pour le taux de dépôt, et une autre en mars ; un autre texte indique que Christine Lagarde quitterait ses fonctions en février, ce que nous n’avons pas pu recouper, et qu’elle éviterait d’engager sa succession. " + ref(8, 9) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Fed a relevé, la BCE s’apprête à suivre", "title"),
              Spacer(0, 2),
              P("Un resserrement coordonné, mené par des banquiers centraux presque en fin de mandat.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une Fed qui relève et annonce davantage, une BCE qui s’y prépare : <b>le crédit renchérit des deux côtés de l’Atlantique alors que la croissance ralentit.</b> "
                       "Objection : les anticipations européennes viennent d’aperçus de presse et peuvent changer jeudi. "
                       + conf("spéculatif") + " pour la BCE ; " + conf("probable") + " pour la Fed.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Chambre : texte relais jusqu’au 19/03/2027, 344-74", ref(11)],
    ["09/12/2026", "Sénat : procédure sur son paquet échoue, 45-50", ref(11)],
    ["11/12/2026", "Sénat : texte de la Chambre adopté, 82-14", ref(10, 12)],
    ["12/12/2026", "Signature présidentielle : un compte rendu seulement", ref(12)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Une fermeture évitée à quelques heures", "sub"),
    P("Le Sénat a adopté vendredi 11 décembre, peu avant l’échéance de minuit, le texte relais de la Chambre qui finance la plupart des agences jusqu’au 19 mars. Un compte rendu donne 82 voix contre 14 ; la procédure avait recueilli 85 contre 14. " + ref(10, 12) + " " + conf("probable")),
    P("Un blocage levé contre un vote promis", "sub"),
    P("Le sénateur Rick Scott a retardé le scrutin de plusieurs heures pour obtenir un vote sur l’heure d’été permanente ; il a cédé après un message du président se disant favorable sans vouloir ralentir le financement ; son bureau attend un vote avant la fin de l’année. " + ref(12) + " " + conf("probable")),
    P("Le dossier iranien repoussé", "sub"),
    P("Le titre de Bloomberg Government indique que ce texte retarde la bataille sur la guerre en Iran ; nous n’avons pas lu l’article et ne pouvons préciser l’enjeu. " + ref(10) + " " + conf("spéculatif")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("La signature est donnée par un seul compte rendu (samedi), contredit par un autre qui parle d’intention : le lecteur doit vérifier. Aucun fait fiable de décembre n’a été retrouvé sur l’Ukraine, la Chine ni le commerce international ; HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : le budget est voté jusqu’au 19 mars", "title"),
              Spacer(0, 2),
              P("La paralysie est écartée ; le calendrier de mars rouvre le débat.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que révèle le 10-Q ?",
            "Déposé avec retard, après un avis de dépôt tardif lié à l’enquête du conseil sur Jensen Huang ouverte le 8 novembre, il décrit des enquêtes de la SEC, du ministère de la Justice, du Commerce et de plusieurs États sur Megaspeed, le respect des contrôles à l’exportation et les décisions du conseil. " + ref(13, 15))
tech1 += qa("2. Quoi de nouveau ?",
            "Une assignation d’un grand jury sur Megaspeed, absente du 10-Q d’août, des amendes possibles à l’exportation et huit actions d’actionnaires (trois recours collectifs, cinq actions dérivées) depuis le 9 novembre. " + ref(13, 14) + " " + conf("probable"))
tech1 += qa("3. Quelle gouvernance ?",
            "Le conseil dit avoir reçu, par l’intermédiaire d’avocats externes, des assurances de hauts responsables de la Maison-Blanche selon lesquels l’État n’a pas de preuve d’infraction de M. Huang ; son salaire serait ramené à un dollar. " + ref(13, 14) + " " + conf("probable"))
tech1 += qa("4. Les comptes sont-ils fiables ?",
            "Nvidia a signalé des faiblesses significatives du contrôle interne et indiqué que d’anciennes attestations ne devaient plus être invoquées ; la remise en ordre n’a pas de durée annoncée. " + ref(14, 15) + " " + conf("probable"))
tech1 += qa("5. Et le cours ?",
            "L’action aurait perdu environ 7,8 % le jour de l’avis de retard, selon un site spécialisé ; nous n’avons pas retrouvé la réaction après le dépôt. " + ref(15) + " " + conf("spéculatif"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Nvidia est le fournisseur central de l’IA : un doute sur ses contrôles et son conseil touche toute la chaîne qui finance des centres de calcul. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Nvidia : un 10-Q qui transforme un scandale en dossier réglementaire", "title"), Spacer(0, 2),
              P("Enquêtes fédérales, assignation, faiblesses de contrôle : le texte fixe la liste des risques.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un 10-Q n’est pas un jugement ; <b>c’est la première fois que Nvidia met par écrit, sous sa responsabilité, l’étendue de ce que les autorités examinent.</b> "
                       "Objection : lister une enquête n’établit aucune faute, et le texte ne chiffre aucune sanction. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Les sujets du jour ne concernent ni Anthropic ni un autre éditeur d’outils utilisés par HUGINN. HUGINN n’a aucun conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("Le 10-Q mentionne Megaspeed bien plus souvent que celui d’août, où ce nom était absent ; il liste des enquêtes fédérales et d’États, une assignation de grand jury et des actions d’actionnaires. " + ref(13, 14)),
    P("Le mécanisme", "sub"),
    P("Quand les contrôles internes d’un fournisseur de puces ne sont plus attestés, ses clients, banques et assureurs doivent revoir leurs hypothèses : le risque n’est pas seulement celui de Nvidia, mais de ceux dont les contrats d’IA dépendent de ses livraisons. " + ref(14, 15)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Le conseil a intérêt à montrer la coopération et le soutien de l’exécutif ; les actionnaires plaignants, à démontrer un défaut de surveillance ; les autorités, à ne rien révéler avant d’agir. " + ref(13) +
      " <i>La mention d’assurances de la Maison-Blanche rassure sur le risque pénal mais n’éteint ni les procédures de la SEC ni les actions civiles.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["08/11", "Ouverture de l’enquête du conseil", ref(13, 15)],
    ["04-05/12", "Avis de dépôt tardif du 10-Q", ref(15)],
    ["09-10/12", "Dépôt du 10-Q et des enquêtes", ref(13, 14)],
], [58, (FULLW - 16) / 2 - 96, 38])
deep2 = [deep_tbl,
         P("Dates tirées d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Circonscrit</b> : les enquêtes restent sur Megaspeed et les exportations, sans effet sur l’activité. " + conf("spéculatif")),
         P("<b>B. Contagion de gouvernance</b> : clients et créanciers exigent des garanties, les contrats d’IA ralentissent. " + conf("spéculatif")),
         P("<b>C. Sanction lourde</b> : amendes ou restrictions d’exportation modifient la feuille de route. " + conf("spéculatif")),
         P("<i>À surveiller : un éventuel nouveau dépôt de la SEC, les actions dérivées, la réaction des clients et le rapport du conseil.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Quand le fournisseur central de l’IA devient un risque de contrepartie", "title"),
              Spacer(0, 2),
              P("Derrière la gouvernance de Nvidia, la fragilité d’une chaîne financée à crédit.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le dossier suggère que <b>le risque de l’IA ne se situe plus seulement dans les valorisations, mais dans la qualité de signature de ses fournisseurs.</b> "
                       "Objection : sans montant de sanction, l’analyse reste conditionnelle. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune opportunité assez solide aujourd’hui ; trois pistes examinées et écartées."),
    opp("Signal", "Le 10-Q de Nvidia décrit des enquêtes et des faiblesses de contrôle qui pèsent sur la chaîne de l’IA. " + ref(13, 14, 15)),
    opp("Piste 1", "Surveiller la gouvernance des fournisseurs d’IA pour les acheteurs. Écartée : demande plausible, mais les cabinets d’audit et agences de notation occupent déjà le terrain."),
    opp("Piste 2", "Outil de lecture automatique des dépôts réglementaires. Écartée : produit répandu, aucune niche nouvelle."),
    opp("Piste 3", "Service de conformité à l’exportation pour revendeurs de puces. Écartée : déjà examinée dans des éditions précédentes, sans demande démontrée."),
    opp("Risque", "Confondre un sujet d’actualité avec un marché ; les enquêtes peuvent aussi se conclure sans suite."),
    opp("Prochain test", "Si un client majeur d’IA exige publiquement des garanties de contrôle de son fournisseur, rouvrir le dossier."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : trois pistes écartées", "title"),
              Spacer(0, 2),
              P("Une actualité forte ne fait pas un marché.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Le silence est une conclusion honnête : <b>un risque de gouvernance se commente et se provisionne avant de se vendre.</b> "
                       "Le test à retenir est la demande exprimée par un acheteur, non le volume d’articles. "
                       + conf("spéculatif") + " pour la taille de toute niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>aplatissement de la courbe des taux</b> désigne le resserrement de l’écart entre les rendements longs et courts, par exemple 10 ans moins 2 ans. Quand les taux courts montent plus vite que les longs, la courbe s’aplatit ; si l’écart devient négatif, elle s’inverse. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Après la hausse de la Fed du 9 décembre, Reuters note que la courbe 2-10 ans s’est aplatie, le 10 ans reculant presque deux fois plus que le 2 ans. " + ref(6) +
      " Le marché semble parier que les hausses d’aujourd’hui limiteront la croissance et l’inflation demain."),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si le 2 ans passe de 4,0 % à 4,2 % et le 10 ans de 4,6 % à 4,5 %, l’écart tombe de 0,60 à 0,30 point : la courbe s’est aplatie de moitié sans que le niveau des taux ait baissé."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas pourquoi les longs rendements baissent : anticipation de récession, demande de refuge ou baisse de la prime de terme ; ces causes ont des conséquences différentes."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni la prime de terme, ni une prévision de récession, ni le taux neutre : c’est un écart observé entre deux échéances."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart 2-10 ans après la BCE et la BoE jeudi.", "bodyl"),
    P("– Les dissidences et la communication de la Fed en janvier.", "bodyl"),
    P("– Le crédit aux entreprises, premier à se resserrer.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’aplatissement de la courbe : ce que disent les taux longs d’une hausse des taux courts", "title"),
              Spacer(0, 2),
              P("Quand la banque centrale monte et que le marché ne la suit pas.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Une courbe qui s’aplatit est un message du marché à la banque centrale : <b>il accepte la hausse mais doute qu’elle dure.</b> "
                       "Reste que le détail des mouvements du 9 décembre diffère selon les récits.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une séance qui s’inverse en cours de journée trahit la fébrilité. " + ref(1, 2), "bodyl"),
    P("– La Fed monte et annonce davantage ; l’Europe suit. " + ref(6, 8), "bodyl"),
    P("– Le fournisseur central de l’IA est sous enquête. " + ref(13, 14), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Réaction à Oracle ; jeudi 17 : BCE attendue en hausse. " + ref(4, 8)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Fed les 26-27 janvier (éd. 021) ; départ attendu de la présidente de la BCE en février, non recoupé ; échéance budgétaire du 19 mars 2027. " + ref(9, 10)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un doute sur le financement des centres de calcul. " + ref(1, 4) + " " + conf("spéculatif"), "bodyl"),
    P("– Une sanction ou restriction visant Nvidia. " + ref(13) + " " + conf("spéculatif"), "bodyl"),
    P("– Un resserrement plus rapide que prévu. " + ref(6, 7) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide aujourd’hui (page 8).", "bodyl"),
    P("– Un crédit mieux évalué si la courbe signale la fin du cycle. " + ref(6), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Gouvernance et contrôle interne des acteurs de l’IA. " + ref(14, 15), "bodyl"),
    P("– Le message des courbes après la BCE. " + ref(6, 8), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Oracle rassure, BCE mesurée, enquêtes circonscrites",
     "Rebond des valeurs technologiques"],
    ["B. Surplace", "Résultats mitigés, hausses attendues",
     "Marchés sans direction, VIX élevé"],
    ["C. Aggravation", "Déception d’Oracle, ton dur des banques centrales, sanction contre Nvidia",
     "Baisse des valeurs d’IA ; crédit plus cher"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des taux qui montent, une IA qui dépend de fournisseurs sous enquête, un budget qui laisse quelques mois de répit.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : l’IA affronte désormais trois tests à la fois, le prix du crédit, les résultats de ses clients et la gouvernance de son fournisseur. "
               "<b>Le marché pardonne un test à la fois, rarement trois.</b> "
               "Objection : une partie des sources est indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Monday 12/14/2026", "AP via Yahoo Finance", "14/12/2026",
        "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-212215163.html", "secondaire"),
    src(2, "Stock Market Close December 14, 2026: S&P 500 6,984.58 (−1.15%)", "Portfolio Terminal", "14/12/2026",
        "https://portfolio-terminal.com/markets/stock-market-close/december-14-2026", "secondaire"),
    src(3, "Stock Market Today, December 14, 2026: Stocks Close Lower After Early Gains", "Stock Titan", "14/12/2026",
        "https://www.stocktitan.net/articles/stock-market-today-live-december-14-2026", "secondaire"),
    src(4, "S&P 500 gains 0.32% as falling oil eases pressure after Fed hike", "Journalarta", "12/12/2026",
        "https://journalarta.com/en/2026/12/12/sp-500-gains-0-32-as-falling-oil-eases-pressure-after-fed-hike/", "secondaire"),
    src(5, "Marché sur le prix du Brent (KXBRENTD)", "Kalshi", "11/12/2026 (d’après l’extrait)",
        "https://kalshi.com/markets/KXBRENTD", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(6, "US stocks and yields fall; Fed hikes, signals more rate increases", "Kitco (fil de presse)", "09/12/2026",
        "https://www.kitco.com/news/off-the-wire/2026-12-09/us-stocks-and-yields-fall-fed-hikes-signals-more-rate-increases", "secondaire"),
    src(7, "Fed Raises Rates 25 Basis Points at December Meeting, Projects Two or More Hikes in 2027. Warsh Says ‘We’re on the Right Track’", "Chase", "décembre 2026 (date non lue)",
        "https://www.chase.com/personal/investments/learning-and-insights/article/december-2026-federal-reserve-raises-rates-25-basis-points", "secondaire"),
    src(8, "ECB preview: Hiking home for Christmas", "ActionForex", "décembre 2026 (date non lue)",
        "https://actionforex.com/contributors/fundamental-analysis/663735-ecb-preview-hiking-home-for-christmas", "secondaire", reconstructed=True),
    src(9, "Only one more go: five questions for the ECB", "Euronext", "décembre 2026 (date non lue)",
        "https://live.euronext.com/en/financial-news/only-one-more-go-five-questions-ecb", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(10, "Senate Passes Bill to Avert Shutdown, Delaying Fight on Iran War", "Bloomberg Government", "11/12/2026 (d’après l’extrait)",
        "https://news.bgov.com/bloomberg-government-news/senate-passes-bill-to-avert-shutdown-delaying-fight-on-iran-war", "secondaire"),
    src(11, "Senate passes stopgap bill to keep government open", "Boston.com", "11/12/2026 (d’après l’adresse)",
        "https://www.boston.com/news/politics/2026/12/11/senate-passes-stopgap-bill-to-keep-government-open/", "secondaire", reconstructed=True),
    src(12, "Senate blasts through infighting with an assist from Trump to halt shutdown", "Fox News", "décembre 2026 (date non lue)",
        "https://www.foxnews.com/politics/senate-blasts-through-infighting-assist-from-trump-halt-shutdown", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(13, "Nvidia discloses SEC, DOJ and Commerce probes in its delayed 10-Q", "The Next Web", "décembre 2026 (date non lue)",
        "https://thenextweb.com/news/nvidia-probes-sec-doj-commerce-10-q-taiwan-fines-grand-jury", "secondaire"),
    src(14, "Nvidia 10-Q reveals grand jury subpoena, possible export fines and 8 shareholder lawsuits", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/nvidia-10-q-grand-jury-subpoena-export-fines/", "secondaire"),
    src(15, "Nvidia Delays Its 10-Q and Says Past Internal-Control Sign-Offs “Should No Longer Be Relied Upon”", "247WallSt", "05/12/2026 (d’après l’adresse)",
        "https://247wallst.com/investing/2026/12/05/nvidia-delays-its-10-q-and-says-past-internal-control-sign-offs-should-no-longer-be-relied-upon/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 15 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les résultats d’Oracle, la décision de la Banque d’Angleterre, "
             "l’or, le bitcoin, l’euro-dollar et les rendements du lundi n’ont pas été retrouvés ; le Brent vient d’un marché de prédiction ; la signature du budget n’est pas recoupée ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
