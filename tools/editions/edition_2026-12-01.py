"""HUGINN Daily Brief — édition n° 009, mardi 1er décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-01.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mardi 1er décembre 2026"
ED = "Édition n° 009"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "009")

HEADLINE = ("L’OPEP+ renvoie ses quotas 2027 à juin, l’Espagne bascule à droite "
            "et Wall Street finit novembre sur un rebond de l’IA")

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées au 30/11/2026 (clôtures) et au matin du 01/12 (heure de Paris)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le Nasdaq gagne 1,45 % lundi, mais le S&P 500 perd encore environ 3 % sur novembre. Dimanche, l’OPEP+ a "
         "décidé de ne pas décider : Irak et Kazakhstan contestent l’évaluation de leurs capacités, et la réponse "
         "est renvoyée au 6 juin 2027. Le même jour, les électeurs espagnols ont donné 184 sièges sur 350 à la droite "
         "et à l’extrême droite, tandis que le blocus du détroit d’Ormuz se poursuit."),
    chart=dict(
        title="Variation des indices américains lundi 30 novembre 2026",
        note=("Clôture du 30/11. Les sources donnent des écarts de quelques centièmes sur le S&P 500 ; HUGINN retient "
              "+0,65 % (valeurs du graphique arrondies au dixième). Même séance : or et bitcoin en baisse (−1,5 % à −2 % pour le bitcoin), non représentés. "
              "Pas de photographie."),
        bars=[("Nasdaq Composite", 1.5, RED), ("S&P 500", 0.7, RED), ("Dow Jones", 0.1, RED)],
        xmax=2, step=1),
    big=dict(value="184",
             label="sièges sur 350 pour le Parti populaire (132) et Vox (52) au Congrès espagnol ; la majorité est à 176",
             note=("Résultats du 29/11 à 99,99 % du dépouillement (CNBC, politicaelectoral.com) ; Aucun gouvernement n’est encore formé.")),
    stories=[
        ("L’OPEP+ s’en remet à juin 2027",
         "Pas de quotas 2027 : l’Irak conteste un plafond de 4,9 Mb/j et Riyad dément toute rupture avec Bagdad."),
        ("Sánchez quitte la tête du PSOE",
         "Le PP de Feijóo arrive premier avec 132 sièges ; une coalition avec Vox est attendue, pas confirmée."),
        ("Anthropic sous son prix d’introduction",
         "Cotée depuis le 19/11, l’action a clôturé le 24/11 sous les 83 $ du placement, après un bond de 34 % "
         "à l’ouverture."),
    ],
    toc=("Résumé p. 2 · Marchés p. 3 · Économie p. 4 · Géopolitique p. 5 · Technologie et IA p. 6–7 · "
         "Opportunité p. 8 · Concept p. 9 · Perspectives p. 10 · Sources p. 11"),
    band_right=["Analyse éditoriale : ne constitue pas un conseil en investissement.",
                "Résumé exécutif : page 2 · Sources et références : page 11"],
)

# ------------------------------------------------------------------ 2. résumé exécutif
def item(n, title, rubric, level, text):
    t = Table([[P(f'<font color="#8E252B">{n}</font>{NB}{NB}{title}', "item_t"),
                [P(rubric, "tag"), P(level, "tag2")]]], colWidths=[FULLW - 62, 62])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, P(text, "bodyl", leftIndent=12, rightIndent=62, spaceAfter=5.5)]


items = []
items += item(1, "Wall Street finit novembre sur un rebond tiré par l’IA", "Marchés", "probable",
              "Lundi, le Nasdaq Composite gagne 1,45 %, le S&amp;P 500 environ 0,65 %, vers 7 345 points, et le Dow "
              "Jones 0,10 %, à 50 823,73 ; le S&amp;P 500 reste environ 3 % sous son niveau de fin octobre. "
              + ref(1, 2) + " <i>Séance de fin de mois : "
              "le mouvement est net, sa durée ne l’est pas.</i>")
items += item(2, "Taux et dollar remontent, l’or et le bitcoin cèdent", "Marchés", "probable",
              "Le rendement à 10 ans américain finit entre 4,92 % et 4,98 % selon les sources ; l’or recule vers "
              "3 630-3 660 $ (environ −6 % sur novembre) et le bitcoin vers 58 500 $, pour son pire mois depuis juin "
              "2022. " + ref(1, 3, 4) + " Le marché attend toujours une hausse de la Fed le 9 décembre. " + ref(1))
items += item(3, "OPEP+ : les quotas 2027 attendront juin", "Géopolitique", "confirmé",
              "Réunis en ligne dimanche 29, les ministres entérinent une évaluation indépendante des capacités "
              "maximales, mais renvoient la décision sur les niveaux de production à leur réunion du 6 juin 2027, ou "
              "plus tôt si le marché l’exige. Les cibles du premier trimestre restent inchangées. " + ref(21, 22))
items += item(4, "L’Irak envisagerait de suspendre son adhésion à l’OPEP", "Géopolitique", "probable",
              "Trois sources citées par Reuters disent que Bagdad pèse une suspension ou un départ ; le ministère "
              "dément toute pression et parle d’un désaccord « purement technique ». Le ministre saoudien de l’Énergie "
              "répond que « l’OPEP ne se disloque pas ». " + ref(22, 23))
items += item(5, "Espagne : la droite et l’extrême droite obtiennent 184 sièges", "Géopolitique", "confirmé",
              "Le PP (132 sièges, 32,5 %) et Vox (52, environ 16 %) dépassent la majorité de 176 ; le PSOE conserve "
              "116 sièges (28,9 %) et Pedro Sánchez quitte la direction du parti. " + ref(18, 19, 20) +
              " <i>Reste à voir si Alberto Núñez Feijóo accepte un gouvernement avec Vox ou cherche une autre voie.</i>")
items += item(6, "Ormuz : mines, menaces et offre de réouverture « en deux jours »", "Géopolitique", "probable",
              "Les Gardiens de la révolution disent que deux pétroliers ont heurté des mines dimanche ; Abbas "
              "Araghchi maintient son plan de réouverture en deux jours si Washington remplit les conditions iraniennes, "
              "pendant que l’armée iranienne dit le détroit fermé tant que les États-Unis refusent. " + ref(24, 25, 26))
items += item(7, "Chine : l’industrie reste sous 50 ; zone euro : l’inflation à 4 % attendue en baisse", "Économie",
              "confirmé",
              "L’indice officiel des directeurs d’achat manufacturier est à 49,4 en novembre (49,3 en octobre) ; la "
              "production repasse à 50,5. " + ref(10, 11) + " L’inflation de la zone euro était de 4,0 % en octobre ; "
              "l’estimation rapide de novembre, publiée aujourd’hui, est attendue vers 3,9 %. " + ref(13, 15))
items += item(8, "Anthropic cote sous son prix d’introduction en Bourse", "Technologie", "probable",
              "L’action (ANT) a ouvert à 111,50 $ le 19/11 pour un prix de placement de 83 $, puis clôturé sous ce prix "
              "le 24/11. Les analystes sont partagés. " + ref(28, 29, 32) + " <i>Voir la page 6 pour la mention de "
              "conflit d’intérêts.</i>")

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> l’accès réseau de cette session n’a pas permis "
          "d’ouvrir les pages ; les faits reposent sur les titres, adresses et extraits renvoyés par un moteur de "
          "recherche, recoupés entre eux. Les pages ne sont pas relues en entier, et l’estimation rapide de l’inflation de la zone "
          "euro et l’ISM du 1er décembre n’étaient pas encore disponibles à l’arrêt des données. Rien ici ne constitue "
          "un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la journée", "title"),
              Spacer(0, 2),
              P("Les marchés américains ont clôturé lundi 30 novembre ; les données du mardi 1er décembre sont "
                "partielles. Les chiffres sont des clôtures du 30/11, sauf mention.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "≈ 7 345", "+0,65 % (mois ≈ −3 %)", "Clôture 30/11 " + ref(1, 2)],
    ["Nasdaq Composite", "≈ 24 479", "+1,45 %", "Clôture 30/11 ; niveau : calcul HUGINN " + ref(2)],
    ["Dow Jones", "50 823,73", "+0,10 %", "Clôture 30/11 " + ref(2)],
    ["Rendement du Trésor 10 ans", "4,92 à 4,98 %", "≈ +4 pb", "Clôture 30/11 ; sources divergentes " + ref(1, 2, 4)],
    ["Rendement du Trésor 2 ans", "4,78 %", "non relevée", "Clôture 30/11, source unique " + ref(2, 4)],
    ["Rendement du Trésor 30 ans", "5,35 %", "non relevée", "Clôture 30/11, source unique " + ref(2, 4)],
    ["Or (once, comptant)", "3 630 à 3 660 $", "légère baisse (mois ≈ −6 %)", "Clôture 30/11 " + ref(3, 4)],
    ["WTI", "82,40 à 83,50 $", "mois ≈ −20 %", "Règlement 30/11 ; sources divergentes " + ref(3, 5, 7)],
    ["Brent (janvier)", "95,66 $", "mois ≈ −19 %", "Règlement 30/11 selon une source " + ref(6, 7)],
    ["Brent (échéance suivante ?)", "≈ 90,6 $", "+0,24 %", "Séance asiatique, 01/12, nature non précisée " + ref(8)],
    ["Bitcoin", "≈ 58 500", "−1,5 à −2 %", "Fin de journée 30/11 (marché continu) " + ref(1, 4)],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Un rebond de l’IA sur fond de peur de novembre", "sub"),
    P("Le Nasdaq Composite devance cette fois le Nasdaq 100, signe que le rebond est large et non concentré sur "
      "quelques géantes. " + ref(2) + " La séance clôt un mois sombre : le Nasdaq 100 avait perdu 6,36 % en une seule "
      "séance le 5 novembre, sur la vente des fournisseurs de l’IA. " + ref(35) + " Au 30/11, le S&amp;P 500 reste environ 3 % sous son niveau de fin octobre. "
      + ref(1)),
    P("Deux Brent, un seul pétrole", "sub"),
    P("Une source donne le Brent de janvier à 95,66 $ (+0,22 $) ; d’autres rapportent un Brent à 90,64 $ en séance "
      "asiatique mardi, après une pointe à 97 $ lundi. " + ref(7, 8) + " <i>Le contrat de janvier arrive à "
      "échéance le 30 novembre : l’écart d’environ 5 $ pourrait venir du passage au contrat suivant plutôt que d’un "
      "mouvement de prix. Hypothèse de HUGINN, non vérifiée dans les sources.</i> " + conf("spéculatif") +
      " Sur le mois, le Brent perd environ 19 % et le WTI 20 %, premier mois de baisse depuis juin, à mesure que les "
      "exportations du Golfe reprennent. " + ref(5, 6, 7)),
    P("Taux : le message de la Fed passe avant celui de l’IA", "sub"),
    P("Le dollar et les rendements remontent avec les actions : les marchés intègrent une hausse de la Fed le "
      "9 décembre, et l’emploi américain de vendredi 4 est le prochain test. " + ref(1, 17) + " L’écart entre "
      "le 2 ans et le 30 ans ressort à environ 57 points de base (calcul HUGINN sur des chiffres à source unique)."),
    P("Bitcoin et Strategy : un mois, un indice de moins", "sub"),
    P("Le bitcoin finit son pire mois depuis juin 2022. " + ref(1) + " Strategy (MSTR) a été retirée des indices MSCI "
      "à la clôture du 30 novembre : des analystes estiment les ventes passives à environ 2,8 Md$, quand "
      "l’entreprise évalue à 13 millions d’actions les titres détenus par des fonds suivant MSCI, soit 3,1 % du "
      "capital. L’entreprise dit que ce retrait n’entraîne pas de vente de bitcoins ; elle reste dans le Nasdaq 100, "
      "dont la recomposition entre en vigueur le 22 décembre. " + ref(9)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Les actions rebondissent en fin de mois, le pétrole perd près de 20 % sur novembre", "title"),
              Spacer(0, 2),
              P("Séance du lundi 30 novembre ; les données de mardi sont partielles. Chiffres issus de sources "
                "secondaires, avec des écarts que nous signalons.", "dek"), Spacer(0, 5), mk_table,
              P("Les niveaux « non relevés » n’ont pas été trouvés ; rien n’a été estimé, sauf mention « calcul HUGINN ».",
                "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Novembre se termine par un rebond des actions et un recul du pétrole : deux soulagements qui "
                       "ne vont pas ensemble pour toujours. <b>Un pétrole moins cher allège l’inflation que la Fed et "
                       "la BCE craignent, mais il baisse parce que les exportations du Golfe reprennent, pas parce "
                       "que le risque a disparu.</b> Objection : un rebond de fin de mois, à faibles volumes, se "
                       "dégonfle souvent la semaine suivante. " + conf("probable") + " pour le constat.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["1er déc., 11 h", "Inflation rapide, zone euro", "≈ 3,9 % attendu ; oct. 4,0 %"],
    ["1er déc., 10 h ET", "ISM manufacturier, États-Unis", "≈ 55,2 attendu"],
    ["4 déc.", "Emploi américain", "Test des taux"],
    ["9 déc.", "Fed", "Hausse attendue"],
    ["17 déc.", "BCE", "Décision"],
], [62, 98, (FULLW - 16) / 2 - 160])

eco_cols = [
    P("Chine : l’industrie ne redémarre pas", "sub"),
    P("L’indice officiel des directeurs d’achat manufacturier passe de 49,3 à 49,4 en novembre, au-dessous de 50 pour "
      "le deuxième mois, et l’indice non manufacturier tient à 49,7. La production repasse à 50,5, et la haute "
      "technologie reste au-dessus de 50 pour le 22e mois. " + ref(10, 11, 12) + " Les sources divergent sur le "
      "consensus (49,5 selon l’une, conforme selon l’autre). Un économiste de Bank of America y voit le rappel que "
      "la demande intérieure reste faible. " + ref(10)),
    P("<i>La production qui rebondit alors que les commandes ne suivent pas ressemble à un stockage plus qu’à une "
      "reprise ; l’écart entre production et demande est le chiffre à surveiller en décembre.</i> " +
      conf("spéculatif"), "bodyi"),
    P("Zone euro : l’énergie, encore", "sub"),
    P("L’inflation harmonisée atteignait 4,0 % en octobre (3,8 % en septembre), son plus haut depuis plus de trois "
      "ans ; l’énergie, en hausse de 20,8 % sur un an, en explique près de la moitié, soit environ 1,9 point. "
      + ref(13, 14) + " Pour novembre, l’estimation rapide tombe ce mardi à 11 h : le consensus de marché est à "
      "3,9 %, quand les projections de la BCE rapportées par Euronews attendent 4,1 % en novembre, 4,3 % en "
      "décembre et un pic de 4,5 % en janvier. " + ref(14, 15) + " L’inflation allemande a ralenti à 2,9 % (3,3 % "
      "auparavant) en partie grâce à une baisse temporaire de la taxe sur les carburants ; l’espagnole recule à 4,9 % "
      "(5,0 %). " + ref(15, 16)),
    P("<i>Entre un consensus à 3,9 % et une projection à 4,1 %, l’écart est petit ; le vrai sujet est la trajectoire "
      "de décembre à janvier, que seul le prix de l’énergie peut changer.</i>", "bodyi"),
    P("États-Unis : le calendrier avant la Fed", "sub"),
    P("L’indice ISM manufacturier de novembre, publié aujourd’hui à 10 h "
      "(heure de New York), est attendu autour de 55,1 à 55,2. Le résultat n’était pas connu à l’arrêt des données. "
      + ref(17)),
    cal,
    P("Sources : voir numéros. Le calendrier du 4 et du 9 décembre reprend celui annoncé dans notre édition n° 006 "
      "(Newsquawk), non relu pour cette édition.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Chine attend sa demande, l’Europe attend son pétrole", "title"),
              Spacer(0, 2),
              P("Deux publications du jour, deux économies qui dépendent d’un facteur extérieur : la demande pour "
                "l’une, l’énergie pour l’autre.", "dek"), Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("La baisse de novembre du pétrole ne suffira pas à ramener la zone euro vers sa cible : "
                       "<b>à 4 %, avec une énergie qui pèse près de la moitié de l’inflation, la BCE n’a pas de marge "
                       "pour ne pas bouger le 17 décembre.</b> Objection : si le Brent reste plus bas qu’en "
                       "octobre, l’inflation de décembre pourrait surprendre à la baisse. "
                       + conf("probable") + " pour le diagnostic ; " + conf("spéculatif") + " pour la décision.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Espagne", "PP 132, Vox 52, PSOE 116 ; Sánchez quitte la tête du PSOE " + ref(18, 19),
     "Un accord PP-Vox, ou un blocage qui ramènerait aux urnes"],
    ["OPEP+", "Quotas 2027 renvoyés au 6 juin 2027 ; consultations jusqu’à fin mars " + ref(21, 22),
     "Un accord anticipé, ou un départ de l’Irak"],
    ["Irak", "Suspension de l’OPEP évoquée par trois sources, démentie " + ref(22, 23),
     "Une annonce officielle de Bagdad ou un relèvement de son plafond"],
    ["Ormuz", "Deux pétroliers sur des mines selon Téhéran ; plan « en deux jours » toujours sur la table "
     + ref(24, 26), "Une réponse américaine publique au plan, ou une attaque iranienne contre la marine"],
], [52, 196, FULLW - 248])

geo_cols = [
    P("Espagne : un bloc de droite, mais pas encore un gouvernement", "sub"),
    P("Avec 99,99 % du dépouillement, le PP obtient 132 sièges (32,5 %), cinq de moins qu’en 2023, et Vox grimpe de "
      "33 à 52 sièges (environ 16 %). Ensemble : 184 sièges, au-dessus des 176 requis. Le PSOE tombe à 116 sièges "
      "(28,9 %). " + ref(18, 20) + " Pedro Sánchez, au pouvoir depuis huit ans, quitte la direction du parti. "
      + ref(19) + ""),
    P("<i>Le total est solide, le gouvernement ne l’est pas : Feijóo a besoin de Vox sans en dépendre politiquement, "
      "et Vox sait désormais ce qu’il pèse. Les négociations porteront sur le logement, l’immigration et les "
      "régions, pas sur les marchés.</i> " + conf("spéculatif") + " pour l’interprétation.", "bodyi"),
    P("OPEP+ : décider de ne pas décider", "sub"),
    P("Réunis en ligne dimanche 29, les ministres ont approuvé les résultats d’une évaluation indépendante des "
      "capacités maximales soutenables « comme référence » pour 2027, puis fixé les décisions de production à "
      "leur 43e réunion, le 6 juin 2027, ou plus tôt. Certains membres ont demandé de nouvelles consultations avec "
      "des experts, à terminer d’ici fin mars. " + ref(21, 22) + " L’évaluation d’un plafond de 4,9 Mb/j pour "
      "l’Irak est contestée par Bagdad, qui négocie 5,9 Mb/j ; le Kazakhstan conteste aussi la sienne. "
      + ref(21, 23) + " Sept pays (Arabie saoudite, Russie, Irak, Koweït, Kazakhstan, Algérie, Oman) ont "
      "publié une déclaration séparée appelant à protéger les voies maritimes et les infrastructures énergétiques. "
      + ref(21)),
    P("Irak et OPEP : un démenti qui en dit long", "sub"),
    P("Trois personnes citées par Reuters disent que Bagdad envisage de suspendre ou de quitter l’OPEP après son "
      "désaccord avec Riyad. Le ministère irakien dément, parle d’une question « purement technique » et affirme "
      "qu’aucun pays n’exerce de pression. Le prince Abdulaziz ben Salmane répond : « l’OPEP ne se disloque pas ». "
      + ref(22, 23)),
    P("<i>Un démenti n’est pas un renoncement : un producteur qui pèse 4,9 Mb/j et réclame 5,9 a plus à gagner à "
      "menacer qu’à partir. Le report à juin lui laisse six mois de négociation.</i> " + conf("spéculatif"), "bodyi"),
    P("Ormuz : trois discours, un blocus", "sub"),
    P("Les Gardiens de la révolution disent que deux pétroliers ont heurté des mines dimanche ; la marine iranienne "
      "accuse l’emploi d’itinéraires « non autorisés », fondés sur de « fausses assurances » du Commandement central "
      "américain. " + ref(26) + " Abbas Araghchi maintient le plan en deux jours (mesures américaines le premier jour, "
      "réouverture le second) si les demandes iraniennes sont satisfaites ; le chef d’état-major iranien déclare le "
      "détroit fermé tant que Washington refuse. " + ref(24) + " Selon Donald Trump, aucun navire iranien n’a "
      "franchi le blocus, hors une « petit moratoire » ; des responsables iraniens disent leurs ports « ouverts ». "
      + ref(25) + " L’Institute for the Study of War y lit le signe d’une position iranienne qui se dégrade. "
      + ref(27)),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Madrid bascule, Vienne temporise, Ormuz reste fermé", "title"),
              Spacer(0, 2),
              P("Trois décisions de dimanche, un blocus qui dure : la politique remplace la météo des marchés comme "
                "source d’incertitude.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros.", "note")]),
])

# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Qu’est-ce qui a tiré le Nasdaq lundi ?",
            "Les sources parlent d’un rebond de l’IA sur fond de dollar plus fort et de rendements en hausse ; le "
            "Nasdaq Composite gagne 1,45 % et devance le Nasdaq 100. " + ref(1, 2) + " Elles ne désignent pas de "
            "valeur unique.")
tech1 += qa("2. Où en est l’action Anthropic ?",
            "Introduite à 83 $ le 19 novembre, elle a ouvert à 111,50 $ (+34 %) et clôturé le premier jour à 97,17 $ "
            "(+17,1 %) ; le 24 novembre, en baisse de 6,5 %, elle a fini sous les 83 $. " + ref(28, 29, 30) +
            " Un titre de presse du 30/11 évoque un rebond, sans chiffre lu. " + ref(3))
tech1 += qa("3. Les analystes sont-ils d’accord ?",
            "Non. Oppenheimer initie à « surperformance » avec un objectif de 150 $, Wedbush à « surperformance » avec "
            "120 $ ; Seaport reste à « conserver », sans objectif, en notant un ralentissement de la croissance du "
            "chiffre d’affaires au troisième trimestre. " + ref(28, 32))
tech1 += qa("4. Quelle taille pour l’opération ?",
            "Les sources divergent : 81,3 Md$ levés à la Bourse, ou 107,3 Md$ en comptant un placement privé, avec une "
            "valeur approchant 2 000 Md$ au plus haut. " + ref(29, 31) + " HUGINN ne retient aucun des deux totaux "
            "comme définitif.")
tech1 += qa("5. Jensen Huang va-t-il témoigner au Sénat ?",
            "La commission bancaire du Sénat a invité Jensen Huang et le secrétaire au Commerce, Howard Lutnick, à "
            "comparaître le 3 décembre ; Huang aurait accepté vers le 18 novembre, et la date n’était pas encore arrêtée "
            "dans un compte rendu. " + ref(33, 34) + " Les sources divergent sur son titre : « PDG » pour la "
            "commission, « ancien PDG » pour d’autres médias, ce que nous n’avons pas pu départager.")
tech1 += qa("6. Que change le retrait de Strategy des indices MSCI ?",
            "Il pèse sur son action sans forcer de vente de bitcoins, selon l’entreprise ; la vraie question est le "
            "coût futur de ses émissions de titres pour acheter des bitcoins. " + ref(9))
tech1 += qa("7. Où est la fragilité du cycle ?",
            "Les ventes de fournisseurs d’IA de début novembre (Nasdaq 100 −6,36 % le 5/11) rappellent que les "
            "valorisations dépendent d’une demande encore à prouver. " + ref(35) +
            " <i>Une introduction géante qui passe sous son prix en quatre séances en est le symptôme le plus visible.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions sur une semaine d’IA : Bourse, Sénat, introduction géante", "title"), Spacer(0, 2),
              P("L’IA se juge désormais en Bourse, sur ses cours, et devant les élus.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le rebond de lundi redonne des couleurs à l’IA, mais le marché la juge désormais à ses "
                       "prix de sortie : <b>une introduction qui perd en quatre séances tout son gain d’ouverture "
                       "dit que les investisseurs paient la croissance future, pas encore sa preuve.</b> Objection : "
                       "un cours d’introduction volatil ne mesure pas la valeur d’un groupe. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour sa portée.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont "
      "Claude, développé par Anthropic, dont il est question dans cette analyse. Ce lien technique est signalé "
      "par prudence ; l’analyse se limite aux faits publics cités."),
    P("Ce que l’on sait du parcours boursier", "sub"),
    P("Le 18 novembre, Anthropic fixe son prix d’introduction à 83 $, au-dessus de la fourchette attendue. " + ref(30) +
      " Le 19, l’action ouvre à 111,50 $ puis recule : clôture à 97,17 $, hausse de 17,1 % sur le prix de placement. "
      + ref(29) + " Le 24, elle perd 6,5 % et termine sous 83 $. " + ref(28)),
    P("Ce que les analystes y voient", "sub"),
    P("Les haussiers (Oppenheimer, 150 $ ; Wedbush, 120 $) pariaient sur une croissance durable ; le prudent (Seaport) "
      "souligne un ralentissement du chiffre d’affaires au troisième trimestre, qui pourrait se prolonger au "
      "quatrième. " + ref(28, 32) + " <i>Un cours qui s’envole le premier jour puis retombe est un schéma classique : la première "
      "semaine mesure l’enthousiasme, non la valeur.</i>"),
    P("Ce qui manque pour trancher", "sub"),
    P("Nous n’avons lu ni le prospectus ni les résultats trimestriels ; nous ne connaissons pas le cours du 30/11. "
      "Nous ne tirons donc aucune conclusion sur la valeur intrinsèque du groupe. " + conf("spéculatif") +
      " pour toute extrapolation."),
]
deep_tbl = table([
    ["Date", "Cours ou événement", "Source et nature"],
    ["18/11", "Prix de placement fixé à 83 $", "Presse spécialisée " + ref(30)],
    ["19/11", "Ouverture 111,50 $ (+34 %)", "Séance " + ref(29, 31)],
    ["19/11", "Clôture 97,17 $ (+17,1 %)", "Clôture " + ref(29, 28)],
    ["24/11", "Sous 83 $ (−6,5 % sur la séance)", "Clôture " + ref(28)],
    ["30/11", "Rebond évoqué, chiffre non lu", "Titre de presse " + ref(3)],
], [40, 130, (FULLW - 16) / 2 - 170])
deep2 = [deep_tbl,
         P("Le prix de placement à 83 $ sert de repère ; ce n’est pas une mesure de valeur.", "note"),
         P("Analyse : trois scénarios pour l’action", "sub"),
         P("<b>A. Stabilisation autour du prix de placement</b> : l’action oscille, faute de nouvelles chiffrées. "
           + conf("probable")),
         P("<b>B. Reprise sur les résultats</b> : la prochaine publication confirme la croissance et ramène les "
           "analystes prudents. " + conf("spéculatif")),
         P("<b>C. Second repli</b> : la croissance déçoit, ou les valeurs de l’IA reculent à nouveau avec les taux. "
           + conf("spéculatif")),
         P("<i>Indicateurs à suivre : l’emploi américain du 4 décembre, qui commande les taux, et la prochaine "
           "publication de résultats du groupe, dont nous n’avons pas la date.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Une introduction record sous son prix : que mesure-t-on ?", "title"), Spacer(0, 2),
              P("Anthropic a ouvert 34 % au-dessus de son prix de placement le 19 novembre, puis clôturé sous ce "
                "prix cinq jours plus tard. Ce que disent les chiffres, et ce qu’ils taisent.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le prix d’une introduction mesure d’abord la demande de quelques jours. <b>Tant que les "
                       "résultats ne confirment pas la croissance, le passage sous 83 $ dit surtout que le marché "
                       "de l’IA a changé d’humeur depuis le début de novembre.</b> Objection : un recul de moins "
                       "de 10 % après un bond de 34 % reste normal pour une introduction. " + conf("probable") +
                       " pour la lecture de court terme.")),
])

# ------------------------------------------------------------------ 8. opportunité
def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


opp_rows = [
    opp("Problème", "L’énergie explique près de la moitié d’une inflation de la zone euro à 4,0 % (+20,8 % sur un an). "
        + ref(13) + " Les gouvernements ont surtout répondu par des baisses de taxes sur les carburants, pas par une "
        "aide à la gestion du risque. " + ref(36) + " Les petites entreprises achètent leur énergie seules, à des prix qui peuvent monter ou chuter de "
        "20 % en un mois, comme le Brent en novembre. " + ref(6)),
    opp("Client", "Des PME industrielles et logistiques consommant de l’électricité ou du gaz en volume (ateliers, "
        "froid, serres, imprimeries), sans service achats ni accès aux marchés de couverture."),
    opp("Solution", "Un groupement d’achat qui regroupe plusieurs dizaines de sites, achète l’énergie en blocs à prix "
        "fixe étalés dans le temps et répartit le risque entre membres. Il fournit un tableau de bord de la "
        "consommation et un calendrier d’achats, plutôt qu’un simple devis."),
    opp("Marché", "Non chiffré dans nos sources. Les estimations lues portent sur l’Europe entière (environ 100 Md€ "
        "de facture gazière supplémentaire dans un scénario de gaz à 60 €/MWh) et non sur le segment des PME. "
        + ref(36) + " Ces chiffres datent de l’été et de l’automne : à actualiser."),
    opp("Concurrence", "Courtiers en énergie, fournisseurs proposant des prix fixes, groupements d’achat existants, "
        "agrégateurs d’énergies renouvelables. Nos sources n’en citent aucun ; ils existent probablement, et la "
        "différenciation devra venir du service, pas de l’idée."),
    opp("Modèle", "Cotisation annuelle et commission sur les achats groupés ; à terme, service de prévision de "
        "consommation vendu aux fournisseurs."),
    opp("Obstacles", "Statut de fournisseur ou de courtier selon les pays, règles sur les instruments de couverture, "
        "risque de contrepartie du groupement, et surtout le risque de figer un prix élevé avant une baisse, comme "
        "celle de novembre. Rien de ceci n’a été vérifié pays par pays."),
    opp("Premier test", "En six semaines : interroger trente PME consommatrices et dix fournisseurs sur les contrats "
        "à prix fixe et les volumes minimaux. Critère d’arrêt : moins de dix PME prêtes à signer un mandat d’achat, "
        "ou un fournisseur qui offre déjà les mêmes conditions sans engagement."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Acheter l’énergie ensemble : un groupement de couverture pour PME", "title"),
              Spacer(0, 2),
              P("Quand l’énergie pèse la moitié de l’inflation et que son prix varie de 20 % en un mois, les petites "
                "entreprises ont un risque que seules les grandes savent couvrir.", "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("L’idée est plausible mais peu originale, et novembre rappelle qu’une couverture peut coûter "
                       "cher quand les prix baissent. <b>La valeur du service tient à l’éducation du client et au "
                       "pilotage du risque, non à l’accès à un marché que des courtiers ouvrent déjà.</b> "
                       + conf("spéculatif") + " pour le marché ; " + conf("probable") + " pour l’existence du besoin.",
                       title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Quand le rendement à 10 ans américain monte à 4,95 % alors que le taux à 2 ans est à 4,78 %, on entend dire que "
      "« la prime de terme remonte ». Le rendement d’une obligation longue se décompose en deux parties : la moyenne "
      "des taux courts que le marché attend sur la période, et un supplément que les investisseurs exigent pour porter "
      "un titre à long terme : la <b>prime de terme</b>."),
    P("Pourquoi elle existe", "sub"),
    P("Prêter pour dix ans expose à trois risques que prêter pour deux ans évite en grande partie : une inflation "
      "plus forte que prévu, une hausse des taux qui fait baisser le prix du titre déjà détenu, et une offre de "
      "dette publique plus abondante que la demande. La prime est la compensation de ces risques."),
    P("Comment on l’estime", "sub"),
    P("Elle ne s’observe pas : on la calcule avec des modèles de la courbe des taux, par exemple ceux publiés par "
      "la Réserve fédérale de New York et le conseil des gouverneurs de la Fed. Deux modèles peuvent donner des "
      "valeurs différentes pour le même jour. Nous n’en avons consulté aucun pour cette édition."),
    P("Lire les chiffres de la semaine", "sub"),
    P("Le 2 ans américain finit à environ 4,78 %, le 10 ans entre 4,92 % et 4,98 %, le 30 ans à 5,35 % (sources "
      "uniques sur le 2 ans et le 30 ans). " + ref(1, 2, 4) + " <i>Si la Fed monte ses taux le 9 décembre, la partie « "
      "taux courts attendus » monte déjà ; ce qui reste à expliquer, c’est l’écart de 57 points de base entre le 2 ans "
      "et le 30 ans, que nous ne pouvons pas attribuer à la prime sans modèle.</i>"),
    P("À ne pas confondre", "sub"),
    P("La prime de terme n’est pas la pente de la courbe, qui mélange attentes et prime ; elle n’est pas non plus "
      "la probabilité d’une décision de la Fed, objet de notre concept du 28 novembre."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’emploi américain du 4 décembre : une surprise forte pousserait les taux courts et peut-être la prime. "
      + ref(17), "bodyl"),
    P("– Le 10 ans à 5 % : seuil psychologique, signalé comme risque dans notre édition n° 006.", "bodyl"),
    P("– L’écart entre le 10 ans et le 2 ans, sur plusieurs semaines plutôt que sur une séance.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La prime de terme", "title"),
              Spacer(0, 2),
              P("Pourquoi un taux à 10 ans n’est pas seulement un pari sur la Fed.", "dek"), Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La prime de terme est le prix de l’incertitude à long terme, et elle revient dans les "
                       "débats dès que l’inflation ou la dette inquiètent. <b>Quand les actions montent avec des "
                       "taux longs qui montent, la question est de savoir si le marché demande une prime pour "
                       "l’inflation, pour la dette, ou pour les deux.</b> C’est la grille de lecture à garder pour "
                       "la semaine de la Fed.", title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Les actions rebondissent plus vite que les taux ne baissent : dollar et rendements montent avec le Nasdaq. "
      + ref(1, 2), "bodyl"),
    P("– Les institutions préfèrent différer : l’OPEP+ renvoie à juin, l’Irak menace sans partir, Madrid n’a pas de "
      "gouvernement. " + ref(21, 23, 18), "bodyl"),
    P("– L’IA est jugée en Bourse comme n’importe quel secteur : introduction sous son prix, ventes de novembre. "
      + ref(28, 35), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mardi 1er : inflation rapide de la zone euro (11 h CET) et ISM (10 h, New York). Jeudi 3 : audition possible de "
      "Jensen Huang et de Howard Lutnick au Sénat. Vendredi 4 : emploi américain, dernier grand chiffre avant "
      "la Fed. " + ref(13, 17, 33)),
    P("Moyen terme (décembre à juin)", "sub"),
    P("Fed le 9, BCE le 17 décembre, recomposition du Nasdaq 100 le 22 décembre. Consultations de l’OPEP+ avec des "
      "experts d’ici fin mars 2027, décision le 6 juin. " + ref(9, 16, 21, 22)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi américain solide qui pousse le 10 ans au-delà de 5 % et fait rechuter l’IA. "
      + conf("spéculatif"), "bodyl"),
    P("– Un incident naval à Ormuz après les mines de dimanche. " + conf("spéculatif"), "bodyl"),
    P("– Une sortie de l’Irak de l’OPEP, qui ouvrirait une guerre de volumes. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un pétrole plus bas, s’il dure, desserre la contrainte sur la BCE à partir de janvier. " + ref(6, 14),
      "bodyl"),
    P("– Les services de gestion du risque énergétique pour PME (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– L’écart entre contrats Brent, qui trahit le passage de contrat et la tension de court terme. " + ref(7, 8),
      "bodyl"),
    P("– Le cours d’Anthropic par rapport à 83 $. " + ref(28), "bodyl"),
    P("– Un accord PP-Vox ou un nouveau scrutin en Espagne. " + ref(18), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "Emploi proche des attentes, ISM stable, pas d’incident à Ormuz",
     "Rebond qui se tasse ; la Fed monte le 9 comme prévu"],
    ["B. Détente", "Emploi faible, réponse américaine au plan iranien, Brent sous 90 $",
     "Taux longs en baisse ; l’inflation de la zone euro cède en janvier"],
    ["C. Rechute", "Emploi fort, 10 ans au-dessus de 5 %, incident naval ou rupture irakienne",
     "Retour de la vente sur l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine de décisions reportées : l’OPEP+ à juin, l’Espagne à une coalition, la Fed à vendredi.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : novembre a laissé des marchés plus nerveux que la normale, et la semaine s’ouvre sur "
               "un rebond que les décisions reportées ne confirment pas. <b>Tant que ni l’OPEP+, ni Madrid, ni "
               "Washington ne tranchent, l’optimisme reste un pari sur la patience des autres.</b> Objection : "
               "reporter n’est pas échouer ; un accord de juin pourrait être plus solide qu’un accord bâclé. "
               + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "investingLive Americas FX news wrap 30 Nov: AI stocks lift Nasdaq as the dollar and yields rise",
        "investingLive", "30/11/2026",
        "https://investinglive.com/news/investinglive-americas-fx-news-wrap-30-nov-ai-stocks-lift-nasdaq-as-the-dollar-and-yields-rise/",
        "secondaire"),
    src(2, "US Market Wrap 30 November: Nasdaq Composite Overtakes Nasdaq 100 to Close 1.45% Higher",
        "Edge Consultancy", "30/11/2026", "https://edgeconsultancykw.com/us-market-wrap-30-november-2026/",
        "secondaire"),

    src(3, "Stock Market Today, November 30, 2026: Nasdaq Climbs, Anthropic Surges, Brent Near $96, Gold price at $3,638",
        "Eurasia Business News", "30/11/2026",
        "https://eurasiabusinessnews.com/2026/11/30/stock-market-today-november-30-2026-tech-stocks-keep-regaining-ground/",
        "secondaire"),
    src(4, "Financial & Forex Market Recap: Nov. 30, 2026", "Babypips", "30/11/2026",
        "https://www.babypips.com/news/daily-financial-forex-market-recap-2026-11-30", "secondaire"),
    src(5, "Oil falls and marks first monthly loss since June on Middle East exports", "Business Recorder",
        "fin nov. 2026 (date non lue)",
        "https://www.brecorder.com/news/40451494/oil-falls-and-marks-first-monthly-loss-since-june-on-middle-east-exports",
        "secondaire"),
    src(6, "Brent falls nearly 19% in November as Gulf oil exports rise", "Nation Thailand",
        "fin nov. 2026 (date non lue)", "https://www.nationthailand.com/news/world/40074120", "secondaire"),
    src(7, "[Oil Prices] WTI Crude Falls 20% in November; Brent Crude…", "Longbridge",
        "fin nov. 2026 (date non lue)", "https://longbridge.com/en/news/307279576", "secondaire",
        reconstructed=True),
    src(8, "Brent Steadies at $90.64 as West Asia Supply Influx Collides With Iraq OPEC Turmoil", "AirNews",
        "30/11 ou 01/12/2026 (date non lue)",
        "https://www.airnews.in/articles/e4e7dfc224-brent-steadies-at-90-64-as-west-asia-supply-influx-collides-with-iraq-opec-turmoil",
        "secondaire"),

    src(9, "Strategy (MSTR) is to be removed from MSCI Global Investable Market Indexes following MSCI's "
            "implementation of a new non operating company rule", "investingLive", "nov. 2026 (date non lue)",
        "https://investinglive.com/stocks/strategy-mstr-is-to-be-removed-from-msci-global-investable-market-indexes-following-msci-s-implementation-of-a-new-non-operating-company-rule/",
        "secondaire", reconstructed=True),

]))
G.append(("Économie mondiale", [
    src(10, "China's NBS Manufacturing PMI rises to 49.4 in November, Non-Manufacturing PMI steadies at 49.7", "FXStreet",
        "30/11/2026",
        "https://www.fxstreet.com/news/chinas-nbs-manufacturing-pmi-rises-to-494-in-november-non-manufacturing-pmi-steadies-at-497-202611300132",
        "secondaire"),
    src(11, "China's manufacturing PMI edges up to 49.4 in November, production returns to expansion", "CGTN",
        "30/11/2026",
        "https://news.cgtn.com/news/2026-11-30/China-s-manufacturing-PMI-edges-up-to-49-4-in-November-1SulqtjWW6A/p.html",
        "secondaire"),
    src(12, "Purchasing Managers’ Index for October 2026", "Bureau national des statistiques de Chine", "03/11/2026",
        "https://www.stats.gov.cn/english/PressRelease/./202611/t20261103_1965735.html", "primaire"),
    src(13, "Annual inflation up to 4.0% in the euro area", "Eurostat", "04/11/2026 (estimation rapide) ; adresse du 18/11",
        "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap", "primaire"),
    src(14, "Eurozone inflation hits 4%: Which countries saw prices jump the most?", "Euronews", "04/11/2026",
        "https://www.euronews.com/2026/11/04/eurozone-inflation-hits-4-which-countries-saw-prices-jump-the-most",
        "secondaire"),
    src(15, "Eurozone Inflation November 2026: Flash Preview and ECB", "Admiral Markets",
        "avant le 01/12/2026 (date non lue)",
        "https://admiralmarkets.com/analytics/traders-blog/eurozone-inflation-november-2026-flash-preview",
        "secondaire"),
    src(16, "Eurozone Inflation Clouds December ECB Rate Outlook", "FxTrustScore", "nov. 2026 (date non lue)",
        "https://www.fxtrustscore.com/eurozone-inflation-ecb-december-rate-outlook/", "secondaire"),
    src(17, "US ISM Manufacturing PMI — Monday, 2 November 2026 (calendrier)", "financecalendar.com",
        "consulté le 01/12/2026",
        "https://www.financecalendar.com/event/us-ism-manufacturing-pmi-november-2026/", "secondaire",
        reconstructed=True),

]))
G.append(("Géopolitique", [
    src(18, "Spain election: Sánchez defeat signals rightward shift", "CNBC", "30/11/2026",
        "https://www.cnbc.com/2026/11/30/spain-election-feijoo-sanchez.html", "secondaire"),
    src(19, "Spanish Prime Minister Pedro Sánchez Resigns as Socialist Party Leader After Election Defeat", "Time",
        "30/11/2026",
        "https://time.com/article/2026/11/30/spain-election-results-conservatives-pp-far-right-vox-sanchez-feijoo-abascal-explainer/",
        "secondaire"),
    src(20, "Spain general election 2026 results: seats and votes on 29 November", "politicaelectoral.com", "29/11/2026",
        "https://www.politicaelectoral.com/en/espana/generales-2026/resultados", "secondaire"),

    src(21, "OPEC+ defers 2027 output decision amid production capacity disputes", "Oil &amp; Gas Journal",
        "29-30/11/2026 (date non lue)",
        "https://www.ogj.com/general-interest/economics-markets/news/55421942/opec-defers-2027-output-decision-amid-production-capacity-disputes",
        "secondaire"),
    src(22, "OPEC+ postpones to June 2027 production baselines contested by Iraq", "Energy News", "29-30/11/2026 (date non lue)",
        "https://energynews.pro/en/opec-postpones-to-june-2027-production-baselines-contested-by-iraq", "secondaire"),
    src(23, "Saudi Energy Minister says OPEC is not breaking up after report Iraq is considering leaving", "CNBC",
        "30/11/2026", "https://cnbc.com/2026/11/30/opec-iraq-membership-saudi-energy-minister.html", "secondaire"),
    src(24, "Iran’s ‘two-day proposal’ to open Strait of Hormuz on table, Araghchi says", "Al Jazeera", "30/11/2026",
        "https://aljazeera.com/news/2026/11/30/irans-two-day-proposal-to-open-strait-of-hormuz-on-table-araghchi-says",
        "secondaire"),
    src(25, "Senior IRGC officials vow to break US blockade on Strait of Hormuz, claim Iran's ports are 'open'",
        "Jerusalem Post", "fin nov. 2026 (date non lue)", "https://www.jpost.com/middle-east/iran-news/article-916347",
        "secondaire"),
    src(26, "IRGC Navy claims 2 tankers hit mines in Strait of Hormuz", "ABC News", "29/11/2026 (date non lue)",
        "https://abcnews.com/International/live-updates/iran-live-updates-tehran-strait-hormuz-safe-demands/?id=138369648",
        "secondaire"),
    src(27, "Calls to break US blockade reflect Iran’s deteriorating position, ISW says", "Iran International",
        "01/12/2026", "https://www.iranintl.com/en/202612012889", "secondaire"),
]))
G.append(("Technologie et IA", [
    src(28, "Anthropic closes below $83 IPO price, but analysts are still largely positive", "CNBC", "24/11/2026",
        "https://www.cnbc.com/2026/11/24/anthropic-stock-ipo-price.html", "secondaire"),
    src(29, "Anthropic shares gain 17% on first day of trading after record IPO", "CBS News", "19/11/2026",
        "https://www.cbsnews.com/news/anthropic-ipo-nasdaq-debut-claude-ai/", "secondaire"),
    src(30, "After Anthropic prices IPO higher than expected, shares shoot up 34% in trading debut", "SiliconANGLE",
        "18/11/2026",
        "https://siliconangle.com/2026/11/18/after-anthropic-prices-ipo-higher-than-expected-shares-shoot-up-34-trading-debut",
        "secondaire", reconstructed=True),
    src(31, "Anthropic Stock Jumps 38% In Nasdaq Debut After Record $107.3B IPO", "Stocktwits", "19/11/2026 (date non lue)",
        "https://stocktwits.com/news-articles/markets/equity/anthropic-stock-jumps-38-in-nasdaq-debut-after-record-107-3-b-ipo/cNbihePR900",
        "secondaire"),
    src(32, "Anthropic Stock: Why Are Analysts Divided After Record IPO?", "Yahoo Finance (TipRanks)",
        "nov. 2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/anthropic-stock-why-analysts-divided-214241303.html",
        "secondaire"),
    src(33, "Senate Banking Committee, Nvidia, Jensen Huang, Howard Lutnick", "Fortune", "13/11/2026",
        "https://fortune.com/2026/11/13/senate-banking-committee-nvidia-jensen-huang-howard-lutnick/", "secondaire",
        reconstructed=True),

    src(34, "Jensen Huang Agrees to Testify in Senate, Politico Says", "Bloomberg Government", "vers le 18/11/2026",
        "https://news.bgov.com/artificial-intelligence/jensen-huang-agrees-to-testify-in-senate-politico-says",
        "secondaire"),
    src(35, "investingLive Americas FX news wrap 5 Nov: Nasdaq 100 plunges 6.36% as AI selloff spreads", "investingLive",
        "05/11/2026",
        "https://investinglive.com/news/investinglive-americas-fx-news-wrap-5-nov-nasdaq-100-plunges-6-36-as-ai-selloff-spreads/",
        "secondaire"),

]))
G.append(("Entrepreneuriat et stratégie", [
    src(36, "Energy security amid geopolitical instability: lessons from the 2026 Strait of Hormuz shock",
        "Intereconomics", "2026, n° 4",
        "https://www.intereconomics.eu/contents/year/2026/number/4/article/energy-security-amid-geopolitical-instability-lessons-from-the-2026-strait-of-hormuz-shock.html",
        "secondaire", reconstructed=True),


]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 1er décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : pages non ouvertes (accès réseau restreint), faits tirés d’extraits ; deux sources primaires "
             "seulement ; écarts entre sources signalés dans le texte ; Nasdaq Composite et écart 2-30 ans = calculs "
             "HUGINN ; inflation de la zone euro et ISM du 1er décembre indisponibles. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
