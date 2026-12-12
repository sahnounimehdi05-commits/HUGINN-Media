"""HUGINN Daily Brief — édition n° 020, samedi 12 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-12.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 12 décembre 2026"
ED = "Édition n° 020"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "020")

HEADLINE = ("Wall Street a perdu près de 3 % jeudi ; le Sénat américain devait trancher sur le budget "
            "et le financement de l’IA reste en suspens")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Marchés fermés : dernière clôture retrouvée = jeudi 10/12 (celle du 11/12 non retrouvée)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 a cédé 2,9 % à 7 046,57 points, le Dow 3,1 % à 49 148,59 et le Nasdaq 3 % à 23 334,34 le 10 décembre. "
         "Le Sénat devait voter vendredi le texte budgétaire de la Chambre ; son issue n’a pas été retrouvée. "
         "Nvidia, Nscale et Anthropic : la question du crédit domine l’IA."),
    chart=dict(
        title="Variations de la séance du jeudi 10 décembre (clôtures) et du bitcoin le mercredi 9",
        note=("Clôtures du 10/12 : S&amp;P 500 −2,9 % (7 046,57), Nasdaq Composite −3,0 % (23 334,34), Dow Jones −3,1 % (49 148,59). "
              "Bitcoin : +6,6 % le mercredi 9/12 selon Kitco, hors clôture, autre journée que les indices. Pas de photographie."),
        bars=[("Bitcoin, mer. 9/12", 6.6, GREY), ("S&P 500, clôture 10/12", -2.9, RED),
              ("Nasdaq Composite, clôture 10/12", -3.0, RED), ("Dow Jones, clôture 10/12", -3.1, RED)],
        xmin=-6, xmax=9, step=3),
    big=dict(value="−1 587",
             label="points : recul du Dow Jones le 10 décembre (−3,1 %), clôture à 49 148,59 ; près de 95 % des valeurs du S&amp;P 500 ont baissé",
             note="Chiffres d’un récapitulatif de séance (extrait de recherche) ; la page n’a pas pu être ouverte."),
    stories=[
        ("Budget américain : l’issue inconnue",
         "La Chambre a voté 344 contre 74 une prolongation jusqu’au 19 mars 2027 ; le Sénat devait voter vendredi, sans résultat retrouvé à la rédaction."),
        ("Nvidia sous pression",
         "Après l’audition de Jensen Huang le 3 décembre, le secrétaire au Commerce Howard Lutnick doit témoigner le 17, sous menace d’assignation."),
        ("Nscale, Anthropic : le crédit avant tout",
         "Un accord de 45 Md$ pour 460 MW en West Virginia dépend d’un financement non bouclé ; Nvidia envisage de se porter garant."),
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
items += item(1, "Wall Street : S&amp;P 500 −2,9 %, Dow −3,1 %, Nasdaq −3 %", "Marchés", "probable",
              "Clôtures du 10/12 : S&amp;P 500 7 046,57 (−211,50), Dow 49 148,59 (−1 586,58), Nasdaq 23 334,34 (−729,04) ; près de 95 % des valeurs de l’indice ont reculé. La séance du 11 n’a pas été retrouvée. " + ref(1))
items += item(2, "Budget fédéral : un vote de vendredi sans résultat connu", "Géopolitique", "probable",
              "La Chambre a adopté 344-74 une prolongation jusqu’au 19 mars 2027 ; Thune a déposé une motion de clôture ; sans consentement unanime, le vote final pouvait glisser au week-end. " + ref(7, 8, 9))
items += item(3, "Le Sénat avait rejeté son propre grand texte", "Géopolitique", "probable",
              "Mercredi 9, le vote de procédure sur le « megabill » a échoué (45-50 selon Bloomberg Government ; les chaînes Fox rapportent le même résultat sous la forme 50-45). " + ref(8))
items += item(4, "Nvidia : Lutnick attendu le 17 décembre", "Technologie", "probable",
              "Les sénateurs ont voté une assignation si le secrétaire au Commerce ne vient pas ; la Maison-Blanche dit qu’il témoignera. Huang a concédé que des puces avaient probablement été détournées vers la Chine. " + ref(10, 11, 12))
items += item(5, "Nscale et Anthropic : 45 Md$ et un financement incomplet", "Technologie", "probable",
              "Accord d’environ 45 Md$ sur six ans pour environ 460 MW en West Virginia ; Nscale reconnaît ne pas avoir sécurisé le financement du premier bâtiment ; Anthropic peut se retirer à une échéance. " + ref(14, 15, 21))
items += item(6, "Bitcoin : un rebond de 6,6 % sur un fond de deux ans au plus bas", "Marchés", "spéculatif",
              "+6,6 % le mercredi 9 selon Kitco, après un plus bas de deux ans à 50 861 $ le 3 décembre ; les sources de prix divergent d’un site à l’autre. " + ref(3, 4))
items += item(7, "Banques centrales : une semaine de décisions annoncée", "Économie", "spéculatif",
              "Un calendrier non officiel place BoE et BCE le 17 et la BoJ le 18 décembre ; un article non daté attend des hausses. Aucune de ces données n’a été confirmée par un site de banque centrale. " + ref(5, 6))
items += item(8, "Capital-risque : des rachats d’équipes d’IA en série", "Entrepreneuriat", "probable",
              "Datmos fusionne avec TrueHorizon AI (décembre 2026, conditions non communiquées) ; Poetic rachète Aneta, laboratoire d’agents de recherche longue durée. " + ref(19, 20))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche ; aucune source primaire n’a été lue. "
          "Le samedi, les marchés sont fermés. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations à l’issue d’une semaine tendue", "title"),
              Spacer(0, 2),
              P("Samedi 12 décembre : marchés fermés, budget américain à vérifier, banques centrales la semaine prochaine.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 046,57", "−2,9 %", "Clôture du 10/12 " + ref(1)],
    ["Dow Jones", "49 148,59", "−3,1 %", "Clôture du 10/12 " + ref(1)],
    ["Nasdaq Composite", "23 334,34", "−3,0 %", "Clôture du 10/12 " + ref(1)],
    ["Bitcoin", "n.d.", "+6,6 %", "Mercredi 9/12, hors clôture " + ref(3)],
    ["Bitcoin, plus bas", "50 861 $", "—", "Plus bas de deux ans, 3/12 " + ref(4)],
    ["Or (once)", "3 756 $", "+2,6 %", "New York, 3/12 " + ref(4)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Un recul large", "sub"),
    P("Près de 95 % des valeurs du S&amp;P 500 ont reculé le 10 décembre ; le Dow a perdu 1 586,58 points. " + ref(1) +
      " La semaine précédente, le vendredi 4, les actions américaines avaient déjà fini en baisse, avec une chute des valeurs d’IA qui a effacé les gains hebdomadaires. " + ref(2) +
      " <i>Deux séances rouges en sept jours ne font pas une tendance, mais elles montrent que le marché cherche encore le prix du risque lié à l’IA.</i> " + conf("probable")),
    P("Bitcoin et or : des signaux contradictoires", "sub"),
    P("Le bitcoin a touché 50 861 $ le 3 décembre, un plus bas de deux ans, tandis que l’or gagnait 2,6 % à environ 3 756 $. " + ref(4) +
      " Kitco rapporte un rebond de 6,6 % le mercredi 9. " + ref(3) +
      " Les niveaux ne sont pas homogènes entre sources et aucune clôture du 11 n’a été lue. " + conf("spéculatif")),
    P("Ce qui manque", "sub"),
    P("Les clôtures du vendredi 11, les rendements obligataires, le dollar, le Brent et les devises n’ont pas été retrouvés dans des sources datées de décembre ; le seul prix du Brent consulté date de fin septembre (près de 104 $). " + ref(13) +
      " Nous ne les publions donc pas."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Une séance à −3 % : le marché reprice le risque, et les données du vendredi manquent", "title"),
              Spacer(0, 2),
              P("Samedi, les marchés sont fermés : les chiffres sont ceux de la dernière clôture retrouvée, le 10 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un recul quasi général (95 % des valeurs) signale une décision de réduire le risque, pas un règlement de comptes sur un titre. "
                       "<b>Ce n’est pas encore une rupture : tant que l’on ignore la clôture du 11 et la décision budgétaire, le chiffre du jour est un instantané.</b> "
                       "Objection : un récapitulatif unique ne dit rien des causes. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["17 déc.", "BoE et BCE (calendrier privé)", "Non confirmé " + ref(6)],
    ["17 déc.", "Lutnick, Commission bancaire du Sénat", "Annoncé " + ref(10, 11)],
    ["18 déc.", "Banque du Japon (calendrier privé)", "Non confirmé " + ref(6)],
    ["19 mars 2027", "Échéance du texte budgétaire de la Chambre", "Si adopté " + ref(7, 9)],
], [48, 118, (FULLW - 16) / 2 - 166])

eco_cols = [
    P("Une semaine de banques centrales", "sub"),
    P("Un calendrier d’agrégateur place les décisions de la Banque d’Angleterre et de la BCE le 17 décembre, celle de la Banque du Japon le 18. " + ref(6) +
      " Un article non daté de The Standard affirme que ces trois banques sont attendues en hausse, la Banque du Japon de 25 points de base à 1,5 %. " + ref(5) +
      " Ni les dates ni les anticipations n’ont été confirmées sur un site officiel, et ces sources peuvent dater d’une autre semaine. " + conf("spéculatif")),
    P("Ce que nous ne pouvons pas dire", "sub"),
    P("Les niveaux actuels des taux directeurs de la Fed, de la BCE et de la BoE n’ont pas été relevés dans une source datée de décembre 2026. L’édition du 11 décembre mentionnait une hausse de la Fed ; elle n’a pas été revérifiée aujourd’hui."),
    P("Pourquoi la semaine prochaine compte", "sub"),
    P("Si plusieurs banques centrales relèvent leurs taux à quelques jours d’intervalle, le coût du crédit, dont dépend le financement de l’IA, monte partout à la fois. <i>C’est une hypothèse de travail, pas un fait.</i> " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Banques centrales : une semaine décisive annoncée, des données à confirmer", "title"),
              Spacer(0, 2),
              P("Les sources trouvées sont indirectes ; la prudence s’impose.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un calendrier non confirmé reste un calendrier. "
                       "<b>Le fait établi est le recul de Wall Street ; le reste est une attente de marché, pas une décision.</b> "
                       "Objection : les dates du 17 et du 18 sont plausibles au regard du rythme habituel des banques centrales, mais plausible n’est pas confirmé. "
                       + conf("spéculatif") + " pour les anticipations.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Sénat : vote de procédure sur le « megabill » échoué", ref(8)],
    ["09/12/2026", "Chambre : stopgap jusqu’au 19/03/2027, 344-74", ref(9)],
    ["10/12/2026", "Thune dépose la motion de clôture", ref(7)],
    ["11/12/2026", "Échéance de financement, vote attendu", ref(7, 8)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Un grand paquet abandonné", "sub"),
    P("Le Sénat a échoué mercredi à faire avancer un texte regroupant plusieurs priorités de fin d’année, dont la défense et un projet agricole ; Bloomberg Government donne 45-50. " + ref(8, 9) +
      " Thune s’est tourné vers le texte de la Chambre, plus court, adopté 344-74. " + ref(7, 9) + " " + conf("probable")),
    P("Les résistances", "sub"),
    P("Des appropriateurs républicains jugent que le texte de la Chambre omet des fonds militaires réclamés par l’administration ; le sénateur Jerry Moran dit connaître plusieurs élus qui ne voteront rien sans le projet agricole. " + ref(7, 9) +
      " Un vote final pouvait glisser jusqu’au week-end sans consentement unanime. " + ref(7)),
    P("Issue inconnue", "sub"),
    P("Nous n’avons trouvé aucune source rapportant l’adoption ou l’échec du vote de vendredi, ni l’existence d’un arrêt partiel des services fédéraux. <b>Le lecteur doit vérifier ce point avant toute décision.</b> " + conf("spéculatif")),
    P("Nvidia et la Chine", "sub"),
    P("Jensen Huang a été auditionné le 3 décembre par la Commission bancaire du Sénat ; il a concédé que des puces avaient probablement été détournées vers la Chine tout en niant toute violation volontaire. " + ref(12) +
      " Les sénateurs ont voté une assignation de Lutnick s’il ne se présente pas le 17 ; la Maison-Blanche dit qu’il témoignera. " + ref(10, 11) + " " + conf("probable")),
    P("Contradiction entre sources", "sub"),
    P("Une source de recherche évoque une démission de Huang, une autre un retour ; aucune n’est corroborée et nous ne les retenons pas. " + conf("spéculatif")),
    P("Iran", "sub"),
    P("Aucun fait daté de décembre sur le détroit d’Ormuz n’a été retrouvé ; les récits consultés les plus récents datent de fin septembre. " + ref(13)),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : un budget à vérifier, Nvidia dans le viseur du Sénat", "title"),
              Spacer(0, 2),
              P("Le vote de vendredi a eu lieu ou non ; nos sources s’arrêtent avant.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Quel est l’accord ?",
            "Fin août 2026, Anthropic a convenu de dépenser environ 45 Md$ sur six ans pour louer de la capacité auprès de Nscale, soit environ 460 MW sur le campus de West Virginia, avec une mise en service attendue fin 2027. " + ref(14, 21))
tech1 += qa("2. Où est le trou ?",
            "Dans ses documents d’introduction en bourse, Nscale indique ne pas avoir sécurisé le financement du premier bâtiment ; Anthropic peut se retirer si le financement n’est pas en place à une échéance fixée. " + ref(15, 17))
tech1 += qa("3. Qui peut le combler ?",
            "Nvidia aurait discuté d’une garantie de la dette ; Bloomberg a corroboré, selon The Next Web. Rien ne confirme qu’elle soit conclue. " + ref(15, 17))
tech1 += qa("4. Quel financement existe ?",
            "En septembre, Nscale a annoncé 3,36 Md$ levés par obligations convertibles ; l’entreprise a déposé une introduction à la NYSE, en précisant ne pas compter sur elle seule. " + ref(16))
tech1 += qa("5. Un revers ailleurs ?",
            "Microsoft s’est retiré d’un accord d’ancrage pour un autre site de Nscale après des retards de raccordement électrique ; Nscale cherche un second accord avec Anthropic pour le campus Monarch. " + ref(16, 18))
tech1 += qa("6. Et la pause ?",
            "L’édition n° 019 rapportait, d’après Bloomberg, une « réduction maîtrisée » des travaux ; nous ne l’avons pas retrouvée dans cette recherche. " + conf("spéculatif"))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Nscale et Anthropic : un contrat de 45 Md$ qui attend son financement", "title"), Spacer(0, 2),
              P("L’infrastructure d’IA se heurte au prix et à la disponibilité du crédit.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un contrat d’un tel montant, assorti d’une clause de sortie liée au financement, <b>fait porter le risque sur le prêteur ou le garant, pas sur le client.</b> "
                       "Objection : les récits datent d’octobre à décembre et la situation a pu évoluer. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Anthropic, partie à l’accord discuté ici, édite l’un de ces outils ; HUGINN le signale par transparence et n’a pas d’autre conflit connu avec les sociétés citées."),
    P("Ce que l’on sait", "sub"),
    P("L’accord, rapporté d’abord en août, couvre environ 460 MW ; Nscale a ensuite levé 3,36 Md$ en convertibles et déposé son introduction à la NYSE. " + ref(14, 16, 21) +
      " Datacenter Frontier note que le financement des centres de données d’IA se durcit pour les grands acteurs. " + ref(18)),
    P("Le mécanisme", "sub"),
    P("Sans financement avant l’échéance, Anthropic peut sortir ; avec une garantie de Nvidia, la signature de Nvidia porte la dette, donc le risque. " + ref(15, 17) +
      " La même logique de cosignature est évoquée par TechCrunch dès le 30 octobre. " + ref(17)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Nscale a intérêt à présenter le financement comme proche ; Nvidia, à conserver l’option sans s’engager ; Anthropic, à garder sa sortie. " + ref(15, 17) +
      " <i>Chaque acteur retarde l’engagement qui lui coûterait le plus ; la contrainte est une signature, pas une puce.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["26/08", "Accord de 45 Md$ rapporté", ref(21)],
    ["04/09", "Pré-introduction : 3,5 Md$ en discussion", ref(16)],
    ["30/10", "Nvidia envisage de cosigner", ref(17)],
    ["03/12", "Audition de Huang au Sénat", ref(12)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Dates tirées d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Garantie signée</b> par Nvidia ; le chantier avance, le risque se concentre chez le fabricant. " + conf("spéculatif")),
         P("<b>B. Renégociation</b> : Anthropic réduit ou déplace une partie de sa capacité. " + conf("spéculatif")),
         P("<b>C. Contagion</b> : d’autres projets de capacité tiers manquent de crédit. " + conf("spéculatif")),
         P("<i>À surveiller : l’annonce d’un garant, la date limite de financement, et le climat politique autour de Nvidia le 17.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nscale : qui signe, porte le risque", "title"),
              Spacer(0, 2),
              P("Un contrat de 45 Md$, une clause de sortie et un garant potentiel : l’architecture du crédit de l’IA.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le projet montre que <b>la chaîne de valeur de l’IA est limitée par la signature de crédit, pas par le silicium.</b> "
                       "Objection : un seul projet, et le dossier peut avoir évolué depuis octobre. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste assez solide aujourd’hui. Une idée examinée ; elle ne passe pas le test des sources."),
    opp("Signal", "Les rachats d’équipes d’IA se multiplient : Poetic achète Aneta, Datmos fusionne avec TrueHorizon AI. " + ref(19, 20)),
    opp("Idée", "Un service de mise en relation et de valorisation pour les petits laboratoires d’agents d’IA et les éditeurs de logiciels sectoriels qui veulent les racheter."),
    opp("Client", "Éditeurs de logiciels sectoriels et fondateurs de laboratoires d’IA ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Deux transactions ne font pas un marché ; conditions financières non communiquées ; les banques d’affaires couvrent déjà ce segment."),
    opp("Écartée", "Suivi de chantiers d’IA pour prêteurs (édition précédente) : pas de nouvel élément aujourd’hui."),
    opp("Prochain test", "Dénombrer les rachats de moins de 50 M$ des douze derniers mois (Dealroom) et interroger cinq fondateurs. Arrêt : moins de trois acheteurs récurrents."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Racheter des équipes d’agents d’IA : un marché visible, une niche non démontrée", "title"),
              Spacer(0, 2),
              P("Les petites acquisitions se multiplient ; la question est de savoir si un intermédiaire spécialisé a sa place.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Des transactions visibles ne prouvent pas un besoin d’intermédiaire. "
                       "<b>Le test n’est pas le nombre de rachats : c’est la part qui passe aujourd’hui sans conseil, faute d’acheteur identifié.</b> "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Une <b>condition suspensive de financement</b> (<i>financing condition</i>) permet à une partie de renoncer à un contrat si le financement n’est pas réuni à une date convenue. "
      "C’est une définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Dans l’accord Nscale-Anthropic, le client peut se retirer si le financement n’est pas en place à l’échéance fixée. " + ref(15, 17) +
      " Le risque de financement reste donc du côté du fournisseur."),
    P("Un exemple chiffré", "sub"),
    P("Un fournisseur doit lever 10 pour bâtir une capacité promise à un client ; à la date limite, il n’a réuni que 6. Si le contrat contient la condition, le client sort sans pénalité et le fournisseur garde 6 de dette ou de capital engagés. "
      "Exemple pédagogique de HUGINN, non lié à des données réelles."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas qui paiera si la condition joue : tout dépend des pénalités, des garanties et de la propriété de l’actif."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas la clause de force majeure (événement extérieur), ni la garantie de valeur résiduelle (couvrir la valeur future d’un actif), ni le <i>covenant</i> financier (engagement d’un emprunteur envers ses prêteurs)."),
    P("Ce qu’il faut observer", "sub"),
    P("– La date limite du contrat et ses éventuelles prolongations.", "bodyl"),
    P("– L’identité et la signature de l’éventuel garant.", "bodyl"),
    P("– Les sorties de capital chez les fournisseurs concernés.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La condition suspensive de financement : qui porte le risque d’un contrat d’IA", "title"),
              Spacer(0, 2),
              P("Pourquoi un contrat de 45 Md$ peut ne jamais se traduire en béton.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un contrat annoncé n’est pas un contrat financé. "
                       "<b>Lire la clause de sortie avant le montant : c’est elle qui dit qui porte réellement le risque.</b> "
                       "Reste que le texte exact de la clause n’a pas été lu.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Deux séances rouges en sept jours : le marché réduit son exposition au risque d’IA. " + ref(1, 2), "bodyl"),
    P("– Un contrat d’IA se lit par sa clause de financement. " + ref(15, 17), "bodyl"),
    P("– Le dossier budgétaire américain était sans résultat connu à la rédaction. " + ref(7, 8), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 14 : clôtures du 11 et réaction au vote du Sénat ; jeudi 17 : Lutnick devant le Sénat ; décisions de banques centrales (dates non confirmées). " + ref(6, 10)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Échéance du texte budgétaire le 19 mars 2027 ; financement de Nscale ; suites de l’affaire Nvidia. " + ref(7, 14)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un arrêt partiel des services fédéraux si le vote a échoué. " + ref(7) + " " + conf("spéculatif"), "bodyl"),
    P("– Un durcissement du crédit pour l’infrastructure d’IA. " + ref(15, 18) + " " + conf("probable"), "bodyl"),
    P("– Des restrictions d’export plus dures sur les puces. " + ref(10, 12) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Consolidation des petites équipes d’IA. " + ref(19, 20), "bodyl"),
    P("– Un rebond des actifs risqués après la volatilité. " + ref(3), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Garanties de crédit des fournisseurs de puces. " + ref(15, 17), "bodyl"),
    P("– Enquêtes parlementaires autour de Nvidia. " + ref(10, 11, 12), "bodyl"),
    P("– Prix du bitcoin entre 50 000 $ et ses plus bas. " + ref(3, 4), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Budget adopté, garantie annoncée pour Nscale, Lutnick coopère",
     "Prime de risque en baisse ; rebond des valeurs d’IA"],
    ["B. Surplace", "Budget adopté au dernier moment, financement toujours en attente",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Arrêt prolongé, hausses de taux concertées, crédit d’IA durci",
     "Nouvelles baisses ; projets d’IA reportés"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un budget à vérifier, une IA qui cherche son garant, des banques centrales attendues.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la contrainte de l’IA est devenue le crédit, et son prix dépend de décisions politiques et monétaires de la semaine prochaine. "
               "<b>Ce n’est pas la demande qui est mise à l’épreuve, mais la capacité à signer.</b> "
               "Objection : une partie des sources est ancienne ou indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Thursday 12/10/2026", "La Nación (récapitulatif de séance)", "10/12/2026",
        "https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-thursday-12102026-nid10122026/", "secondaire"),
    src(2, "U.S. stocks close lower", "The Star (Malaisie)", "04/12/2026 (d’après l’adresse)",
        "https://www.thestar.com.my/news/world/2026/12/05/us-stocks-close-lower", "secondaire"),
    src(3, "Bitcoin rises about 6.6% on Wednesday as gold tests its trend band", "Kitco", "10/12/2026 (d’après l’adresse)",
        "https://www.kitco.com/opinion/2026-12-10/bitcoin-rises-about-66-wednesday-gold-tests-its-trend-band", "secondaire"),
    src(4, "Gold jumps 2.6% on Dec 3 as bitcoin hits a two-year low", "Nation Thailand", "03/12/2026",
        "https://www.nationthailand.com/business/40074245", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(5, "Major central banks keep hiking rates but next year could see some cuts", "The Standard (Hong Kong)", "date non lue",
        "https://www.thestandard.com.hk/finance/article/351048/Major-central-banks-keep-hiking-rates-but-next-year-could-see-some-cuts", "secondaire"),
    src(6, "Calendrier de la semaine du 14/12/2026 (Thrive in Markets)", "Thrive in Markets", "décembre 2026",
        "https://thriveinmarkets.com/calendar/2026-12-14/", "secondaire", reconstructed=True),
]))
G.append(("Géopolitique et stratégie", [
    src(7, "Shutdown risk ebbs as Senate turns to House-passed funding bill", "Roll Call", "10/12/2026 (d’après l’adresse)",
        "https://rollcall.com/2026/12/10/shutdown-risk-ebbs-as-senate-turns-to-house-passed-funding-bill", "secondaire"),
    src(8, "Senate Fails to Advance Megabill After House Passes Own Stopgap", "Bloomberg Government", "09/12/2026",
        "https://news.bgov.com/bloomberg-government-news/senate-fails-to-advance-megabill-after-house-passes-own-stopgap", "secondaire"),
    src(9, "House passes stopgap spending bill to avert government shutdown", "Government Executive", "09/12/2026 (d’après l’adresse)",
        "https://www.govexec.com/management/2026/12/house-passes-stopgap-spending-bill-avert-government-shutdown/417676/", "secondaire"),
    src(10, "US Senate summons Nvidia’s Huang, Lutnick to testify", "Al Jazeera", "13/11/2026 (d’après l’adresse)",
        "https://www.aljazeera.com/economy/2026/11/13/nvidias-huang-lutnick-summoned-to-testify-to-us-senate", "secondaire"),
    src(11, "Kennedy says Lutnick backed out of public Nvidia testimony, raising prospect of subpoena", "Fox News", "date non lue",
        "https://foxnews.com/politics/lutnick-testify-nvidia-scandal-senate-gop-subpoena-threat", "secondaire"),
    src(12, "Jensen Huang Brings Bipartisan Unity and National Security Concerns to Capitol Hill", "The Daily Signal", "03/12/2026 (d’après l’adresse)",
        "https://dailysignal.com/2026/12/03/jensen-huang-brings-bipartisan-unity-and-national-security-concerns-to-capitol-hill/", "secondaire"),
    src(13, "Brent Nears $104 on Hopes Over US-Iran Talks", "Trading Economics", "25/09/2026 (d’après la recherche)",
        "https://tradingeconomics.com/commodity/brent-crude-oil/news/587006", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(14, "Anthropic signs $45B compute deal with Britain’s Nscale", "The Next Web", "août 2026 (date non lue)",
        "https://thenextweb.com/news/anthropic-nscale-45b-compute-deal-london-ipo", "secondaire"),
    src(15, "Nvidia in talks to guarantee debt for Nscale’s Anthropic data centre", "The Next Web", "octobre 2026 (date non lue)",
        "https://thenextweb.com/news/nvidia-nscale-anthropic-data-centre-debt-guarantee", "secondaire"),
    src(16, "Nscale : 3,5 Md$ de financement pré-introduction (Nvidia, Third Point)", "The Next Web", "04/09/2026",
        "https://thenextweb.com/news/nscale-3-5-billion-pre-ipo-financing-nvidia-third-point-103bn-contracts-narvik-norway-new-york-listing", "secondaire", reconstructed=True),
    src(17, "Nvidia weighs playing the cosigner for Nscale’s AI data center in West Virginia", "TechCrunch", "30/10/2026 (d’après l’adresse)",
        "https://techcrunch.com/2026/10/30/nvidia-weighs-playing-the-cosigner-for-nscales-ai-data-center-in-west-virginia", "secondaire", reconstructed=True),
    src(18, "Anthropic, OpenAI Keep Expanding the AI Data Center Map — and the Financing Gets Harder", "Data Center Frontier", "date non lue",
        "https://www.datacenterfrontier.com/machine-learning/news/55407627/anthropic-openai-keep-expanding-the-ai-data-center-map-and-the-financing-gets-harder", "secondaire"),
    src(19, "Datmos merges with TrueHorizon AI, targets $100M revenue in five years", "Dealroom", "décembre 2026 (date non lue)",
        "https://dealroom.co/news/179436-datmos-merges-with-truehorizon-ai-targets-100m-revenue-in-five-years/", "secondaire", reconstructed=True),
    src(20, "Poetic Acquires Aneta, Builder of a State-of-the-Art Harness for Multiday Deep Research", "Webull", "date non lue",
        "https://www.webull.com/news/16036829673432064", "secondaire"),
    src(21, "Anthropic continues compute-gobbling streak in $45 billion deal with Nscale", "TechCrunch", "26/08/2026 (d’après l’adresse)",
        "https://techcrunch.com/2026/08/26/anthropic-continues-compute-gobbling-streak-in-45-billion-deal-with-nscale", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 12 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les clôtures du 11/12, le résultat du vote du Sénat, "
             "les rendements, le dollar et le Brent de décembre n’ont pas été retrouvés ; les dates de banques centrales ne reposent que sur un calendrier privé ; "
             "le décompte du 9/12 au Sénat est donné 45-50 ou 50-45 selon les sources ; la pause de Nscale évoquée le 11/12 n’a pas été revérifiée ; "
             "la définition de la page 9 est générale. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
