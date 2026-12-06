"""HUGINN Daily Brief — édition n° 014, dimanche 6 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-06.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Dimanche 6 décembre 2026"
ED = "Édition n° 014"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "014")

HEADLINE = ("Fed attendue en hausse mercredi, Wall Street « très fragile » : "
            "la semaine s’ouvre sur la dette de l’IA")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Marchés fermés (dimanche) : dernières clôtures disponibles, jeudi 03/12 et vendredi 04/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 finissait jeudi à 5 % de son record du 6 octobre, selon Reuters, avant de perdre 1,47 % vendredi. "
         "La Fed devrait relever ses taux de 25 points de base mercredi, à 4-4,25 %, puis l’inflation de novembre tombe jeudi. "
         "Entre-temps, la dette qui finance les centres de données d’IA est redevenue le sujet : c’est le quatrième accès de "
         "nervosité en sept semaines."),
    chart=dict(
        title="Écart du S&P 500 à son record et variations de vendredi 4 décembre 2026",
        note=("Écart au record du 6 octobre : jeudi, −5 % selon Reuters ; vendredi ≈ −6,4 % (calcul HUGINN d’après la clôture de "
              "vendredi, édition n° 013). Variations du 04/12 : clôtures, édition n° 013 ; Nvidia, CoreWeave : comptes de presse. Pas de photographie."),
        bars=[("CoreWeave, 04/12", -12.2, RED), ("Nvidia, 04/12", -7.8, RED), ("S&P 500 vs record, 04/12 (calcul)", -6.4, RED),
              ("S&P 500 vs record, 03/12", -5.0, RED), ("Nasdaq Composite, 04/12", -2.4, RED), ("S&P 500, 04/12", -1.5, RED),
              ("Dow Jones, 04/12", -0.8, RED)],
        xmin=-14, xmax=0, step=2),
    big=dict(value="4-4,25 %",
             label="fourchette des fonds fédéraux attendue après la hausse de 25 pb du mercredi 9 décembre",
             note="Attente des marchés rapportée par Reuters et CMC Markets ; décision non encore prise."),
    stories=[
        ("Fed : hausse attendue mercredi",
         "Les projections pour 2027 et la conférence de Kevin Warsh comptent plus que le quart de point lui-même."),
        ("Inflation de novembre : jeudi",
         "CPI et inflation sous-jacente le 10 ; Broadcom et Adobe publient aussi cette semaine."),
        ("La dette de l’IA, quatrième alerte",
         "Octobre, CoreWeave, novembre, décembre : le risque nommé n’est plus la demande mais son financement."),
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
items += item(1, "Fed : une hausse de 25 pb attendue mercredi", "Économie", "probable",
              "La Fed devrait relever son taux directeur de 25 points de base le mercredi 9 décembre, à 4-4,25 %, lors de sa dernière "
              "réunion de 2026 ; des signaux de nouvelles hausses en 2027 pourraient raviver la volatilité, écrit Reuters. Kevin Warsh "
              "tiendra la conférence de presse. " + ref(1, 2, 4))
items += item(2, "Wall Street : « très fragile »", "Marchés", "probable",
              "Jeudi, le S&amp;P 500 restait à 5 % de son record du 6 octobre mais gagnait 8 % depuis janvier. Le stratège Sameer Samana "
              "juge le marché « très fragile ». Vendredi, l’indice a perdu 1,47 % (édition n° 013), soit un écart d’environ 6,4 % au record "
              "(calcul HUGINN). " + ref(1, 2))
items += item(3, "Inflation américaine : jeudi 10 décembre", "Économie", "probable",
              "Le lendemain de la Fed, le CPI et l’inflation sous-jacente de novembre sont publiés, avec les inscriptions hebdomadaires au chômage. "
              "CMC Markets note que les contrats de taux anticipent encore plusieurs hausses ; un chiffre plus chaud ferait monter ces paris. " + ref(3, 4))
items += item(4, "Résultats de la semaine", "Marchés", "probable",
              "Broadcom figure parmi les sociétés attendues cette semaine avec Adobe, Costco et lululemon ; HUGINN n’a pas lu les dates exactes. " + ref(3, 4))
items += item(5, "OpenAI : aucune réponse officielle trouvée", "Technologie", "spéculatif",
              "Nos recherches n’ont trouvé aucune déclaration d’OpenAI datée de décembre sur le chiffre de revenu de la semaine. En avril, "
              "OpenAI avait qualifié de « clickbait » un article du Wall Street Journal sur des objectifs manqués. " + ref(15, 16))
items += item(6, "CoreWeave : une dette qui s’invite dans le débat", "Technologie", "probable",
              "CoreWeave a publié ses résultats du troisième trimestre le 10 novembre ; sa dette est citée à environ 47,5 Md$ fin septembre, et "
              "son obligation 2031 à plus de 16 % ou à 11,5 % selon les sources. " + ref(18, 19, 20, 21, 22))
items += item(7, "Bitcoin : pas de cours du week-end", "Marchés", "spéculatif",
              "Nous n’avons trouvé aucun cours du week-end. Le bitcoin valait environ 59 586 $ le 2 décembre et 52 500 $ le 3, avant de passer "
              "sous 50 000 $ vendredi (édition n° 013). " + ref(6, 7))
items += item(8, "Ormuz : dernières sources datées de novembre", "Géopolitique", "probable",
              "Les dernières informations datées retrouvées remontent au 21 novembre (navire en feu près d’Oman, mine invoquée par Téhéran) ; "
              "rien de daté des 5-6 décembre. " + ref(11, 12))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les pages n’ont pas pu être ouvertes (accès réseau restreint) ; "
          "les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de recherche, aucune source primaire "
          "(Fed, OpenAI, Nvidia) n’a été lue. Dimanche, les marchés sont fermés ; les chiffres du vendredi 4 sont repris de "
          "l’édition n° 013. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour aborder la semaine du 7 décembre", "title"),
              Spacer(0, 2),
              P("Les marchés sont fermés ce dimanche 6 décembre. Rien ne s’est négocié depuis la clôture du vendredi 4 ; cette édition "
                "regarde donc devant.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500 : écart au record du 6/10", "−5 %", "jeudi ; ≈ −6,4 % vendredi", "Clôture 03/12 " + ref(1) + " ; calcul HUGINN"],
    ["S&P 500 depuis janvier", "+8 %", "au 03/12", "Clôture 03/12 " + ref(1, 2)],
    ["Fonds fédéraux (visé mercredi)", "4-4,25 %", "+25 pb attendus", "Attente, décision le 09/12 " + ref(3, 4)],
    ["S&P 500, Nasdaq, Dow", "voir édition n° 013", "−1,47 % ; −2,37 % ; −0,77 %", "Clôtures 04/12, éd. n° 013"],
    ["Bitcoin", "≈ 59 586 $ puis ≈ 52 500 $", "−2,7 % (2/12) ; ≈ −10 % (3/12)", "2 et 3 décembre, sources crypto " + ref(6, 7)],
    ["Nasdaq Composite, 16/10", "26 140,03", "−2,14 % ; −4,5 % sur la semaine", "Clôture 16/10 " + ref(8)],
    ["Nasdaq Composite, 20/11", "22 617,73", "plus forte baisse depuis avril 2025", "Compte de presse, date non vérifiée " + ref(9)],
], [112, 92, 102, FULLW - 306])

mk_cols = [
    P("Une reprise « fragile » avant la Fed", "sub"),
    P("Reuters décrit un marché dont la remontée est tentative : le S&amp;P 500 restait jeudi à 5 % de son record, il a perdu 1,47 % vendredi. "
      "Un signal hawkish sur 2027 pourrait faire revenir la volatilité récente, avertit l’agence ; la presse de jeudi voyait aussi "
      "dans un rapport d’emploi faible un motif d’apaisement. " + ref(1, 2, 10) +
      " <i>Le marché doit se prononcer sur deux informations contraires : un emploi plus faible, une inflation encore trop haute.</i> " + conf("probable")),
    P("Taux : le marché prend déjà la suite", "sub"),
    P("CMC Markets indique que les contrats de taux intègrent encore deux à trois hausses après celle de mercredi et que le CPI du jeudi "
      "pourrait déplacer ces paris. " + ref(4) + " Trading Economics met l’accent sur les projections trimestrielles, où se lira la trajectoire "
      "de 2027. " + ref(5)),
    P("Crypto : un week-end sans chiffre", "sub"),
    P("Le bitcoin baissait de 2,7 % le 2 décembre, à environ 59 586 $, huitième semaine de baisse d’affilée selon la source ; le 3, il cédait "
      "environ 10 %, vers 52 500 $. " + ref(6, 7) + " Les niveaux de vendredi et de samedi n’ont pas été trouvés ; HUGINN ne les estime pas."),
    P("Précédents d’octobre et de novembre", "sub"),
    P("Le 16 octobre, le Nasdaq Composite a cédé 2,14 % à 26 140,03 et 4,5 % sur la semaine, sur des craintes autour de la dette de l’IA ; "
      "l’indice des semi-conducteurs enchaînait huit baisses. " + ref(8) + " Un compte de presse du 20 novembre cite un Nasdaq à 22 617,73, "
      "plus forte baisse depuis avril 2025 (non vérifié). " + ref(9)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Avant la Fed, un marché « très fragile » qui reste à 5 % de son record", "title"),
              Spacer(0, 2),
              P("Pas de séance ce dimanche : voici ce que l’on sait de la dernière clôture et de ce que la semaine doit décider.", "dek"),
              Spacer(0, 5), mk_table,
              P("Repères sans mention « éd. n° 013 » : consultés dans les extraits du jour ; le reste est repris de l’édition précédente.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le marché a deux rendez-vous en vingt-quatre heures, la Fed puis l’inflation, et un thème qui peut tout déplacer. "
                       "<b>Une réunion de la Fed, c’est d’abord une trajectoire pour 2027 ; la hausse de mercredi est déjà dans les prix.</b> "
                       "Objection : un indice à 5 % de son record n’est pas en crise, et le calcul de l’écart (6,4 %) est celui de HUGINN. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["7 déc.", "Ouverture des marchés", "Réaction à la clôture du 4"],
    ["9 déc.", "Fed + projections", "+25 pb à 4-4,25 % ; Warsh " + ref(1, 3)],
    ["10 déc.", "CPI et inflation sous-jacente", "Aussi chômage hebdomadaire " + ref(3)],
    ["Semaine", "Broadcom, Adobe, Costco", "Dates non lues " + ref(3)],
    ["17 déc.", "BCE", "+25 pb vers 2,75 % (éd. n° 013)"],
], [44, 82, (FULLW - 16) / 2 - 126])

eco_cols = [
    P("États-Unis : une Fed qui a choisi les prix", "sub"),
    P("La Fed est attendue en hausse alors que l’emploi a reculé de 6 000 postes en novembre (édition n° 013). Reuters écrit qu’elle monterait "
      "pour combattre une inflation restée au-dessus de la cible de 2 %. " + ref(1, 2) +
      " <i>Une banque centrale qui monte alors que l’emploi baisse dit qu’elle juge l’inflation plus coûteuse que le chômage ; "
      "le marché doit croire cette hiérarchie.</i> " + conf("probable")),
    P("Ce que la semaine tranchera", "sub"),
    P("Mercredi : la décision, les projections et la conférence de Kevin Warsh ; jeudi : le CPI et l’inflation sous-jacente de novembre. " +
      ref(3, 5) + " Un compte de CMC Markets suggère qu’une inflation plus chaude renforcerait les paris sur 2027. " + ref(4)),
    P("Zone euro", "sub"),
    P("La BCE se réunit le 17 décembre ; l’attente d’une hausse de 25 pb à 2,75 % vient de l’édition n° 013. HUGINN n’a pas retrouvé de nouvel élément aujourd’hui."),
    cal,
    P("Seules les lignes 9-10 déc. viennent des sources du jour.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une hausse déjà acquise : l’enjeu est ce que dira la Fed de 2027", "title"),
              Spacer(0, 2),
              P("Deux jours consécutifs, une décision de taux puis une inflation : le marché ne peut pas les lire séparément.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une hausse annoncée vaut surtout par ce qui la suit. "
                       "<b>Le quart de point de mercredi ne surprendra personne ; c’est la pente de 2027 qui fixera le prix des actifs.</b> "
                       "Objection : un CPI plus faible le lendemain pourrait changer cette lecture. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["28/02/2026", "Des navires évitent Ormuz après des bombardements américains sur l’Iran", ref(13)],
    ["07/07/2026", "Pétroliers saoudien et qatari touchés ; la Maison-Blanche révoque une licence accordée à l’Iran pour vendre du pétrole", ref(14)],
    ["21/11/2026", "Deux incidents près d’Oman ; Téhéran invoque une mine pour un pétrolier en feu", ref(11)],
    ["Date non lue", "Saisie du Talara (pavillon des îles Marshall) par les Gardiens de la révolution", ref(12)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Ormuz : un risque devenu routine", "sub"),
    P("Ce que HUGINN a retrouvé n’est pas une nouvelle du jour mais une chronologie : bombardements et navires évitant le détroit fin février, "
      "navires touchés en juillet, incidents et saisies à l’automne. " + ref(11, 12, 13, 14) +
      " <i>Un risque qui dure assez pour entrer dans les assurances et les routes cesse d’être un choc et devient un coût.</i> " + conf("probable")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait daté des 5 et 6 décembre sur Ormuz, l’Ukraine, la Chine ou l’OPEC+ n’est ressorti des recherches ; "
      "HUGINN ne comble pas le vide et ne reprend pas le prix du Brent de vendredi, non revérifié."),
    P("Pourquoi cela compte cette semaine", "sub"),
    P("Un prix de l’énergie plus élevé nourrit l’inflation que la Fed doit juger mercredi et jeudi. " + ref(1, 3) +
      " <i>La géopolitique entre dans la Fed par le CPI, pas par les discours.</i> " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz, d’un choc à une habitude : ce que dit la chronologie de 2026", "title"),
              Spacer(0, 2),
              P("Faute de nouvelles datées du week-end, un rappel des faits vérifiés dans les extraits du jour.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Les dates sont celles des extraits ; aucune page n’a été ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que sait-on de la réponse d’OpenAI ?",
            "Rien de daté de décembre n’a été retrouvé : ni démenti, ni confirmation. HUGINN n’a pas lu l’article du 4 décembre ni "
            "aucune déclaration de l’entreprise (voir édition n° 013).")
tech1 += qa("2. Y a-t-il un précédent ?",
            "En avril 2026, le Wall Street Journal rapportait qu’OpenAI avait manqué des objectifs de revenu et d’utilisateurs ; "
            "l’entreprise a répondu que ses activités tournaient « à plein régime » et a parlé de « clickbait ». " + ref(15, 16) +
            " <i>Elle a donc déjà contesté ce type d’article, sans que le débat sur la mesure du revenu soit clos.</i>")
tech1 += qa("3. Qu’a dit le Financial Times ?",
            "Selon un compte de presse, le FT estimait qu’OpenAI engrange environ 20 Md$ de revenu annualisé de moins que ce que "
            "les investisseurs croyaient ; une explication avancée tient aux méthodes : Anthropic compte les ventes passant par ses "
            "partenaires cloud, OpenAI non. " + ref(17) + " Date et article non lus.")
tech1 += qa("4. Où est le conflit d’intérêts ?",
            "Anthropic, éditeur de Claude, utilisé comme outil d’aide à cette édition, est concurrent direct d’OpenAI et cité dans la "
            "question précédente. HUGINN rapporte la source sans en tirer de conclusion sur l’une ou l’autre entreprise.")
tech1 += qa("5. Et Nvidia et son rapport trimestriel ?",
            "Nous n’avons trouvé aucun élément nouveau sur le dépôt du 10-Q évoqué la veille ; HUGINN ne tranche pas. "
            + conf("spéculatif"))
tech1 += qa("6. Pourquoi CoreWeave revient-il ?",
            "L’entreprise a publié ses résultats du troisième trimestre le 10 novembre ; sa dette est citée à 47,5 Md$ fin septembre, "
            "contre environ 52 Md$ de dettes et locations fin juin selon un compte. " + ref(18, 19) +
            " <i>Ce n’est pas la demande de calcul que le marché interroge, c’est le coût de l’argent qui la finance.</i>")
tech1 += qa("7. Que surveiller cette semaine ?",
            "Broadcom, dont les résultats sont attendus avec Adobe et Costco ; la Fed et le CPI. " + ref(3, 4) +
            " Les dates exactes n’ont pas été lues.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions : OpenAI se tait, CoreWeave rappelle que l’IA se finance à crédit", "title"), Spacer(0, 2),
              P("Un chiffre non confirmé la veille, une dette bien réelle ; ce que disent les sources et ce qu’elles ne disent pas.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le marché a puni vendredi un chiffre non publié : <b>cela dit que l’IA n’est plus jugée sur ses promesses mais sur "
                       "la façon dont on la finance.</b> Objection : OpenAI a déjà contesté ce type d’article en avril, et le revenu annualisé "
                       "n’est pas un résultat. " + conf("probable") + " pour le constat ; " + conf("spéculatif") +
                       " pour son interprétation.")),
])

deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé par "
      "Anthropic. HUGINN s’en tient aux faits des sources citées et ne juge pas la valeur des entreprises concernées."),
    P("Ce que l’on sait", "sub"),
    P("Quatre accès de nervosité ont touché l’IA en sept semaines selon les extraits : le 16 octobre (Nasdaq −2,14 %, craintes sur la dette "
      "de l’IA), la semaine du 20 octobre (dette de CoreWeave), le 20 novembre (Nasdaq à 22 617,73) et le 4 décembre (OpenAI, Nvidia). " +
      ref(8, 9, 20, 21) + " Le Nasdaq a clôturé à 24 186,78 le 4 décembre, soit environ 7,5 % sous le niveau du 16 octobre et 7 % au-dessus de celui du "
      "20 novembre (calculs HUGINN)."),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("CoreWeave soutient que ses difficultés reflètent un défi de financement des infrastructures à effet de levier, non un effondrement de la "
      "demande ; Nvidia dit ne pas devoir garantir l’entreprise ; des analystes parlent d’un risque non systémique. " + ref(20, 21, 22) +
      " <i>Chacun a intérêt à séparer son risque de celui du voisin ; le marché, lui, regarde le portefeuille entier.</i> " + conf("probable")),
    P("Ce qui manque pour trancher", "sub"),
    P("Les rendements de l’obligation 2031 de CoreWeave divergent (11,5 % ou plus de 16 %), vraisemblablement à des dates différentes ; "
      "aucun bilan n’a été ouvert. HUGINN ne calcule pas de probabilité de défaut."),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["16/10", "Nasdaq −2,14 % à 26 140,03 ; puces : huit baisses de suite", ref(8)],
    ["15-20/10", "CoreWeave : dette, « canari ou cas isolé ? »", ref(20, 21)],
    ["20/11", "Nasdaq 22 617,73 selon un compte", ref(9)],
    ["04/12", "Nasdaq −2,37 % ; CoreWeave −12,2 % (éd. n° 013)", "—"],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Chiffres de presse ; aucune page ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Digestion</b> : la Fed rassure, le thème de la dette s’apaise. " + conf("spéculatif")),
         P("<b>B. Tri</b> : le marché distingue les acteurs solides des plus endettés ; les écarts de rendement s’élargissent pour les seconds. " + conf("probable")),
         P("<b>C. Contagion</b> : un incident de refinancement frappe les fournisseurs de puces et de capitaux. " + conf("spéculatif")),
         P("<i>À surveiller : rendements des obligations de l’IA, plus bas des semi-conducteurs, déclarations de Nvidia.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("La dette de l’IA : quatre alertes en sept semaines", "title"),
              Spacer(0, 2),
              P("Chaque épisode a un déclencheur différent ; le thème qui revient est le coût du financement.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Quatre déclencheurs, un fil : <b>le marché a cessé de demander si l’IA se vend, pour demander à quel taux elle "
                       "se finance.</b> Objection : les épisodes ont des causes différentes ; la répétition peut être le hasard du calendrier. "
                       + conf("probable") + " pour la chronologie ; " + conf("spéculatif") + " pour le fil.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste n’est assez solide pour être présentée comme opportunité aujourd’hui. HUGINN détaille ce qu’il a examiné."),
    opp("Piste 1", "Notation indépendante du risque de contrepartie des infrastructures d’IA. Le thème revient quatre fois en sept semaines. " +
        ref(8, 20, 21) + " Écartée : les agences, les banques et les fournisseurs de données occupent déjà le terrain ; nous n’avons aucune donnée sur "
        "ce que des investisseurs paieraient de plus."),
    opp("Piste 2", "Marché secondaire de capacité de calcul (revente de contrats de GPU). Si des acteurs endettés doivent se refinancer, de la capacité "
        "pourrait changer de mains. " + ref(19, 22) + " Écartée : aucun volume ni prix observé ; l’idée repose sur un scénario C non établi."),
    opp("Piste 3", "Tableau de bord de la dette de l’IA pour directions financières (échéances, taux, garanties). " + ref(18, 19) +
        " À tester seulement : les données de base sont publiques (dépôts d’entreprises), la valeur serait dans la mise en forme et la fréquence."),
    opp("Ce qui changerait", "Un incident de refinancement documenté ; une demande écrite de directions financières ; deux clients prêts à payer un pilote."),
    opp("Prochain test", "Construire en deux jours un tableau à partir du dépôt déjà public de CoreWeave (échéances, taux) et le montrer à dix "
        "directions financières. Critère d’arrêt : moins de trois demandes de suite."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("La dette de l’IA : un besoin de lecture, pas encore un marché", "title"),
              Spacer(0, 2),
              P("Un sujet qui revient n’est pas une demande qui paie : trois pistes examinées, aucune retenue.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Une nervosité récurrente prouve un besoin d’information, non un budget. "
                       "<b>Tant qu’aucun client ne paie pour lire cette dette, la piste reste un exercice d’analyse.</b> "
                       + conf("probable") + " pour cette lecture ; " + conf("spéculatif") +
                       " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>spread de crédit</b> est l’écart de rendement entre une obligation risquée et une obligation d’État de même durée. Il "
      "mesure ce que le prêteur exige en plus pour accepter le risque de ne pas être remboursé."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("L’obligation 2031 de CoreWeave est citée à 11,5 % ou à plus de 16 % selon les sources. " + ref(20, 21, 22) +
      " Le rendement du Trésor à dix ans valait environ 5 % le 4 décembre (édition n° 013) : l’écart est donc de l’ordre de 6,5 points, "
      "voire de plus de 11 (calcul HUGINN, durées différentes)."),
    P("Un exemple chiffré", "sub"),
    P("Un État emprunte à 5 %, une entreprise à 12 % : son spread est de 7 points, soit 700 points de base. Si le marché s’inquiète, "
      "le spread passe à 9 points, le prêteur veut 14 % et l’entreprise doit payer plus pour se refinancer. Exemple pédagogique de HUGINN."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas la probabilité de défaut, seulement ce que le marché exige ; il mélange risque, liquidité et humeur."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas le revenu annualisé (5 décembre), l’indice pondéré (4 décembre), l’effet d’indexation (3 décembre), le taux neutre "
      "(2 décembre) ni la prime de terme (1er décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart avec une obligation d’État de même durée.", "bodyl"),
    P("– Sa variation, plus parlante que son niveau.", "bodyl"),
    P("– L’échéance des dettes à refinancer.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le spread de crédit : le prix du doute", "title"),
              Spacer(0, 2),
              P("Pourquoi deux sources peuvent citer 11,5 % et plus de 16 % pour la même obligation, et pourquoi l’écart compte plus que le niveau.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un taux n’a de sens que par rapport à un autre : "
                       "<b>un rendement de 12 % est une alerte si l’État paie 5 %, une routine s’il paie 11.</b> "
                       "C’est la grille de lecture pour les titres sur la dette de l’IA.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La hausse de mercredi est dans les prix ; sa suite non. " + ref(1, 4), "bodyl"),
    P("– Le thème dominant est le coût du financement de l’IA. " + ref(8, 20, 21), "bodyl"),
    P("– Un chiffre non confirmé suffit à faire bouger un indice ; sa réponse manque. " + ref(15, 16), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 7 : ouverture ; mercredi 9 : Fed et projections ; jeudi 10 : CPI. " + ref(1, 3)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17 (édition n° 013) ; réponse éventuelle d’OpenAI ; rapport de Nvidia."),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une Fed plus ferme sur 2027 que les prix ne le disent. " + ref(1, 4) + " " + conf("spéculatif"), "bodyl"),
    P("– Un CPI plus chaud que prévu le 10. " + ref(3, 4) + " " + conf("spéculatif"), "bodyl"),
    P("– Un incident de refinancement sur la dette de l’IA. " + ref(20, 21) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un message de la Fed jugé moins dur que craint. " + ref(1), "bodyl"),
    P("– Une réponse claire d’OpenAI sur la mesure de son revenu. " + ref(15, 16), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les spreads de crédit des acteurs de l’IA. " + ref(22), "bodyl"),
    P("– Le bitcoin sous 50 000 $ (édition n° 013). " + ref(6, 7), "bodyl"),
    P("– Ormuz, un risque devenu routine. " + ref(11, 14), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Hausse de 25 pb, ton jugé mesuré, CPI conforme",
     "Remontée vers le record du 6 octobre"],
    ["B. Surplace", "Hausse conforme, pente 2027 inchangée",
     "Indices sans direction ; thème de la dette en fond"],
    ["C. Durcissement", "Projections plus dures, CPI chaud ou incident de dette",
     "Retour de la volatilité ; bitcoin sous 50 000 $"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où la Fed, l’inflation et le financement de l’IA se jouent en quarante-huit heures.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la semaine ne jugera pas la hausse, mais la suite. "
               "<b>Si la Fed confirme une pente dure pour 2027 alors que le financement de l’IA se tend, le marché devra choisir "
               "entre croissance et prix du crédit.</b> Objection : un marché à 6 % de son record n’est pas contraint de choisir. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall St Week Ahead: Fed interest rate outlook set to test US stock market’s rebound", "Reuters via Kitco", "04/12/2026",
        "https://www.kitco.com/news/off-the-wire/2026-12-04/wall-st-week-ahead-fed-interest-rate-outlook-set-test-us-stock-markets", "secondaire"),
    src(2, "Fed interest rate outlook set to test US stock market’s rebound", "WTBX (copie Reuters)", "04/12/2026",
        "https://wtbx.com/2026/12/04/fed-interest-rate-outlook-set-to-test-us-stock-markets-rebound/", "secondaire"),
    src(3, "The week ahead: Fed meeting, Broadcom earnings", "Finviz", "date non lue",
        "https://finviz.com/news/429896/the-week-ahead-fed-meeting-broadcom-earnings", "secondaire"),
    src(4, "The week ahead: Fed meeting, US CPI, Broadcom earnings", "CMC Markets", "date non lue",
        "https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings", "secondaire"),
    src(5, "Week Ahead - Dec 7th", "Trading Economics", "04/12/2026 (d’après l’adresse)",
        "https://tradingeconomics.com/articles/12042026175734.htm", "secondaire"),
    src(6, "Bitcoin falls 2.7% as eight-week losing streak bites", "BitcoinWorld", "02/12/2026",
        "https://bitcoinworld.co.in/bitcoin-falls-2-7-eight-week-losing-streak/", "secondaire", reconstructed=True),
    src(7, "Bitcoin falls to $52,500 with $50,855 floor 3% below", "Altcoin Buzz", "03/12/2026 (date non lue)",
        "https://www.altcoinbuzz.io/bitcoin-falls-to-52-500-with-50-855-floor-3-below", "secondaire", reconstructed=True),
    src(8, "Nasdaq sinks more than 2% as investors raise questions about AI debt", "CNN via KEYT", "16/10/2026",
        "https://keyt.com/news/money-and-business/cnn-business-consumer/2026/10/16/nasdaq-sinks-more-than-2-as-investors-raise-questions-about-ai-debt/", "secondaire"),
    src(9, "Wall Street, Nov. 20, 2026", "Spectrum News", "20/11/2026 (chiffres non vérifiés)",
        "https://spectrumnews1.com/ky/louisville/business/2026/11/20/wall-street-nov-20-2026", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(10, "Wall St Week Ahead: Fed interest rate outlook set to test US stocks’ fragile rebound", "Reuters via Devdiscourse",
        "04/12/2026 (date non lue)",
        "https://www.devdiscourse.com/article/international/4016860-wall-st-week-ahead-fed-interest-rate-outlook-set-to-test-us-stocks-fragile-rebound", "secondaire"),
]))
G.append(("Géopolitique", [
    src(11, "Tankers hit in Strait of Hormuz as Iran tightens grip on shipping", "Al Jazeera", "21/11/2026",
        "https://www.aljazeera.com/news/2026/11/21/tankers-hit-in-strait-of-hormuz-as-iran-tightens-grip-on-shipping", "secondaire"),
    src(12, "Iran confirms seizure of oil tanker in the Strait of Hormuz (Talara)", "CBS News", "date non lue",
        "https://www.cbsnews.com/amp/news/iran-confirms-tanker-seizure-strait-of-hormuz-talara", "secondaire", reconstructed=True),
    src(13, "Ships Avoid Hormuz as Iran Raises Threats, Conflict Spreads", "Bloomberg", "28/02/2026",
        "https://www.bloomberg.com/news/articles/2026-02-28/oil-tankers-avoiding-vital-hormuz-strait-after-us-bombs-iran", "secondaire"),
    src(14, "Saudi, Qatari tankers hit as Strait of Hormuz risks worsen", "Al Jazeera", "07/07/2026",
        "https://www.aljazeera.com/news/2026/7/7/tanker-on-fire-off-coast-of-oman-after-being-hit-by-projectile", "secondaire", reconstructed=True),
]))
G.append(("Technologie et IA", [
    src(15, "OpenAI misses revenue and user growth targets ahead of IPO", "Yahoo Finance", "avril 2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/openai-misses-revenue-user-growth-144605121.html", "secondaire"),
    src(16, "OpenAI Hits Back at Growth Fears, Says ‘Firing on All Cylinders’", "Bloomberg Law", "avril 2026 (date non lue)",
        "https://news.bloomberglaw.com/artificial-intelligence/openai-hits-back-at-growth-fears-says-firing-on-all-cylinders", "secondaire"),
    src(17, "OpenAI revenue gap sparks fresh scrutiny of AI valuations", "Hürriyet Daily News", "date non lue",
        "https://www.hurriyetdailynews.com/openai-revenue-gap-sparks-fresh-scrutiny-of-ai-valuations-227911", "secondaire"),
    src(18, "CoreWeave, Inc. — Form 8-K (résultats du troisième trimestre 2026)", "SEC (EDGAR)", "10/11/2026 (d’après les extraits)",
        "https://www.sec.gov/Archives/edgar/data/0001769628/000176962826000461/coreweave3q26earningspress.htm", "primaire"),
    src(19, "CoreWeave Stock (CRWV): Earnings, Backlog, Debt and News, Tracked", "FourWeekMBA", "date non lue",
        "https://fourweekmba.com/coreweave-stock/", "secondaire"),
    src(20, "Canary in the coal mine or just a bad apple? CoreWeave debt drama roils Wall Street", "CNN via KEYT", "20/10/2026",
        "https://keyt.com/news/money-and-business/cnn-business-consumer/2026/10/20/canary-in-the-coal-mine-or-just-a-bad-apple-coreweave-debt-drama-roils-wall-street/", "secondaire"),
    src(21, "Explainer: Why CoreWeave’s troubles are rattling the AI boom", "Reuters via WHBL", "15/10/2026",
        "https://whbl.com/2026/10/15/explainer-why-coreweaves-troubles-are-rattling-the-ai-boom/", "secondaire"),
    src(22, "CoreWeave’s debt jitters put the neocloud model under pressure", "Finimize", "date non lue",
        "https://finimize.com/content/coreweaves-debt-jitters-put-the-neocloud-model-under-pressure", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 6 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : aucune page ouverte (accès réseau restreint), faits tirés d’extraits ; aucun cours de week-end ; la source n° 18 "
             "est un résultat de recherche, non lu ; chiffres du 4 décembre repris de l’édition n° 013 ; écarts signalés sur l’obligation "
             "CoreWeave (11,5 % ou plus de 16 %). Les attributions de la dette (n° 19-22) sont mélangées dans les extraits. "
             "Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
