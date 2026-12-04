"""HUGINN Daily Brief — édition n° 008, lundi 30 novembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-11-30.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Lundi 30 novembre 2026"
ED = "Édition n° 008"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "008")

HEADLINE = ("L’Espagne bascule à droite, l’OPEP+ repousse ses quotas 2027 à juin et l’Asie prolonge le rebond "
            "avant la semaine de l’emploi américain")

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées le 30/11/2026 vers 7 h 30 (heure de Paris), avant l’ouverture de l’Europe",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le bloc PP-Vox obtient entre 184 et 186 sièges selon les sources, l’OPEP+ ne tranche pas sur 2027 et le "
         "PMI officiel chinois reste sous 50 (49,4) tandis que ses prix de production passent de 51,7 à 46,3. "
         "Les Bourses asiatiques prolongent le rebond de la semaine passée ; le test est l’emploi américain de vendredi."),
    chart=dict(
        title="Variation des marchés d’actions le lundi 30 novembre 2026",
        note=("Rouge : Asie-Pacifique, séance en cours à 04 h 43 GMT (Wisevoter) · gris : contrats à terme américains "
              "à 00 h 35 (Trading Economics). Ce ne sont pas des clôtures. Le Nikkei est donné à +1,3 % (59 465,29) "
              "par une source et au-dessus de 60 000 par une autre. Pas de photographie."),
        bars=[("Kospi (Séoul)", 3.6, RED), ("Taiex (Taïwan)", 2.4, RED), ("Nikkei 225 (Tokyo)", 1.3, RED),
              ("S&P/ASX 200 (Sydney)", 1.1, RED), ("Nasdaq 100, terme", 0.8, GREY),
              ("S&P 500, terme", 0.5, GREY), ("Dow Jones, terme", 0.3, GREY), ("Hang Seng (Hong Kong)", 0.1, RED)],
        xmax=4, step=1),
    big=dict(value="184–186",
             label="Sièges du bloc PP-Vox au Congrès espagnol (majorité absolue : 176)",
             note=("Deux sources divergent de deux sièges sur le Parti populaire (132 ou 134) ; Vox 52 et PSOE 116 "
                   "concordent. Le décompte officiel n’a pas été lu.")),
    stories=[
        ("Madrid : la droite a la majorité",
         "PP et Vox dépassent 176 sièges ; Sánchez a reconnu sa défaite et le nouveau Congrès se réunit le 23 décembre."),
        ("OPEP+ : 2027 attendra le 6 juin",
         "Les ministres endossent l’audit de capacité mais renvoient les quotas ; Irak et Kazakhstan contestent."),
        ("Chine : un PMI à 49,4, des prix en baisse",
         "Production à 50,5 mais prix de production à 46,3 (51,7 en octobre) : l’offre repart, la demande non."),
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
items += item(1, "L’Asie prolonge le rebond : Séoul gagne 3,6 %, Tokyo 1,3 %", "Marchés", "probable",
              "En séance lundi, le Kospi gagne 3,6 % à 5 094,41 points, le Nikkei 225 1,3 % à 59 465,29, le Taiex 2,4 % "
              "et le S&P/ASX 200 1,1 % ; le Hang Seng ne progresse que de 0,1 %. " + ref(1) + " Les contrats à terme "
              "américains annoncent +0,5 % pour le S&P 500 et +0,8 % pour le Nasdaq 100. " + ref(3) +
              "")
items += item(2, "Cuivre en hausse de 3,3 %, or et bitcoin stables, un écart sur le Brent", "Marchés", "probable",
              "Le cuivre londonien gagne 3,3 % à 12 276 $ la tonne, l’or tient 3 651 $, le bitcoin 59 967 $ (+0,4 %) "
              "et le rendement américain à 10 ans reste à 4,94 %. " + ref(2) + " Le Brent est donné à 91,48 $ par "
              "une source et à 95,44 $ (règlement de vendredi) par une autre ; l’écart n’est pas résolu. " + ref(1, 2))
items += item(3, "Espagne : PP et Vox obtiennent la majorité absolue", "Géopolitique", "probable",
              "Le PP obtiendrait 132 ou 134 sièges selon les sources, Vox 52 (contre 33), le PSOE 116 ; le bloc de "
              "droite atteint 184 ou 186 sièges pour une majorité fixée à 176. " + ref(12, 13) + " Pedro Sánchez a "
              "reconnu sa défaite ; le Congrès se réunit le 23 décembre. " + ref(13) +
              " <i>Le PP seul, à environ 38 % des sièges, dépend entièrement de Vox.</i>")
items += item(4, "OPEP+ : pas d’accord sur 2027, décision renvoyée au 6 juin", "Géopolitique", "probable",
              "Réunis dimanche, les ministres endossent l’évaluation de capacité maximale durable comme référence mais "
              "laissent des pays en discuter avec des consultants indépendants jusqu’à fin mars 2027 ; la décision "
              "revient à la réunion du 6 juin 2027, « ou plus tôt ». " + ref(10) + " ")
items += item(5, "Chine : PMI manufacturier à 49,4, prix de production à 46,3", "Économie", "confirmé",
              "L’indice officiel passe de 49,3 à 49,4, sous le seuil de 50 pour le deuxième mois ; la production "
              "revient à 50,5, les commandes restent à 49,4. " + ref(7, 8) + " L’indice des prix de production "
              "tombe de 51,7 à 46,3, celui des prix d’achat de 56,8 à 49,5. " + ref(8))
items += item(6, "Iran : trois pétroliers auraient heurté des mines, Téhéran maintient sa proposition", "Géopolitique",
              "probable",
              "Les Gardiens de la révolution disent que trois pétroliers ont explosé dimanche après avoir heurté des "
              "mines ; le ministre Abbas Araghchi affirme que sa proposition de réouverture en deux jours reste sur la "
              "table, sans « nouveau développement » dans les discussions. " + ref(16) + " Le chef d’état-major de "
              "l’armée iranienne maintient les restrictions ; le commandement américain nie toute fermeture. " + ref(17))
items += item(7, "Nvidia : Jensen Huang auditionné les 1er et 3 décembre", "Technologie", "probable",
              "Après sa démission puis sa réintégration le 23 novembre, le dirigeant doit être entendu à huis clos par "
              "des commissions de la Chambre le 1er, puis publiquement par la commission bancaire du Sénat le 3 à "
              "10 h (heure de New York). " + ref(4, 18) + " Moody’s a abaissé la perspective de la note de "
              "« positive » à « stable ». " + ref(19))
items += item(8, "Amazon–Decart : une acquisition d’environ 7 Md$ annoncée comme imminente, non confirmée",
              "Technologie", "spéculatif",
              "Calcalist rapportait le 18 novembre un accord proche, à plus de 7 Md$ et jusqu’à 7,5 Md$ avec "
              "compléments de prix. " + ref(21) + " Une lettre d’actualité publiée aujourd’hui parle d’un rachat "
              "déjà réalisé ; aucune source lue ne le confirme. " + ref(22, 23))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions", "sub", fontSize=8.5),
        P("Romain : faits sourcés ; italique : lecture de HUGINN ; scénarios isolés. <i>Confirmé</i> : source primaire "
          "ou sources concordantes ; <i>probable</i> : source unique ou secondaire, ou déclaration d’un acteur ; "
          "<i>spéculatif</i> : hypothèse. Numéros : page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. Cours asiatiques de séance, non des clôtures ; Europe non couverte. Sources "
          "presque toutes secondaires, parfois automatisées : écarts signalés. Aucun conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour ouvrir la semaine", "title"),
              Spacer(0, 2),
              P("Wall Street est fermée jusqu’à 15 h 30 (heure de Paris) ; les chiffres américains sont ceux des "
                "contrats à terme. Les cours asiatiques sont ceux de la séance du lundi 30 novembre.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Kospi", "5 094,41", "+3,6 %", "30/11, séance en cours (04 h 43 GMT) " + ref(1)],
    ["Nikkei 225", "59 465,29", "+1,3 %", "30/11, séance en cours ; autre source : > 60 000 " + ref(1, 5)],
    ["S&P/ASX 200", "8 931,80", "+1,1 %", "30/11, séance en cours " + ref(1)],
    ["Taiex", "non relevé", "+2,4 %", "30/11, séance en cours " + ref(1)],
    ["Hang Seng", "non relevé", "+0,1 %", "30/11, séance en cours ; clôture vendredi 22 694,77 " + ref(1, 4)],
    ["Shanghai Composite", "non relevé", "n. r.", "Clôture vendredi 27/11 : 3 606,49, +3,73 % " + ref(4)],
    ["Contrats à terme S&P 500", "n. r.", "+0,5 %", "30/11, 00 h 35 (fuseau non précisé) " + ref(3)],
    ["Contrats à terme Nasdaq 100", "n. r.", "+0,8 %", "Idem " + ref(3)],
    ["Rendement du Trésor 10 ans", "4,94 %", "n. r.", "Clôture 27/11 " + ref(2)],
    ["Or (once, comptant)", "3 651 $", "+2,4 %", "Variation de vendredi, niveau du 30/11 " + ref(2)],
    ["Cuivre (LME)", "12 276 $/t", "+3,3 %", "30/11, séance en cours " + ref(2)],
    ["Brent", "95,44 $ ou 91,48 $", "−1,2 % (vendredi)", "Deux sources, deux niveaux " + ref(1, 2)],
    ["WTI", "83,08 $ ou 83,78 $", "−0,7 % (vendredi)", "Deux sources, deux niveaux " + ref(1, 2)],
    ["Bitcoin", "59 967 $", "+0,4 %", "30/11, marché continu " + ref(2)],
], [112, 70, 80, FULLW - 262])

mk_cols = [
    P("Un rebond qui se prolonge", "sub"),
    P("Vendredi, Séoul avait gagné 4,34 %, Tokyo 2,11 %, Hong Kong 2,11 % et Shanghai 3,73 %. " + ref(4) +
      " Lundi, les gains se poursuivent, plus modestes à Tokyo et à Hong Kong. À Wall Street, les trois indices "
      "sont sortis de la zone de correction la semaine passée : le S&P 500 gagne 5,6 %, le Dow 5,5 %, le Nasdaq "
      "Composite 6,7 %. " + ref(3)),
    P("Deux versions du Nikkei", "sub"),
    P("Wisevoter donne le Nikkei à 59 465,29, en hausse de 1,3 %. Le titre d’un autre site le voit « au-dessus de "
      "60 000 » et le Kospi près de +5 %, sans chiffres dans le texte. " + ref(1, 5) + " Les heures de relevé "
      "ne sont pas indiquées : nous retenons le premier jeu de données, daté, et signalons l’écart."),
    P("Le cuivre contredit les prix chinois", "sub"),
    P("Le cuivre gagne 3,3 % le jour où l’indice chinois des prix d’achat des usines tombe de 56,8 à 49,5. " + ref(2, 8) +
      " <i>Les deux signaux ne se contredisent qu’en apparence : l’un mesure un prix coté, l’autre la proportion "
      "d’entreprises qui déclarent une hausse. Mais ils ne racontent pas la même histoire de demande.</i>"),
    P("Pétrole : l’écart du jour", "sub"),
    P("Le Brent de 91,48 $ (Wisevoter) et celui de 95,44 $ (règlement de vendredi, ABC) diffèrent de plus de 4 %. " +
      ref(1, 2) + " <i>Hypothèse non vérifiée : le contrat de janvier arrive à échéance le 30 novembre, et l’une des "
      "sources aurait basculé sur l’échéance suivante.</i> " + conf("spéculatif")),
    P("Une semaine de rendez-vous américains", "sub"),
    P("Le rendement à 10 ans reste à 4,94 % et les opérateurs anticipent presque entièrement une hausse de la "
      "Réserve fédérale en décembre. " + ref(2) + " Mardi, indice ISM manufacturier à 10 h (heure de New York) puis "
      "résultats de CrowdStrike, Marvell, MongoDB et Okta après la clôture ; jeudi, ISM des services ; vendredi, "
      "emploi à 8 h 30. Rubrik publie ce soir, avec un mouvement implicite de ±13,8 % selon les options. " + ref(6)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le rebond change de continent, les prix de référence changent de version", "title"), Spacer(0, 2),
              P("Séance asiatique du lundi 30 novembre, avant l’ouverture de l’Europe. Wall Street ouvre à 15 h 30, "
                "heure de Paris. Les chiffres viennent de sources secondaires ; les écarts sont signalés.", "dek"),
              Spacer(0, 5), mk_table,
              P("n. r. : non relevé dans une source lue ; rien n’a été estimé. Ibex 35 et bourses européennes : "
                "ouverture à 9 h, non couverte.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une semaine de hausse prolongée par une séance asiatique positive éloigne l’idée d’un simple rachat de "
                       "positions vendeuses, sans prouver un retournement. <b>Le rebond a besoin que la "
                       "croissance confirme avant que les taux ne le fassent douter : l’ISM mardi et l’emploi "
                       "vendredi en seront les juges.</b> Objection : les marchés asiatiques s’ajustent aux nouvelles "
                       "américaines avec un jour de retard, et lundi ne dit rien de mardi. " + conf("probable") +
                       " pour le constat, " + conf("spéculatif") + " pour sa durée.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
pmi = table([
    ["Indice officiel (NBS)", "Nov.", "Oct.", "Écart"],
    ["PMI manufacturier", "49,4", "49,3", "+0,1"],
    ["Production", "50,5", "49,8", "+0,7"],
    ["Nouvelles commandes", "49,4", "49,4", "0,0"],
    ["Commandes à l’export", "48,9", "48,7", "+0,2"],
    ["Prix d’achat", "49,5", "56,8", "−7,3"],
    ["Prix de production", "46,3", "51,7", "−5,4"],
    ["Emploi", "48,3", "48,4", "−0,1"],
    ["Anticipations", "52,6", "53,4", "−0,8"],
    ["PMI non manufacturier", "49,7", "49,7", "0,0"],
    ["Services", "49,7", "50,0", "−0,3"],
    ["Construction", "49,5", "48,0", "+1,5"],
    ["PMI composite", "50,0", "49,7", "+0,3"],
], [102, 34, 34, (FULLW - 16) / 2 - 170])

eco_cols = [
    P("Un PMI quasi immobile", "sub"),
    P("L’indice manufacturier officiel chinois s’établit à 49,4 en novembre contre 49,3 en octobre, soit le niveau "
      "attendu par le consensus ; il reste sous 50 pour le deuxième mois. " + ref(7, 8) + " Octobre avait perdu "
      "0,8 point sur septembre (50,1). " + ref(9) + " Les grandes entreprises passent de 50,2 à 49,6, les moyennes "
      "de 48,4 à 49,8 et les petites de 47,5 à 47,8. " + ref(8)),
    P("La production repart, la demande non", "sub"),
    P("La production revient en territoire d’expansion (50,5) alors que les nouvelles commandes font du surplace "
      "(49,4) ; les carnets de commandes passent de 44,1 à 45,5 et les stocks de produits finis de 47,5 à 48,9. "
      + ref(8) + " Le PMI de haute technologie atteint 50,9 et celui des équipements 50,3. " + ref(7)),
    P("Les prix se retournent", "sub"),
    P("L’indice des prix de production perd 5,4 points à 46,3 et celui des prix d’achat 7,3 points à 49,5. " +
      ref(8) + " Sous 50, davantage d’entreprises disent baisser leurs prix que les relever. <i>C’est le signal "
      "le plus net du mois : après l’énergie, la baisse touche désormais la chaîne manufacturière. Il invite à "
      "lire le PMI de 49,4 non comme une stabilité, mais comme une offre qui s’ajuste à la baisse des prix.</i>"),
    P("Services et construction", "sub"),
    P("Le PMI non manufacturier reste à 49,7 : les services reculent de 50,0 à 49,7, la construction progresse de "
      "48,0 à 49,5 ; l’indice composite revient à 50,0. " + ref(7, 8)),
    P("États-Unis : une semaine de verdicts", "sub"),
    P("Aucune donnée américaine majeure lundi. L’ISM manufacturier tombe mardi, l’ISM des services jeudi et "
      "l’emploi de novembre vendredi, que Trading Economics juge susceptible de renforcer les paris sur de nouvelles "
      "hausses de taux. " + ref(3, 6) + " Les opérateurs prévoient presque entièrement une hausse en décembre. " + ref(2)),
    pmi,
    P("Source : NBS via ActionForex [8] et China Daily [7] ; octobre : NBS [9]. Indices de diffusion, voir le "
      "concept du jour, page 9.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Chine produit un peu plus, vend au même rythme et baisse ses prix", "title"),
              Spacer(0, 2),
              P("Le PMI officiel de novembre ne bouge presque pas ; ses sous-indices de prix, eux, changent de côté "
                "du seuil de 50.", "dek"), Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un PMI à 49,4 dit peu ; le recul simultané des prix d’achat et de production dit plus. "
                       "<b>Quand la production repart sans que les commandes suivent, l’ajustement passe par les "
                       "prix : c’est un signal de pression déflationniste, pas de reprise.</b> Objection : l’indice "
                       "des prix mesure une proportion d’entreprises, non une ampleur, et il suit le recul de "
                       "l’énergie du mois précédent. " + conf("probable") + " pour le constat, " + conf("spéculatif") +
                       " pour son extension aux prix à la consommation.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Espagne", "PP + Vox : 184 à 186 sièges ; Sánchez concède " + ref(12, 13),
     "Un décompte officiel différent, ou l’échec d’un accord PP-Vox sur la formation du gouvernement"],
    ["OPEP+", "Quotas 2027 renvoyés au 6 juin ; audit de capacité jusqu’à fin mars " + ref(10, 11),
     "Un accord anticipé, ou un pays qui produit hors quota"],
    ["Iran", "Trois pétroliers auraient heurté des mines ; offre de réouverture « sur la table » " + ref(16, 17),
     "Une confirmation indépendante des explosions, ou un accord via un médiateur"],
    ["Nvidia", "Auditions de Jensen Huang les 1er et 3 décembre " + ref(4, 18),
     "De nouvelles révélations sur les exportations de puces vers la Chine"],
], [50, 198, FULLW - 248])

geo_cols = [
    P("Espagne : une majorité qui passe par Vox", "sub"),
    P("Selon deux sources de seconde main, le PP obtient 132 ou 134 sièges, Vox 52, le PSOE 116, pour 32,5 à 32,9 % "
      "des voix au PP, 28,9 % au PSOE et 16,1 % à Vox. " + ref(12, 13) + " La participation avait dépassé 68 % à 18 h, "
      "la plus haute de la démocratie selon El Español. " + ref(14) + " Feijóo a écrit « ¡Gracias, España! » ; "
      "Sánchez a reconnu sa défaite et reste en fonction jusqu’à la formation d’un gouvernement. " + ref(13)),
    P("<i>Le PP perd des sièges par rapport à 2023 ; c’est la progression de Vox, de 33 à 52 élus, qui lui donne "
      "la majorité. Le PP seul n’atteint pas 40 % des sièges : sa marge de manœuvre dépend d’un partenaire dont "
      "il a besoin et qu’il ne contrôle pas.</i> " + conf("probable"), "bodyi"),
    P("Un sondage du CIS publié le 23 novembre donnait au PSOE 34,4 % ; il en obtient 28,9 %, soit 5,5 points de moins. "
      + ref(15, 13) + " L’Ibex a reculé lors de la première séance après dix des onze élections générales "
      "depuis 1993, de 1,9 % en moyenne, selon une étude citée par un courtier ; il n’ouvre qu’à 9 h. " + ref(15)),
    P("OPEP+ : l’audit d’abord, les quotas ensuite", "sub"),
    P("La 42<super>e</super> réunion ministérielle, tenue par visioconférence dimanche, a retenu l’évaluation de "
      "capacité maximale durable comme référence pour 2027 ; certains pays veulent en discuter avec des consultants "
      "indépendants d’ici fin mars. La décision sur les niveaux de production revient à la réunion du 6 juin 2027, "
      "ou plus tôt si le marché le permet. " + ref(10) + " L’audit est celui de DeGolyer et MacNaughton ; l’Irak et "
      "le Kazakhstan rejettent les capacités qui leur sont attribuées. " + ref(11) + " Upstox rappelle que les "
      "Émirats arabes unis ont quitté l’OPEP+ en mai. " + ref(10)),
    P("<i>Reporter la décision est la seule issue qui ne donne tort à personne. Avec le détroit d’Ormuz perturbé, "
      "la capacité nominale compte moins que la capacité exportable, et aucun ministre ne gagne à fixer maintenant "
      "une base qu’il contesterait en juin.</i> " + conf("spéculatif"), "bodyi"),
    P("Iran : mines, déclarations, impasse", "sub"),
    P("Les Gardiens de la révolution disent que trois pétroliers ont explosé dimanche après avoir heurté des mines, "
      "le dernier à deux kilomètres de l’île de Ghanam ; la marine iranienne juge que les assurances de l’armée "
      "américaine ne garantissent pas un passage sûr hors des itinéraires autorisés. " + ref(16) + " Le chef "
      "d’état-major iranien, Amir Hatami, a déclaré samedi que les restrictions durent tant que Washington "
      "n’accepte pas les conditions de paix de Téhéran ; le commandement américain dit que le trafic se poursuit "
      "sous sa protection et que le blocus des ports iraniens continue. " + ref(17)),
    P("Aucune des sources lues ne confirme les explosions de façon indépendante. Les discussions sont dans l’impasse "
      "malgré un mémorandum de juin, selon ABC. " + ref(17) + " " + conf("probable") + " pour les déclarations, "
      "non vérifié pour les faits."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Madrid tranche, Vienne repousse, Ormuz reste dans l’impasse", "title"),
              Spacer(0, 2),
              P("Un scrutin sans ambiguïté, une réunion qui renvoie ses décisions et un blocus dont chaque camp "
                "donne sa version.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros. Le décompte officiel espagnol et la réaction de l’Ibex "
                             "n’ont pas été lus.", "note")]),
])

# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Où en est le dossier Huang ?",
            "Le président de Nvidia a démissionné mi-novembre et a été réintégré le 23, ce qui a provoqué la colère "
            "d’élus des deux bords. Le sénateur Tim Scott annonce son audition publique le 3 décembre ; des "
            "commissions de la Chambre doivent l’entendre auparavant. " + ref(18, 20))
tech1 += qa("2. Que lui reproche-t-on ?",
            "Selon l’AP, la sénatrice Elizabeth Warren juge la réintégration « imprudente » ; John Cornyn demande : "
            "« No national security risk? Based on what? ». Warren et Jim Banks écrivent que Nvidia aurait reçu des "
            "autorisations d’exporter des centaines de milliers de puces avancées vers la Chine. " + ref(18) +
            " Le conseil dit n’avoir aucune raison de croire que des secrets ou la sécurité nationale aient été "
            "compromis. " + ref(19))
tech1 += qa("3. Que dit le crédit ?",
            "Moody’s a ramené la perspective de Nvidia de « positive » à « stable », jugeant le départ du dirigeant "
            "défavorable au crédit, sans douter de la capacité de remboursement. " + ref(19) + " Une lettre "
            "d’actualité cite aussi un examen de S&P ; nous n’avons pas lu cette information à la source. " + ref(23))
tech1 += qa("4. Où en est Amazon avec Decart ?",
            "Calcalist indiquait le 18 novembre un accord « proche d’être signé », à plus de 7 Md$ en numéraire, "
            "actions et paiements différés, jusqu’à près de 7,5 Md$ si des objectifs sont atteints. " + ref(21) +
            " Decart, société fondée par des Israéliens et basée à San Francisco, développe des logiciels qui facilitent "
            "le passage d’une puce d’IA à une autre ; elle était valorisée 4 Md$ en mai. " + ref(21))
tech1 += qa("5. Pourquoi les sources se contredisent-elles ?",
            "Une lettre d’actualité du 30 novembre écrit qu’Amazon « acquiert » une partie de Decart pour 7,5 Md$ ; "
            "FourWeekMBA précise qu’aucun accord n’est signé ni annoncé. " + ref(22, 23) + " <i>Le plafond "
            "conditionnel de 7,5 Md$ a visiblement été lu comme un prix.</i> Une annonce pourrait intervenir autour "
            "de la conférence AWS re:Invent, selon un journal israélien cité par FourWeekMBA. " + ref(22))
tech1 += qa("6. Qui lève de l’argent ?",
            "Sur la semaine du 25 au 29 novembre, 72 start-up d’IA ont levé 902 M$, dont 557 M$ en séries B à D "
            "(plus de 60 %) ; l’amorçage ne pèse que 10 M$ sur deux opérations. " + ref(24) + " Les plus grosses "
            "lignes : MegaRobo 200 M$, Peak Energy 157 M$, Avicena et Altair Semiconductor 100 M$ chacune. " + ref(24))
tech1 += qa("7. Que surveiller aujourd’hui ?",
            "La conférence GTC de Nvidia se tient à Washington du 30 novembre au 3 décembre selon la page de "
            "l’événement. " + ref(25) + " Rubrik publie ce soir ; mardi, CrowdStrike, Marvell, MongoDB et Okta. " + ref(6))
tech1 += qa("8. Que valent ces sources ?",
            "Presque toutes sont secondaires, certaines générées automatiquement (Pollar, Particle) ou promotionnelles "
            "(Admirals). Les points chiffrés sont donnés avec leur écart quand deux sources divergent. " + ref(11, 12, 15))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Huit questions sur l’IA en début de semaine : gouvernance, rachat, financement", "title"),
              Spacer(0, 2),
              P("Le dossier Nvidia se déplace du marché vers le Congrès ; le financement de l’IA se concentre sur les "
                "stades avancés.", "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Les deux grands sujets de la semaine ne sont pas techniques : l’un est un risque de "
                       "gouvernance chez le premier fournisseur de puces, l’autre un rachat dont le prix lui-même "
                       "est mal établi. <b>L’IA industrielle se juge de plus en plus sur la solidité de ses "
                       "dirigeants, de ses contrats et de ses chaînes de licence plus que sur ses démonstrations.</b> "
                       "Objection : le marché continue de monter, ce qui suggère que ces risques sont jugés "
                       "gérables. " + conf("probable") + " pour le constat, " + conf("spéculatif") +
                       " pour la généralisation.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Ce qui s’est passé", "sub"),
    P("La démission de Jensen Huang a été annoncée mi-novembre ; Colette Kress assure l’intérim et Harvey Jones "
      "devient le premier président du conseil. Le conseil a ouvert une enquête indépendante sur des informations "
      "relatives à la conduite personnelle du dirigeant. " + ref(19) + " Le dirigeant a été réintégré le 23 novembre. "
      + ref(18) + " La presse américaine a évoqué un risque d’influence chinoise lié à une dirigeante de la société "
      "Megaspeed ; Pékin dément. " + ref(20)),
    P("Pourquoi le Congrès s’y intéresse", "sub"),
    P("La question n’est pas seulement personnelle : elle touche la politique d’exportation de puces. Selon l’AP, le "
      "secrétaire au Trésor Scott Bessent aurait été irrité par le retard du Commerce à restreindre les ventes à "
      "Megaspeed, dont la directrice générale porte le même nom que le dirigeant de Nvidia. " + ref(18) +
      " Le représentant Jim Himes estime que l’avis du conseil, selon lequel Huang ne pose aucun risque, ne clôt pas "
      "les questions du Congrès. " + ref(18)),
    P("Ce que dit la note", "sub"),
    P("Moody’s ne remet pas en cause la capacité de remboursement ; elle juge que le départ du dirigeant brouille "
      "la stratégie et la politique de l’entreprise. " + ref(19) + " <i>La perspective « stable » est un avertissement "
      "de gouvernance, pas de solvabilité.</i>"),
    P("Ce qu’aucune source ne dit", "sub"),
    P("Nous n’avons lu ni le contenu des questions prévues, ni les éléments de l’enquête du conseil. Les chiffres "
      "d’exportation avancés par les sénateurs viennent d’une lettre citée par l’AP, non d’un document consulté. " +
      ref(18) + " " + conf("spéculatif") + " pour toute conclusion sur l’issue."),
]
deep_tbl = table([
    ["Date", "Événement", "Source"],
    ["Mi-nov.", "Démission annoncée ; Moody’s : perspective « stable »", ref(19)],
    ["23/11", "Réintégration ; colère au Congrès", ref(18)],
    ["30/11–3/12", "Conférence GTC à Washington", ref(25)],
    ["1er/12", "Audition à huis clos devant la Chambre", ref(4)],
    ["3/12, 10 h ET", "Audition publique, commission bancaire du Sénat", ref(4, 18)],
], [62, 118, (FULLW - 16) / 2 - 180])
deep2 = [deep_tbl, P("Dates du 1er décembre : source unique (Substack). ET : heure de New York.", "note"),
         P("Analyse : trois issues pour le 3 décembre", "sub"),
         P("<b>A. Audition contenue</b> : le dirigeant rassure sur les licences et la gouvernance, sans nouvelle "
           "révélation. " + conf("probable")),
         P("<b>B. Nouveaux éléments</b> : des documents sur les exportations ou sur Megaspeed alimentent une "
           "enquête plus large. " + conf("spéculatif")),
         P("<b>C. Mesures de licence</b> : le Commerce durcit les restrictions visant Megaspeed ou ses clients. " +
           conf("spéculatif")),
         P("<i>Indicateurs à suivre : le rendement des obligations de Nvidia, le texte final de toute licence "
           "d’exportation et la composition du conseil.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nvidia : quand le risque de dirigeant devient un risque de politique publique", "title"),
              Spacer(0, 2),
              P("Démission, réintégration, audition : le premier fournisseur de puces d’IA entre dans une semaine où la "
                "gouvernance se discute au Sénat.", "dek"), Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le marché a traité l’épisode comme un bruit ; le Congrès le traite comme une question "
                       "de sécurité nationale. <b>Tant que l’entreprise ne publie ni calendrier de succession ni "
                       "garantie sur les licences, le risque de dirigeant reste une prime que personne ne chiffre."
                       "</b> Objection : Nvidia a gagné près de 20 % sur la semaine passée selon Trading Economics, "
                       "ce qui suggère que les investisseurs jugent la question réglée. " + ref(3) + " " +
                       conf("probable") + " pour la lecture de court terme.")),
])

# ------------------------------------------------------------------ 8. opportunité
def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


opp_rows = [
    opp("Problème", "Quand une capacité est contestée, elle devient inutilisable comme base de décision. L’OPEP+ "
        "vient d’en faire la démonstration : un audit indépendant de capacité est endossé comme référence, mais "
        "l’Irak et le Kazakhstan refusent les chiffres qui leur sont attribués, et la décision est renvoyée à juin. "
        + ref(10, 11) + " Le même problème se pose, par analogie, à tout actif dont la capacité annoncée conditionne "
        "un financement : <i>hypothèse de travail</i>, non un fait établi par nos sources."),
    opp("Client", "Prêteurs, assureurs et investisseurs qui financent des capacités physiques d’infrastructures "
        "d’IA, à un moment où le financement se concentre sur les stades avancés (plus de 60 % des 902 M$ levés "
        "la semaine passée, séries B à D). " + ref(24)),
    opp("Solution", "Un service d’attestation indépendante, à la manière de l’audit de capacité de l’OPEP+ : mesure "
        "de la capacité réellement livrable (énergie, refroidissement, raccordement) d’un site, par rapport à la "
        "capacité annoncée dans les contrats, avec un rapport standardisé remis au prêteur."),
    opp("Marché", "Non chiffré. Nos sources ne donnent ni le nombre de sites concernés ni les budgets d’audit "
        "existants. La demande dépend de litiges sur la capacité que nous n’avons pas observés."),
    opp("Concurrence", "Bureaux d’ingénierie, auditeurs techniques de projets énergétiques, agences de notation "
        "(qui jugent aussi la gouvernance, comme Moody’s sur Nvidia " + ref(19) + "). Aucun acteur spécialisé dans "
        "cette attestation n’est apparu dans nos sources, ce qui ne prouve pas son absence."),
    opp("Modèle", "Forfait par audit, payé par l’emprunteur ou le prêteur ; abonnement de suivi ; à terme, "
        "référentiel de mesures utilisé dans les contrats."),
    opp("Obstacles", "Crédibilité : un auditeur payé par l’audité perd la confiance ; accès aux sites ; absence de "
        "norme commune ; responsabilité en cas d’erreur. Le précédent de l’OPEP+ montre qu’un audit peut être "
        "endossé sans être accepté. " + ref(11)),
    opp("Premier test", "En six semaines : interroger quinze prêteurs et assureurs sur les écarts constatés entre "
        "capacité contractée et capacité livrée, et deux ingénieurs-conseils sur un protocole de mesure. Critère "
        "d’arrêt : moins de cinq interlocuteurs décrivant un litige réel ou un surcoût de due diligence."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Un auditeur de capacité pour les infrastructures d’IA", "title"),
              Spacer(0, 2),
              P("Le désaccord sur l’audit de capacité de l’OPEP+ rappelle qu’une capacité contestée ne se finance pas : "
                "un service d’attestation indépendante pourrait servir ceux qui prêtent aux sites d’IA.", "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Cette opportunité est une analogie, non une observation : aucune de nos sources ne décrit un "
                       "litige de capacité dans les centres de données. <b>Sa force est qu’elle vend de la "
                       "vérification, une demande qui croît quand le financement se tend</b> ; sa faiblesse est de "
                       "devoir prouver l’existence du problème avant de le résoudre. " + conf("spéculatif") +
                       " pour le marché ; " + conf("probable") + " pour l’exemple de l’OPEP+.",
                       title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Le PMI (<i>purchasing managers’ index</i>, indice des directeurs d’achat) est une enquête mensuelle menée "
      "auprès d’entreprises, à qui l’on demande si certains indicateurs (production, commandes, emploi, prix, "
      "délais, stocks) ont augmenté, baissé ou stagné par rapport au mois précédent. Le résultat est un <b>indice de "
      "diffusion</b> : il mesure la proportion de réponses, non l’ampleur du changement."),
    P("Comment on lit le seuil de 50", "sub"),
    P("À 50, autant d’entreprises déclarent une hausse qu’une baisse ; au-dessus, les hausses dominent ; "
      "au-dessous, les baisses dominent. Dans le cas chinois, un PMI de 49,4 signifie que les baisses l’emportent "
      "légèrement sur les hausses, pas que l’activité recule de 0,6 %."),
    P("Lire les chiffres du jour", "sub"),
    P("L’indice officiel est à 49,4 (49,3 en octobre), la production à 50,5, les prix de production à 46,3 "
      "contre 51,7. " + ref(8) + " La lecture correcte est : <i>moins d’entreprises qu’en octobre relèvent leurs "
      "prix, et davantage les baissent</i>. L’indice ne dit pas de combien."),
    P("Pourquoi ce n’est pas un chiffre d’activité", "sub"),
    P("Un PMI ne remplace ni la production industrielle ni le PIB. Il est établi sur un échantillon, peut être "
      "faussé par la saisonnalité et par la taille des répondants (les grandes entreprises ne vont pas dans la "
      "même direction que les petites : 49,6 contre 47,8 en novembre). " + ref(8) + " Les enquêtes diffèrent "
      "aussi selon l’organisme : le PMI officiel chinois n’est pas celui d’un éditeur privé."),
    P("À ne pas confondre", "sub"),
    P("Un indice de diffusion n’est pas un taux de croissance, et un prix qui « baisse » dans l’enquête n’est "
      "pas un prix à la consommation qui baisse. L’ISM américain, publié mardi, est construit de la même façon "
      "mais n’est pas comparable point par point. " + ref(6)),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart entre production (50,5) et commandes (49,4) : une production qui dépasse les commandes finit "
      "par gonfler les stocks. " + ref(8), "bodyl"),
    P("– Le sens des prix, plus que le niveau : trois mois sous 50 formeraient une tendance. " + ref(8, 9), "bodyl"),
    P("– Les petites entreprises (47,8), souvent plus fragiles que les grandes. " + ref(8), "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le PMI : un indice de diffusion, pas une mesure de croissance",
                                                "title"),
              Spacer(0, 2),
              P("« 49,4 » : un chiffre que l’on lit comme un recul alors qu’il compte des réponses.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le PMI est l’une des premières statistiques publiées chaque mois, ce qui explique son "
                       "poids, et l’une des plus mal comprises. <b>À 49,4, il ne dit pas que l’industrie chinoise "
                       "se contracte ; il dit que, pour une courte majorité d’entreprises, le mois a été moins "
                       "bon que le précédent.</b> C’est la direction des sous-indices, les prix en particulier, "
                       "qu’il faut garder en tête cette semaine.", title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Le rebond est général en Asie, mais il s’appuie sur des données américaines qui ne sont pas encore "
      "tombées : ISM mardi, emploi vendredi. " + ref(1, 6), "bodyl"),
    P("– En Chine, la production repart sans la demande, et les prix reculent : signal de pression "
      "déflationniste. " + ref(8), "bodyl"),
    P("– Les décisions du week-end (Espagne, OPEP+) ont été nettes ou repoussées, jamais ambiguës : la droite a la "
      "majorité, les quotas attendent juin. " + ref(10, 12), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 30 : résultats de Rubrik, conférence GTC de Nvidia à Washington, ouverture de l’Europe et de l’Ibex. "
      "Mardi 1er : ISM manufacturier (10 h, New York), résultats de CrowdStrike, Marvell, MongoDB, Okta, audition à "
      "huis clos de Jensen Huang. Jeudi 3 : ISM des services, audition publique de Jensen Huang au Sénat (10 h, New "
      "York). Vendredi 4 : emploi américain (8 h 30). " + ref(4, 6, 25)),
    P("Moyen terme (décembre et au-delà)", "sub"),
    P("Réunion de la Réserve fédérale en décembre, avec une hausse presque entièrement intégrée ; Congrès espagnol "
      "le 23 décembre ; fin de l’audit de capacité de l’OPEP+ fin mars 2027, puis décision le 6 juin 2027. " +
      ref(2, 13, 10)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi américain solide qui relance les paris de hausse et casse le rebond. " + conf("spéculatif") + " "
      + ref(3), "bodyl"),
    P("– Une confirmation de mines en Ormuz suivie d’une escalade. " + conf("spéculatif"), "bodyl"),
    P("– Une audition de Jensen Huang qui révèle de nouveaux éléments. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Le recul des prix de production chinois, s’il se confirme, desserre la pression sur les coûts "
      "importés. " + conf("spéculatif") + " " + ref(8), "bodyl"),
    P("– Les services d’attestation de capacité pour les prêteurs (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– La concentration du financement de l’IA sur les stades avancés. " + ref(24), "bodyl"),
    P("– L’écart entre prix chinois et cuivre. " + ref(2, 8), "bodyl"),
    P("– Le poids de Vox dans la formation du gouvernement espagnol. " + ref(12, 13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "ISM proche de 50, emploi proche des attentes, audition de Huang sans surprise",
     "Le rebond se tasse sans s’inverser ; la Fed monte en décembre comme prévu"],
    ["B. Rebond élargi", "Emploi faible, taux longs en baisse, bonnes publications logicielles",
     "Les hausses de taux deviennent discutées ; la hausse s’étend aux valeurs de croissance"],
    ["C. Rechute", "Emploi et salaires forts, incident en Ormuz ou révélations sur Nvidia",
     "Retour de la vente sur les valeurs de l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine de rendez-vous : l’emploi américain dira si les actions avaient raison avant les "
                "taux.", "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le rebond de novembre est devenu un fait de marché, pas encore un fait économique. "
               "<b>Il devient une tendance si la donnée américaine ne le contredit pas ; en attendant, la "
               "faiblesse des prix chinois rappelle que l’offre précède la demande.</b> Objection : les Bourses "
               "anticipent souvent l’économie de plusieurs mois. " + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "Asian Stocks Climb After Wall Street Weekly Rebound", "Wisevoter (avec AP)", "30/11/2026, 04 h 43 GMT",
        "https://wisevoter.com/world/2026/11/30/asian-stocks-rise-after-wall-street-rebound", "secondaire"),
    src(2, "Markets live updates: Wall Street extends its rally supported by AI rebound, ASX set to gain",
        "ABC News (Australie)", "30/11/2026, 6 h 52 (Sydney)",
        "https://abc.net.au/news/2026-11-30/asx-markets-business-live-news/107440418", "secondaire",
        "Stephen Letts"),
    src(3, "US Futures Advance on Renewed AI Optimism", "Trading Economics", "30/11/2026, 00 h 35",
        "https://tradingeconomics.com/united-states/stock-market/news/605199", "secondaire", "Jam Kaimo Samonte"),
    src(4, "Friday’s closing numbers and data impacting Asian November 30 - 4 December. US payrolls in focus along "
           "with Jensen Huang being questioned", "Asian Market Sense (Substack)", "28/11/2026",
        "https://asianmarketsense.substack.com/p/fridays-closing-numbers-and-data", "secondaire", "Andrew Sullivan"),
    src(5, "Asian Stocks Rise as Nikkei 225 Tops 60,000 and KOSPI Rallies Nearly 5%", "TokenPost",
        "30/11/2026, 1 h 02 (New York)", "https://www.tokenpost.com/news/investing/64806", "secondaire", "Enna Lee"),
    src(6, "Stock Market Today: Closed, and Monday, November 30’s Schedule", "Regards of Wallstreet",
        "29/11/2026", "https://www.regardsofwallstreet.com/today", "secondaire", "Atul Ghandhi"),
]))
G.append(("Économie mondiale", [
    src(7, "China’s manufacturing PMI edges up in Nov", "China Daily", "30/11/2026",
        "https://www.chinadaily.com.cn/a/202611/30/WS6b0cea25e4b03ebf8519f636.html", "secondaire", "Ouyang Shijia"),
    src(8, "China PMI Manufacturing Edges Up to 49.4, Production Recovers but Demand Lags", "ActionForex",
        "30/11/2026, 03 h 57 GMT",
        "https://www.actionforex.com/live-comments/662461-china-pmi-manufacturing-edges-up-to-49-4-production-recovers-but-demand-lags/",
        "secondaire"),
    src(9, "Purchasing Managers’ Index for October 2026", "Bureau national des statistiques de Chine (NBS)",
        "1/11/2026", "https://www.stats.gov.cn/english/PressRelease/202611/t20261103_1965735.html", "primaire"),
]))
G.append(("Géopolitique", [
    src(10, "OPEC+ fails to agree on 2027 output levels, defers decision to June", "Upstox", "30/11/2026, 8 h 21 (IST)",
        "https://upstox.com/news/business-news/latest-updates/opec-fails-to-agree-on-2027-output-levels-defers-decision-to-june/article-204138/",
        "secondaire"),
    src(11, "OPEC+ Defers 2027 Capacity Baselines and Will Hold Q1 Output Steady", "Particle (synthèse automatique)",
        "30/11/2026 (date relative)",
        "https://particle.news/story/opec-defers-2027-capacity-baselines-and-will-hold-q1-output-steady", "secondaire"),
    src(12, "PP and Vox win 186 seats in Spain’s 29 November vote, left bloc drops to 129", "Pollar (texte généré)",
        "30/11/2026, 04 h 20 UTC", "https://pollar.news/en/event/pp-vox-bloc-wins-186-seats", "secondaire"),
    src(13, "Spain Election Puts Feijóo on Course for Power but Leaves Vox with Greater Influence",
        "International Business Times UK", "30/11/2026, 04 h 36 GMT",
        "https://www.ibtimes.co.uk/spain-election-feijoo-vox-government-influence-1835545", "secondaire",
        "Mohammad Jazib ul Quanain"),
    src(14, "Resultados Elecciones Generales España 2026 : encuestas, sondeos, diputados y resultado del 29-N en directo",
        "El Español", "page consultée le 30/11/2026", "https://www.elespanol.com/elecciones/generales/", "secondaire"),
    src(15, "Spain Election 29 November 2026: What Markets Expect for the Ibex 35, Spanish Bonds and the Euro",
        "Admirals (contenu promotionnel)", "27/11/2026",
        "https://admiralmarkets.com/analytics/traders-blog/spain-election-29-november-2026-markets-ibex-35",
        "secondaire"),
    src(16, "Iran’s “two-day proposal” to open Strait of Hormuz on table, Araghchi says", "Al Jazeera",
        "30/11/2026", "https://www.aljazeera.com/news/2026/11/30/irans-two-day-proposal-to-open-strait-of-hormuz-on-table-araghchi-says",
        "secondaire"),
    src(17, "Iran live updates: Strait of Hormuz closed until US accepts terms, army chief says",
        "Good Morning America (ABC News)", "29/11/2026, 9 h 33",
        "https://www.goodmorningamerica.com/news/live-updates/iran-live-updates-tehran-strait-hormuz-safe-demands-138369648",
        "secondaire", "David Brennan, Nadine El-Bawab"),
]))
G.append(("Technologie et IA", [
    src(18, "Huang’s reinstatement at Nvidia sparks fury in Congress as lawmakers move forward with hearings",
        "PBS NewsHour (AP)", "23/11/2026",
        "https://www.pbs.org/newshour/politics/huangs-reinstatement-at-nvidia-sparks-fury-in-congress-as-lawmakers-move-forward-with-hearings",
        "secondaire", "Lisa Mascaro, Mary Clare Jalonick"),
    src(19, "Moody’s cuts Nvidia outlook to stable, saying Huang’s exit clouds strategy and policy", "investingLive",
        "vers le 19/11/2026 (date non affichée)",
        "https://investinglive.com/stocks/moody-s-cuts-nvidia-outlook-to-stable-saying-huang-s-exit-clouds-strategy-and-policy/",
        "secondaire"),
    src(20, "Jensen Huang scandal", "Wikipédia (anglais)", "page consultée le 30/11/2026",
        "https://en.wikipedia.org/wiki/Jensen_Huang_spying_scandal", "secondaire"),
    src(21, "Amazon set to seal Decart deal worth up to $7.5 billion within days", "CTech by Calcalist",
        "18/11/2026", "https://www.calcalistech.com/ctechnews/article/uckadwd7r", "secondaire",
        "Sophie Shulman, Golan Hazani"),
    src(22, "Amazon Nears $7B Decart Deal, 1.75x Its May Valuation", "FourWeekMBA", "non datée (cite des sources des 18–19/11)",
        "https://fourweekmba.com/ai-amazon-nears-7b-decart-deal-1-75x-its-may-valuation/", "secondaire"),
    src(23, "AI Weekly News Highlights: November 23 - 27, ’26", "AI For Business Users (Substack)", "30/11/2026",
        "https://ssaikia.substack.com/p/ai-weekly-news-highlights-november-639", "secondaire", "Shankar Saikia"),
    src(24, "AI Startups Raise $902 Million in One Week—Here’s Why Later-Stage Rounds Are the New Frontier",
        "InforCapital", "29/11/2026, 09 h 09 UTC",
        "https://inforcapital.com/blog/2026-11-29-ai-startups-raise-902-million-in-one-weekheres-why-later-stage-rounds-are-the-new-frontier/",
        "secondaire", "Alvaro de la Maza Alba"),
    src(25, "NVIDIA GTC Washington, D.C. — November 30–December 3, 2026", "NVIDIA", "page non ouverte",
        "https://www.nvidia.com/en-us/gtc-dc/attend/", "primaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement lu",
             "Toutes les sources ont été consultées le 30 novembre 2026 entre 7 h et 7 h 30 (heure de Paris). "
             "Primaire : émise par l’acteur concerné ; secondaire : média, agrégateur ou lettre.", G,
             "Limites : une seule source primaire lue (NBS, octobre) ; presque tout est de seconde main, et "
             "plusieurs sources sont générées automatiquement ou promotionnelles (Pollar, Particle, Admirals). Le "
             "décompte officiel espagnol, la réaction des marchés européens, le communiqué de l’OPEP+ et l’annonce "
             "d’une éventuelle conclusion du dossier Amazon-Decart n’ont pas été lus. Des pages du Washington Post, "
             "du Statesman et du Jakarta Post n’ont pas pu être ouvertes. Les cours asiatiques sont des relevés de "
             "séance. Écarts relevés : Nikkei et Kospi (page 3), Brent et WTI (page 3), sièges du PP (page 5).")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
