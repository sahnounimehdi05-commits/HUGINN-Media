"""HUGINN Daily Brief — édition n° 011, jeudi 3 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-03.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Jeudi 3 décembre 2026"
ED = "Édition n° 011"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "011")

HEADLINE = ("Nvidia perd 2,7 % après l’interrogatoire de Jensen Huang, le Dow gagne 0,6 % "
            "et le Brent clôt à 95,33 $")

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées aux clôtures du 02/12/2026 et au matin du 03/12 (heure de Paris)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Mercredi, Wall Street a fini en ordre dispersé : le Dow a gagné 0,6 % pour une septième séance de hausse, le "
         "Nasdaq a cédé 0,4 % avec Nvidia, dont les dirigeants sont entendus à huis clos par le Congrès. Le rendement à 10 ans "
         "est resté au-dessus de 5 % et une hausse de la Fed la semaine prochaine est presque entièrement intégrée. Le Brent "
         "a gagné encore 0,6 % malgré des stocks de brut américains en hausse. Anthropic, cotée depuis le 19 novembre, "
         "entre dans les indices les 11 et 21 décembre."),
    chart=dict(
        title="Variation des marchés mercredi 2 décembre 2026",
        note=("Clôtures et règlements du 02/12. Brent : règlement ; WTI : calcul HUGINN à partir du règlement de la veille et de "
              "la hausse relevée (+0,58 $), valeur à confirmer ; Nvidia : un seul compte donne −2,73 %, d’autres −2,2 à −3,7 % "
              "à des heures différentes. Or, S&P 500, bitcoin et 10 ans : non relevés. Pas de photographie."),
        bars=[("WTI (calcul)", 0.7, RED), ("Brent", 0.6, RED), ("Dow Jones", 0.6, RED),
              ("Nasdaq Composite", -0.4, RED), ("Nvidia", -2.7, RED)],
        xmin=-4, xmax=2, step=2),
    big=dict(value="19 Md$",
             label="d’achats liés aux indices sur Anthropic dans son premier mois de cotation, selon une estimation de Berenberg",
             note=("Estimation d’un courtier relayée par la presse, non vérifiée par HUGINN ; une étude Morningstar juge au "
                   "contraire que l’introduction ne déplacera pas immédiatement les indices.")),
    stories=[
        ("Nvidia −2,7 % après l’audition de Huang",
         "Les élus parlent de « cécité volontaire » ; le juriste en chef est entendu mercredi, Huang jeudi devant le Sénat."),
        ("Brent à 95,33 $, stocks en hausse",
         "Les stocks américains de brut gagnent 3,3 millions de barils ; Téhéran réclame la fin du blocus."),
        ("Anthropic : indices les 11 et 21 décembre",
         "Russell 1000 après la clôture du 11 ; Nasdaq-100 et FTSE le 21, selon un relais non confirmé par Nasdaq."),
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
items += item(1, "Wall Street dispersée : le Dow monte, le Nasdaq recule", "Marchés", "probable",
              "Mercredi, le Dow Jones gagne 321,99 points (+0,63 %), à 51 257,32, pour une septième séance de hausse, et le "
              "Nasdaq Composite perd 111,04 points (−0,45 %), à 24 689,01 ; le 10 ans reste au-dessus de 5 % pour la deuxième "
              "séance. " + ref(1, 2, 3) + " <i>Le marché a repris une partie de la hausse de mardi sur les semi-conducteurs ; "
              "la rotation vers les défensives n’annonce pas encore un changement de régime.</i>")
items += item(2, "Une hausse de la Fed la semaine prochaine, presque acquise", "Marchés", "probable",
              "Selon l’outil FedWatch du CME relayé par la presse, les opérateurs intègrent presque totalement 25 points de base de "
              "hausse. " + ref(1, 3) + " Le rapport sur l’emploi américain de novembre tombe vendredi 4. " + ref(8))
items += item(3, "Pétrole : encore une hausse, malgré des stocks en hausse", "Marchés", "probable",
              "Le Brent règle à 95,33 $ (+0,54 $) ; les stocks américains de brut montent de 3,3 millions de barils, contre "
              "0,363 million attendu. " + ref(5, 6) + " Les Gardiens de la révolution disent que trois pétroliers ont heurté des "
              "mines, ce que rien ne vérifie. " + ref(5))
items += item(4, "Huang : douze heures à huis clos, puis son juriste", "Technologie", "confirmé",
              "Après près de douze heures d’interrogatoire mardi, le démocrate Gregory Meeks dit que Huang a concédé que des puces, "
              "pas forcément les siennes, ont atteint la Chine ; Brian Mast parle de « cécité volontaire ». Le juriste en chef, "
              "Tim Teter, est entendu mercredi. " + ref(13, 14, 15))
items += item(5, "Nvidia −2,7 %, audition publique au Sénat jeudi", "Technologie", "probable",
              "Les comptes divergent : −2,73 % à 152,40 $ selon un site, −3 % selon un autre, −2,2 % en séance selon Reuters. "
              + ref(1, 3, 16) + " Huang doit témoigner publiquement devant la commission bancaire du Sénat. " + ref(17))
items += item(6, "Anthropic dans les indices : le 11 puis le 21 décembre", "Technologie", "probable",
              "Selon un avis de FTSE Russell, Anthropic entre dans les indices Russell après la clôture du 11 décembre ; "
              "Bloomberg, relayé par un site, voit une entrée au Nasdaq-100 le 21, non confirmée. " + ref(18, 19, 20, 21) +
              " <i>Voir page 7 pour la mention de conflit d’intérêts.</i>")
items += item(7, "Iran : réclamation de la fin du blocus, aucun apaisement", "Géopolitique", "probable",
              "Le président du Parlement iranien, Mohammad Bagher Ghalibaf, exige la fin immédiate du blocus américain des "
              "exportations de pétrole ; rien dans nos sources ne montre une réponse de Washington. " + ref(5, 11))
items += item(8, "AMD–World Labs, Oracle : deux jalons de l’IA en décembre", "Entrepreneuriat", "spéculatif",
              "AMD a annoncé le 28 septembre l’achat de World Labs pour 8,2 Md$ en actions, clôture attendue en décembre ; "
              "Oracle devrait publier ses résultats le 14. " + ref(23, 24))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> l’accès réseau de cette session n’a pas permis "
          "d’ouvrir les pages ; les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de "
          "recherche, recoupés entre eux. Les deux sources primaires citées (FTSE Russell, OPEC) n’ont pas été ouvertes. "
          "Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la journée", "title"),
              Spacer(0, 2),
              P("Les marchés américains ont clôturé mercredi 2 décembre. Les chiffres sont des clôtures ou règlements du "
                "02/12, sauf mention ; le jeudi 3 est à peine entamé.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "non relevé", "non relevée", "Clôture 02/12 : niveau introuvable " + ref(1)],
    ["Nasdaq Composite", "24 689,01", "−0,45 % (−111,04 pts)", "Clôture 02/12 ; Reuters mi-séance : 24 741,31 (−0,24 %) " + ref(1, 3)],
    ["Dow Jones", "51 257,32", "+0,63 % (+321,99 pts)", "Clôture 02/12 ; mi-séance : 51 349,61 (+0,81 %) " + ref(1, 3)],
    ["Rendement du Trésor 10 ans", "> 5 %", "non relevée", "Deuxième séance au-dessus de 5 %, 02/12 " + ref(1, 4)],
    ["Nvidia (action)", "152,40 $", "−2,73 %", "Clôture 02/12 selon un site ; autres comptes −2,2 à −3,7 % " + ref(1, 3, 15, 16)],
    ["Brent", "95,33 $", "+0,57 % (+0,54 $)", "Règlement 02/12 " + ref(5)],
    ["WTI (janvier)", "≈ 86,99 $", "+0,67 % (+0,58 $)", "Règlement 02/12, calcul HUGINN d’après la hausse relevée " + ref(6)],
    ["Or, bitcoin, dollar", "non relevés", "—", "Aucune valeur du 02/12 trouvée"],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Actions : le Dow résiste, la tech cède", "sub"),
    P("Le Dow Jones gagne 0,63 % et aligne sept séances de hausse, porté par la rotation vers les défensives — pharmacie, "
      "services aux collectivités, finance — tandis que le Nasdaq Composite cède 0,45 % sous l’effet de Nvidia. " +
      ref(1, 3) + " Rocket Companies, selon S&amp;P Dow Jones Indices, entre dans le S&amp;P 500 avant l’ouverture du 4 décembre. "
      + ref(1) + " <i>Un indice qui monte parce que l’argent quitte la tech, ce n’est pas le même marché que celui de mardi.</i> "
      + conf("spéculatif")),
    P("Taux : le 5 % tient", "sub"),
    P("Le rendement à 10 ans reste au-dessus de 5 % pour la deuxième séance, avec une hausse de 25 points de base de la Fed "
      "presque entièrement intégrée pour la semaine prochaine, selon le CME FedWatch rapporté par la presse. " + ref(1, 3, 4) +
      " Nos sources ne donnent pas le niveau exact du 10 ans : HUGINN n’en retient aucun."),
    P("Pétrole : l’offre de risque l’emporte sur les stocks", "sub"),
    P("Le Brent règle à 95,33 $, en hausse de 54 cents, quand l’EIA publie une hausse de 3,3 millions de barils des stocks "
      "américains de brut, contre 0,363 million attendu ; les stocks de Cushing baissent de 590 000 barils. " + ref(5, 6) +
      " Des analystes citent le flux persistant de brut du Golfe, signe d’un excédent possible en 2027, et la force du dollar "
      "comme freins. " + ref(6) + " <i>Quand un marché monte malgré un chiffre baissier, il paie la prime de risque, pas le baril.</i> "
      + conf("probable")),
    P("Ce que nous ne savons pas", "sub"),
    P("Aucun prix de l’or, du bitcoin ou du dollar du 2 décembre n’est ressorti de nos recherches. Plutôt qu’une valeur estimée, "
      "HUGINN laisse la case vide."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le Dow monte et le Nasdaq recule : l’argent change de secteur, pas de direction", "title"),
              Spacer(0, 2),
              P("Séance du mercredi 2 décembre. Chiffres issus de sources secondaires, avec des écarts que nous "
                "signalons.", "dek"), Spacer(0, 5), mk_table,
              P("Les niveaux « non relevés » n’ont pas été trouvés ; rien n’a été estimé, sauf mention « calcul HUGINN ».",
                "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une séance où le plus gros chiffre baissier du jour (le stock de brut) et le plus gros titre (Nvidia) "
                       "ne font pas bouger l’ensemble : <b>le marché traite la politique comme un bruit tant que la Fed "
                       "reste le seul décideur qui compte.</b> Objection : un Dow en hausse sept jours de suite et un 10 ans à "
                       "5 % ne se maintiennent pas indéfiniment. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour son interprétation.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["3 déc.", "Huang devant la commission bancaire du Sénat", "Audition publique ; heure non relevée"],
    ["4 déc.", "Emploi américain (novembre) ; Rocket dans le S&P 500", "Dernier grand chiffre avant la Fed"],
    ["8-9 déc.", "Fed", "Hausse de 25 pb presque intégrée"],
    ["11 déc.", "Entrée d’Anthropic dans les indices Russell", "Après la clôture (avis FTSE Russell)"],
    ["14 déc.", "Résultats d’Oracle (attendus)", "Date donnée par un site, à confirmer"],
    ["17 déc.", "BCE ; inflation finale de novembre", "Hausse de 25 pb très attendue (édition n° 010)"],
    ["21 déc.", "Nasdaq-100 et FTSE Global (Anthropic)", "Nasdaq non confirmé"],
], [62, 150, (FULLW - 16) / 2 - 212])

eco_cols = [
    P("États-Unis : l’emploi, juge de paix de la Fed", "sub"),
    P("Le rapport officiel sur l’emploi de novembre est attendu vendredi 4 décembre. " + ref(8) + " Un suivi hebdomadaire d’ADP "
      "donnait un gain moyen de 21 000 emplois par semaine sur les quatre semaines à la fin du 7 novembre, rythme en "
      "ralentissement. " + ref(8) + " Nous n’avons trouvé ni le rapport ADP de novembre, ni l’ISM des services de ce mois."),
    P("<i>Après les offres d’emploi et l’ISM manufacturier forts cités hier, un chiffre faible vendredi serait le seul "
      "événement capable de modifier le scénario d’une hausse de 25 pb. Un chiffre fort ravive celui de 50 pb.</i> "
      + conf("spéculatif"), "bodyi"),
    P("Énergie : le pétrole reste le déterminant", "sub"),
    P("L’OPEC+ a gardé, le 1er novembre, ses objectifs de production de décembre au niveau de septembre ; la réunion du "
      "29 novembre devait fixer le cadre de 2027. " + ref(9, 10) + " HUGINN n’a pas trouvé le résultat de cette "
      "réunion : nous ne le supposons pas."),
    P("Zone euro : le contexte de mardi", "sub"),
    P("L’estimation rapide d’Eurostat de l’inflation de novembre (3,7 %, contre 4,0 % en octobre) a été présentée dans notre "
      "édition n° 010. Un Brent encore proche de 95 $ fait de la décrue de l’énergie un acquis fragile."),
    cal,
    P("Les dates de la Fed et de la BCE proviennent de nos éditions précédentes ; les autres, des sources du jour.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une journée sans chiffre macro : tout dépend de vendredi", "title"),
              Spacer(0, 2),
              P("Peu de publications mercredi. Le calendrier de la semaine, lui, concentre l’essentiel du risque.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Les stocks de brut en hausse n’ont pas fait baisser le baril : <b>le prix du pétrole est devenu un "
                       "indicateur de géopolitique plus que de demande, ce qui rend l’inflation de janvier dépendante d’un "
                       "détroit.</b> Objection : une seule séance ne prouve pas que les stocks ne comptent plus. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la durée.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Ormuz", "Trois pétroliers sur des mines selon les Gardiens de la révolution ; Brent à 95,33 $ " + ref(5, 7),
     "Une identification du navire ou une revendication contestée par un tiers"],
    ["Blocus américain", "Ghalibaf demande sa fin immédiate ; Washington : rien trouvé dans nos sources " + ref(5, 11),
     "Une réponse publique de Washington ou une reprise de pourparlers"],
    ["Puces et Chine", "Huang entendu douze heures ; Teter mercredi ; Sénat jeudi " + ref(13, 14, 17),
     "Un texte de loi ou une règle d’exportation plus dure " + ref(12)],
    ["Espagne", "Aucun fait nouveau trouvé après notre édition n° 010", "Un accord PP-Vox ou un blocage annoncé"],
], [60, 196, FULLW - 256])

geo_cols = [
    P("Ormuz : une revendication sans vérification", "sub"),
    P("Le rebond du pétrole suit, selon CNBC, des attaques et des menaces sur la navigation dans le Golfe : les Gardiens de "
      "la révolution disent que trois pétroliers ont heurté des mines en essayant de quitter le détroit. " + ref(5) +
      " Le même article précise que la revendication n’est pas vérifiée. Un site d’analyse parle d’« attaques » sur Ormuz "
      "qui alimentent le rebond. " + ref(7) + " HUGINN n’a lu aucune confirmation indépendante, ni de nom de navire."),
    P("Le blocus, toujours là", "sub"),
    P("Ghalibaf, président du Parlement et négociateur en chef de l’Iran, demande à Washington de lever « immédiatement » le "
      "blocus de ses exportations de pétrole. " + ref(5) + " Le 23 novembre, Téhéran promettait déjà « tous les moyens » pour le "
      "contrer. " + ref(11) + " <i>Dix jours plus tard, ni l’un ni l’autre n’a bougé : le blocus et le détroit "
      "restent des cartes de négociation que chacun prétend ne pas avoir besoin de jouer.</i> " + conf("spéculatif")),
    P("Puces : la politique reprend la main", "sub"),
    P("Les élus des deux partis cherchent à durcir l’accès de la Chine aux puces avancées ; la presse sud-coréenne notait dès "
      "le 13 novembre que les restrictions « gagnaient du terrain » au Congrès. " + ref(12) +
      " Les interrogatoires de Huang et de Teter donnent à cette pression une scène publique. " + ref(13, 14)),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait récent sur l’Espagne, l’Ukraine ou la Chine n’est ressorti de nos recherches d’aujourd’hui ; HUGINN "
      "préfère le signaler plutôt que remplir la page."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz, blocus, puces : trois dossiers où chacun attend que l’autre cède", "title"),
              Spacer(0, 2),
              P("Les récits des camps en présence sont invérifiables ici ; seul le prix du pétrole mesure leur crédibilité.",
                "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros.", "note")]),
])

# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Qu’est-ce que Huang a dit aux élus ?",
            "Il a été interrogé près de douze heures mardi à huis clos par des commissions de la Chambre. Meeks, démocrate, dit qu’il a "
            "reconnu que des puces avaient été détournées vers la Chine, sans que ce soient forcément celles de Nvidia ; Mast, "
            "président de la commission des affaires étrangères, parle de « cécité volontaire ». " + ref(13, 15) +
            " HUGINN n’a lu aucune transcription : ce sont des déclarations d’élus.")
tech1 += qa("2. Et le juriste en chef ?",
            "Tim Teter a été entendu mercredi, aussi à huis clos. Huang l’a présenté comme clé de la conformité aux contrôles à "
            "l’exportation ; les élus voulaient l’interroger sur ses échanges avec les agents du Commerce qui enquêtent sur des "
            "soupçons de contrebande de puces. " + ref(14))
tech1 += qa("3. Comment le marché a-t-il réagi ?",
            "Nvidia termine en baisse, de 2,73 % (152,40 $) selon un site, de 3 % selon un autre ; Reuters la voyait à −2,2 % en "
            "séance. " + ref(1, 3, 16) + " <i>Le recul est net mais reste d’une séance : la hausse de mardi sur les "
            "semi-conducteurs a été en partie reprise.</i>")
tech1 += qa("4. Quelle suite ?",
            "Huang doit témoigner publiquement jeudi devant la commission bancaire du Sénat, où sa position — Nvidia doit pouvoir "
            "vendre ses puces à la Chine — sera mise en cause. " + ref(15, 17))
tech1 += qa("5. Que se passe-t-il pour Anthropic en Bourse ?",
            "Le titre est coté depuis le 19 novembre ; son introduction a valorisé l’entreprise à environ 1 500 Md$ selon "
            "Stocktwits. " + ref(21, 22) + " FTSE Russell l’ajoute aux indices Russell le 11 décembre, après la clôture ; "
            "Bloomberg, cité par un site, voit une entrée au Nasdaq-100 le 21 décembre, que Nasdaq n’avait pas confirmée "
            "à la dernière information. " + ref(18, 20))
tech1 += qa("6. Quelles sont les autres opérations de l’IA ?",
            "AMD a annoncé le 28 septembre l’achat de World Labs, le laboratoire d’intelligence spatiale de Fei-Fei Li, pour 8,2 Md$ en "
            "actions ; la clôture est attendue en décembre. " + ref(23) + " Oracle, en baisse de 37,75 % depuis janvier au 10 "
            "novembre, devrait publier ses résultats le 14 décembre. " + ref(24))
tech1 += qa("7. Quelle est la fragilité du cycle ?",
            "Des valorisations qui reposent sur des puces rares, des règles d’exportation incertaines et un financement par "
            "les marchés. <i>Ce n’est pas la demande d’IA qui est en cause, c’est tout ce qui doit tenir autour d’elle.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions sur Nvidia, Anthropic et une IA désormais jugée par ses indices", "title"), Spacer(0, 2),
              P("Les puces se jugent au Congrès, les modèles en Bourse : l’IA est entrée dans le monde des règles.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un patron entendu douze heures et un titre en baisse de 3 % : <b>le marché commence à "
                       "tarifer le risque politique de Nvidia, sans encore le prendre au sérieux.</b> Objection : "
                       "l’audition publique de jeudi peut aussi rassurer. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour son interprétation.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé "
      "par Anthropic. Anthropic est ici le sujet de l’analyse : le lien est donc direct. HUGINN s’en tient aux faits "
      "rapportés par les sources citées et ne porte aucun jugement sur la valeur du titre."),
    P("Ce que l’on sait", "sub"),
    P("Anthropic est cotée depuis le 19 novembre. " + ref(21, 22) + " Selon un avis de FTSE Russell, elle rejoint les indices "
      "Russell après la clôture du 11 décembre. " + ref(18, 19) + " Elle est ajoutée à FTSE Global à effet du 21 décembre et à MSCI Large "
      "Cap (date non lue). " + ref(21) + " Bloomberg, relayé par StockAnalysis, voit une entrée au Nasdaq-100 "
      "le 21, que Nasdaq n’avait pas confirmée. " + ref(20) + " Berenberg estime les achats liés aux indices à plus de 19 Md$ "
      "dans le premier mois ; Morningstar juge que l’introduction ne déplacera pas immédiatement les indices. " + ref(21, 22)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les courtiers qui chiffrent les flux ont intérêt à une estimation spectaculaire, qui attire des clients ; les "
      "gestionnaires indiciels n’ont pas le choix des dates, fixées par les indices ; les actionnaires de référence ont "
      "intérêt à des achats forcés. <i>Une estimation de flux est un argument de vente avant d’être un fait.</i> "
      + conf("spéculatif")),
    P("Ce qui manque pour trancher", "sub"),
    P("Nous n’avons lu ni l’avis de FTSE Russell, ni le prospectus, ni la part du capital réellement flottante, qui détermine "
      "le poids dans les indices. Sans elle, la taille des achats reste inconnue : HUGINN ne la déduit pas."),
]
deep_tbl = table([
    ["Date", "Événement", "Statut"],
    ["19 nov.", "Début de la cotation", "Rapporté " + ref(21)],
    ["11 déc.", "Entrée aux indices Russell (après clôture)", "Avis FTSE Russell " + ref(18)],
    ["21 déc.", "FTSE Global (MSCI : date non lue)", "Annoncé " + ref(21)],
    ["21 déc.", "Nasdaq-100", "Non confirmé " + ref(20)],
], [34, 104, (FULLW - 16) / 2 - 138])
deep2 = [deep_tbl,
         P("Dates rapportées par la presse ; l’avis de FTSE Russell n’a pas été lu.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Absorption</b> : les achats indiciels sont absorbés sans mouvement notable ; l’estimation de Berenberg "
           "se révèle un ordre de grandeur sans effet de prix. " + conf("probable")),
         P("<b>B. Squeeze</b> : une offre limitée face à une demande indicielle datée fait monter le titre avant les "
           "dates, puis le fait retomber. " + conf("spéculatif")),
         P("<b>C. Report</b> : le Nasdaq ne confirme pas, ou une règle change ; le calendrier glisse. " + conf("spéculatif")),
         P("<i>Indicateurs à suivre : le communiqué de Nasdaq, la clôture du 11 décembre, les volumes du 18 au 21 décembre.</i>",
           "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Anthropic dans les indices : ce que l’indexation peut, et ne peut pas, faire à un titre", "title"),
              Spacer(0, 2),
              P("Une introduction à 1 500 Md$ devient un sujet de calendrier : les dates d’entrée dans les indices fixent "
                "quand des acheteurs sans opinion doivent acheter.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Les gestionnaires indiciels achètent à date fixe, quel que soit le prix. "
                       "<b>Ce que l’on peut anticiper, c’est le calendrier ; ce que l’on ne peut pas, c’est l’effet, qui dépend "
                       "d’un flottant que nous ne connaissons pas.</b> Objection : les grands gestionnaires peuvent acheter "
                       "à l’avance, et le flux est alors déjà dans le prix. " + conf("probable") + " pour le calendrier ; "
                       + conf("spéculatif") + " pour l’effet de prix.")),
])

# ------------------------------------------------------------------ 8. opportunité
def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


opp_rows = [
    opp("Verdict", "Aucune opportunité entrepreneuriale n’est assez solide aujourd’hui pour être présentée comme telle. "
        "Plutôt qu’en forcer une, HUGINN détaille ce qu’il a écarté."),
    opp("Piste 1", "Traçabilité des puces d’IA (reprise de l’édition n° 010). Les auditions confirment un besoin de preuve de "
        "destination finale, mais aucune règle n’impose encore une solution. " + ref(13, 14) + " Écartée : le marché dépend "
        "d’une décision politique, pas d’un client identifié."),
    opp("Piste 2", "Services autour des flux indiciels d’Anthropic (données, analyse de flottant). Le besoin existe pour des "
        "courtiers, mais les dates et les montants viennent de sources secondaires et le marché est occupé par les banques et "
        "les fournisseurs d’indices. " + ref(18, 21) + " Écartée : pas d’avantage identifiable pour un nouvel entrant."),
    opp("Piste 3", "Consolidation de l’IA spatiale après l’achat de World Labs par AMD. " + ref(23) + " Le signal est "
        "celui d’une acquisition, pas d’un marché ouvert ; nous n’avons ni chiffres d’usage ni concurrents. Écartée : "
        "aucune donnée pour décrire un client ou un modèle d’affaires."),
    opp("Ce qui changerait", "Une règle d’exportation exigeant une preuve de destination des puces ; une publication "
        "chiffrée sur les acheteurs de calcul qui peinent à prouver leur conformité ; un client prêt à payer, identifié par "
        "un entretien."),
    opp("Prochain test", "Parmi les trois pistes, la première reste la seule vérifiable à bas coût : interroger vingt revendeurs "
        "et cinq cabinets de conformité sur leur façon actuelle de prouver une destination finale. Critère d’arrêt : moins de "
        "cinq acteurs prêts à payer."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : trois pistes examinées, trois écartées", "title"),
              Spacer(0, 2),
              P("Dire qu’aucune idée ne tient vaut mieux qu’en inventer une : voici pourquoi, et ce qui pourrait changer.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Les pistes du jour dépendent toutes d’une décision externe : règle, indice, régulateur. "
                       "<b>Une opportunité qui attend une décision publique n’est pas encore une entreprise, "
                       "c’est une option.</b> " + conf("probable") + " pour cette lecture ; " + conf("spéculatif") +
                       " pour le marché des pistes écartées.", title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Un <b>fonds indiciel</b> (ou « passif ») achète les titres d’un indice dans les proportions de l’indice, sans juger leur "
      "valeur. Quand une société entre dans l’indice, ces fonds doivent acheter son titre à une date donnée : c’est "
      "l’<b>effet d’indexation</b>. Le montant dépend de la part du capital réellement négociable, le <b>flottant</b>."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Anthropic entre dans les indices Russell le 11 décembre et, selon la presse, dans FTSE Global le 21 (MSCI : date non lue) et peut-être "
      "dans le Nasdaq-100 le 21. " + ref(18, 20, 21) + " Berenberg chiffre à plus de 19 Md$ les achats liés aux indices dans le premier "
      "mois ; Morningstar juge que l’impact immédiat sera limité. " + ref(21, 22)),
    P("Pourquoi la date compte plus que le prix", "sub"),
    P("Un gestionnaire actif choisit son moment ; un gestionnaire indiciel achète à la date de rééquilibrage, à la clôture, "
      "pour coller à l’indice. La demande est donc <i>prévisible</i> et <i>insensible au prix</i>. Les autres acteurs peuvent "
      "acheter avant, pour revendre aux fonds : l’effet se déplace alors avant la date."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il n’explique ni la valeur d’une entreprise ni la direction du titre après la date. Les effets d’indexation sont "
      "souvent absorbés en avance ou compensés ensuite ; HUGINN n’a lu aucune étude sur le cas d’Anthropic."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas la prime de terme (concept du 1er décembre), qui concerne les taux longs ; ce n’est pas non plus le "
      "taux neutre (2 décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’avis définitif de Nasdaq, qui n’avait pas confirmé l’entrée au 21 décembre. " + ref(20), "bodyl"),
    P("– Les volumes et l’écart de prix autour de la clôture du 11 décembre.", "bodyl"),
    P("– La part du capital d’Anthropic réellement flottante, que nous n’avons pas trouvée.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’effet d’indexation", "title"),
              Spacer(0, 2),
              P("Que se passe-t-il quand un titre entre dans un indice que des centaines de fonds doivent copier ?", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("L’effet d’indexation est la preuve que le prix d’un titre n’est pas toujours une opinion : "
                       "<b>il peut être le résultat d’un calendrier.</b> C’est la grille de lecture pour les deux "
                       "semaines qui viennent sur Anthropic.", title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Un indice peut monter sans la tech : le Dow gagne 0,6 % quand le Nasdaq perd 0,4 %. " + ref(1, 3), "bodyl"),
    P("– Le pétrole se paie en risque : un Brent à 95 $ malgré des stocks en hausse. " + ref(5, 6), "bodyl"),
    P("– L’IA entre dans le monde des règles : audition du Congrès, et calendrier d’indices. " + ref(13, 18), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 3 : Huang au Sénat. Vendredi 4 : emploi américain, et Rocket dans le S&amp;P 500. " + ref(1, 8, 17)),
    P("Moyen terme (décembre)", "sub"),
    P("Fed les 8-9, Russell le 11, Oracle le 14, BCE le 17, Nasdaq-100 et FTSE le 21. " + ref(18, 20, 24)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi américain très solide qui porte la Fed à 50 pb. " + conf("spéculatif"), "bodyl"),
    P("– Un incident naval confirmé à Ormuz. " + ref(5) + " " + conf("spéculatif"), "bodyl"),
    P("– Une règle d’exportation de puces plus dure. " + ref(12) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Si le 10 ans se détend, la tech retrouve de la marge. " + ref(1, 4), "bodyl"),
    P("– Une règle de traçabilité des puces créerait un marché (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– La rotation vers les défensives : sur plusieurs séances, pas une. " + ref(3), "bodyl"),
    P("– L’écart entre stocks de brut et prix du baril. " + ref(5, 6), "bodyl"),
    P("– Les flux indiciels sur Anthropic. " + ref(18, 21), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "Emploi proche des attentes, pas d’incident à Ormuz, auditions sans règle nouvelle",
     "Fed +25 pb le 9 ; le 10 ans se stabilise vers 5 %"],
    ["B. Surchauffe", "Emploi fort, Brent au-dessus de 95 $",
     "Paris sur 50 pb ; dollar et taux plus haut ; tech sous pression"],
    ["C. Rechute", "Incident naval, règle d’exportation brutale, ou 10 ans bien au-dessus de 5 %",
     "Vente de l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où l’emploi, la Fed et le Congrès décident de ce que vaut un marché qui hésite.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché n’est pas encore sorti de son équilibre fragile. "
               "<b>Vendredi dira si l’économie américaine justifie les taux ; le reste — Nvidia, Ormuz, indices — "
               "ne fait que déplacer les parts.</b> Objection : un Dow en hausse sept jours de suite peut "
               "refléter une économie plus solide que prévu. " + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "Wall Street Ends Mixed; Nvidia Weighs on Nasdaq", "GV Wire", "02/12/2026",
        "https://gvwire.com/2026/12/02/wall-street-ends-mixed-nvidia-weighs-on-nasdaq/", "secondaire"),
    src(2, "Wall Street mixed; Nvidia weighs on Nasdaq", "Kitco (dépêche)", "02/12/2026",
        "https://www.kitco.com/news/off-the-wire/2026-12-02/wall-street-mixed-nvidia-weighs-nasdaq", "secondaire"),
    src(3, "Dow Extends Winning Streak to Seven Sessions, Up 321 Points as Rising Yields Push Money Into Defensive Names",
        "BigGo Finance", "02/12/2026 (date non lue)",
        "https://finance.biggo.com/news/61a48353-0aa4-40d0-b48f-5df8f60445a9", "secondaire"),
    src(4, "Wall Street Loses Its Oracle, Nvidia Gets Grilled, and the 10-Year Won’t Let Go of 5%", "Options Oracle (Substack)",
        "date non lue", "https://optionsoracle.substack.com/p/wall-street-loses-its-oracle-nvidia", "secondaire"),
    src(5, "Oil extends rally as mounting attacks on Gulf shipping raise supply concerns", "CNBC", "02/12/2026",
        "https://www.cnbc.com/2026/12/02/oil-price-shipping-hormuz-wti-brent.html", "secondaire"),
    src(6, "Crude Prices Underpinned by Global Supply Disruptions", "Barchart via TradingView", "02/12/2026 (date non lue)",
        "https://www.tradingview.com/news/barchart:4267742ba094b:0-crude-prices-underpinned-by-global-supply-disruptions/",
        "secondaire"),
    src(7, "Oil Price Forecast: Hormuz Attacks Fuel WTI and Brent Rebound", "FXEmpire", "02/12/2026 (date non lue)",
        "https://www.fxempire.com/forecasts/article/oil-price-forecast-hormuz-attacks-fuel-wti-and-brent-rebound-1649387",
        "secondaire"),
]))
G.append(("Économie mondiale", [
    src(8, "ADP weekly hiring slows in early November 2026", "StockAnalysis", "nov. 2026 (date non lue)",
        "https://stockanalysis.com/news/adp-weekly-hiring-slows-early-november-2026/", "secondaire", reconstructed=True),
    src(9, "OPEC+ subgroup keeps oil production quotas unchanged for December", "World Oil", "01/11/2026",
        "https://worldoil.com/news/2026/11/1/opec-subgroup-keeps-oil-production-quotas-unchanged-for-december/", "secondaire"),
    src(10, "Saudi Arabia, Russia, Iraq, Kuwait, Kazakhstan, Algeria, and Oman reaffirm commitment to market stability",
        "OPEC (communiqué)", "01/11/2026", "https://www.opec.org/pr-detail/2033620-1-november-2026.html", "primaire"),
]))
G.append(("Géopolitique", [
    src(11, "Iran vows every means to counter US blockade of Hormuz after Trump threat", "Euronews", "23/11/2026",
        "https://www.euronews.com/2026/11/23/iran-vows-every-means-to-counter-us-blockade-of-hormuz-after-trump-threat",
        "secondaire"),
    src(12, "China’s access to Nvidia chips in doubt as curbs gain traction in US Congress", "Korea Times", "13/11/2026",
        "https://www.koreatimes.co.kr/world/20261113/chinas-access-to-nvidia-chips-in-doubt-as-curbs-gain-traction-in-us-congress",
        "secondaire"),
]))
G.append(("Technologie et IA", [
    src(13, "Jensen Huang admitted that Nvidia chips had been diverted to China, lawmakers say", "CNBC", "02/12/2026",
        "https://www.cnbc.com/2026/12/02/jensen-huang-nvidia-chips-china-testimony.html", "secondaire"),
    src(14, "After Nvidia’s Huang testifies, lawmakers question company VP over chip smuggling", "Christian Science Monitor",
        "02/12/2026", "https://www.csmonitor.com/USA/Politics/2026/1202/jensen-huang-nvidia-chips-china", "secondaire"),
    src(15, "Nvidia stock slides as lawmakers accuse Huang of “willful blindness”", "Investing.com", "02/12/2026 (date non lue)",
        "https://www.investing.com/news/stock-market-news/nvidia-shares-fall-premarket-as-lawmakers-accuse-huang-of-willful-blindness-5061086",
        "secondaire"),
    src(16, "Nvidia Stock Slides 2.73% After Congressional Grilling Over China Chip Diversion", "ByteWire News",
        "02/12/2026 (date non lue)",
        "https://bytewire.news/nvidia-stock-slides-2-73-after-congressional-grilling-over-china-chip-diversion/", "secondaire"),
    src(17, "Jensen Huang to testify publicly as Nvidia scrutiny deepens on Capitol Hill", "News4Jax (reprise)", "03/12/2026",
        "https://www.news4jax.com/business/2026/12/03/jensen-huang-to-testify-publicly-as-nvidia-scrutiny-deepens-on-capitol-hill/",
        "secondaire"),
    src(18, "Avis d’indice FTSE Russell n° 2622567 (inclusion d’Anthropic)", "FTSE Russell", "nov.-déc. 2026 (date non lue)",
        "https://research.ftserussell.com/products/index-notices/home/getnotice/?id=2622567", "primaire", reconstructed=True),
    src(19, "Avis d’indice FTSE Russell n° 2622497", "FTSE Russell", "nov.-déc. 2026 (date non lue)",
        "https://research.ftserussell.com/products/index-notices/home/getnotice/?id=2622497", "primaire", reconstructed=True),
    src(20, "Anthropic is on track to join the Nasdaq 100 on December 21, so index funds will have to buy its shares",
        "StockAnalysis", "nov.-déc. 2026 (date non lue)",
        "https://stockanalysis.com/news/anthropic-nasdaq-100-funds-december-21/", "secondaire"),
    src(21, "Anthropic To Join MSCI Large Cap And FTSE Global Indexes After Record IPO", "Stocktwits",
        "nov.-déc. 2026 (date non lue)",
        "https://stocktwits.com/news-articles/markets/equity/anthropic-to-join-msci-large-cap-and-ftse-global-indexes-after-record-ipo/cNbio70R90w",
        "secondaire"),
    src(22, "ANT Stock’s $1.5T Debut Won’t Immediately Move The Needle For Nasdaq, S&P 500, Says Morningstar — Here’s Why",
        "Stocktwits", "nov. 2026 (date non lue)",
        "https://stocktwits.com/news-articles/markets/equity/ant-stock-s-1-5-t-debut-won-t-immediately-move-the-needle-for-nasdaq-s-and-p-500-says-morningstar-here-s-why/cNbLC69R9iZ",
        "secondaire"),
    src(23, "AMD buys World Labs for $8.2 billion (Fei-Fei Li)", "Tech Insider", "28/09/2026 (annonce)",
        "https://tech-insider.org/amd-buys-world-labs-8-2-billion-fei-fei-li-2026/", "secondaire", reconstructed=True),
    src(24, "Only One Analyst Rates Oracle a Sell. What Does the Lone Bear See?", "24/7 Wall St.", "10/11/2026",
        "https://247wallst.com/investing/2026/11/10/only-one-analyst-rates-oracle-a-sell-what-does-the-lone-bear-see/",
        "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 3 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : pages non ouvertes (accès réseau restreint), faits tirés d’extraits ; les deux avis FTSE Russell et le "
             "communiqué de l’OPEC n’ont pas été lus ; niveaux du S&amp;P 500, du 10 ans, de l’or et du bitcoin non trouvés ; "
             "WTI calculé ; écarts entre sources signalés dans le texte. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
