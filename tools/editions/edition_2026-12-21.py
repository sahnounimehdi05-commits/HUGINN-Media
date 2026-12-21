"""HUGINN Daily Brief — édition n° 029, lundi 21 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-21.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Lundi 21 décembre 2026"
ED = "Édition n° 029"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "029")

HEADLINE = ("Anthropic entre au Nasdaq-100 : JPMorgan chiffre les achats indiciels à 19 Md$ ; le Sénat vote des limites aux exportations de puces")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Lundi, avant l’ouverture européenne : dernières clôtures du vendredi 18/12/2026 et contrats à terme de dimanche soir",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Anthropic rejoint lundi le Nasdaq-100, après un bond d’environ 13 % vendredi vers 155 $ ; JPMorgan chiffre les achats des fonds indiciels à 19 Md$, "
         "quand une autre analyse les juge près de moitié moindres. Dans la nuit de samedi à dimanche, le Sénat américain a adopté à l’unanimité des textes limitant "
         "les exportations de puces d’IA ; la Chambre doit voter lundi."),
    chart=dict(
        title="Variation des indices américains, séance du 18/12/2026 (%)",
        note=("Clôtures du vendredi 18/12 : Nasdaq Composite +1,92 %, S&amp;P 500 +1,46 %, Dow Jones +1,23 %, Russell 2000 environ +0,7 %. "
              "Chiffres d’extraits de dépêches (AP et agrégateurs) ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Nasdaq", 1.92, RED), ("S&P 500", 1.46, RED), ("Dow Jones", 1.23, RED), ("Russell 2000", 0.7, RED)],
        xmin=0, xmax=2, step=1, decimals=2, signed=False),
    big=dict(value="19 Md$",
             label="Achats des fonds indiciels attendus par JPMorgan pour l’entrée d’Anthropic au Nasdaq-100, lundi 21/12",
             note="Estimation de courtier ; l’édition n° 028 retenait 12,7 Md$ et une autre analyse parle d’un montant inférieur de moitié."),
    stories=[
        ("Anthropic : jour d’entrée à l’indice",
         "Cours près de 155 $ et capitalisation voisine de 2 000 Md$ après +12,78 % vendredi ; HUGINN signale un conflit d’intérêts."),
        ("Puces : le Sénat, puis la Chambre",
         "Contrôles à l’exportation adoptés dimanche à l’unanimité ; vote de la Chambre lundi, majorité des deux tiers requise."),
        ("Tokyo et Washington : taux en hausse",
         "Banque du Japon à 1,50 % depuis lundi ; Fed à 4,00–4,25 % ; PCE américain mercredi à 14 h 30 (Paris)."),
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
items += item(1, "Wall Street : trois séances de hausse", "Marchés", "confirmé",
              "Clôtures du vendredi 18/12 : S&amp;P 500 7 301,33 (+1,46 %), Dow 49 574,63 (+1,23 %), Nasdaq 24 888,18 (+1,92 %) ; sur la semaine, S&amp;P 500 +3,33 % depuis 7 066,17. Le VIX a reculé de 14,67 % à 17,39. Sources concordantes. " + ref(1, 2))
items += item(2, "Anthropic entre aujourd’hui au Nasdaq-100", "Technologie", "probable",
              "Le titre a gagné environ 13 % vendredi (+12,78 % selon un relevé), vers 155 $, pour une capitalisation proche de 2 000 Md$. <b>Conflit d’intérêts : voir page 7.</b> " + ref(3, 21))
items += item(3, "Combien d’achats indiciels ?", "Marchés", "spéculatif",
              "JPMorgan estime désormais environ 19 Md$ (contre 12,7 Md$ dans l’édition n° 028) ; une analyse avance que les achats forcés pourraient être près de moitié moindres, le flottant étant faible. Ni Nasdaq ni Anthropic n’ont publié de total. " + ref(21, 22, 23))
items += item(4, "Puces d’IA : le Sénat adopte, la Chambre vote", "Géopolitique", "probable",
              "Le Sénat a adopté à l’unanimité, dans la nuit de samedi à dimanche, des textes limitant les ventes de puces avancées à la Chine, après une affaire touchant Nvidia ; la Chambre vote lundi 21, à la majorité des deux tiers. " + ref(15, 16, 17))
items += item(5, "Japon : 1,50 % depuis aujourd’hui", "Économie", "probable",
              "Hausse de 25 points de base décidée le 18/12 par 7 voix contre 2, effective le 21 ; M. Ueda n’a pas donné de calendrier. Les sources divergent sur la réaction du yen (autour de 161 pour un dollar). " + ref(8, 9, 10))
items += item(6, "PCE américain : mercredi", "Économie", "probable",
              "L’indicateur d’inflation de novembre sort le 23/12 à 8 h 30 à New York (14 h 30 à Paris) ; les prévisions sont dispersées. Premier chiffre depuis la hausse de la Fed du 9/12, à 4,00–4,25 %. " + ref(11, 12, 13))
items += item(7, "Pétrole : dernier niveau jeudi", "Géopolitique", "spéculatif",
              "Brent à 89,66 $ au règlement du 17/12 (+3 à 4 %) après au moins huit pétroliers touchés en 24 heures ; rien de daté du 19 ou du 20/12 n’a été retrouvé. " + ref(20))
items += item(8, "Bitcoin : rebond fragile", "Marchés", "probable",
              "Autour de 46 300 $ le 20/12, loin du plus bas de l’année (environ 40 900 $, le 5/12 selon les extraits) ; sorties nettes d’environ 1,06 Md$ des fonds cotés bitcoin américains du 10 au 16/12. " + ref(6))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le lundi 21/12 à 7 h (Paris) : toutes les valeurs sont des clôtures du vendredi 18/12, sauf mention contraire. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant une semaine écourtée par Noël", "title"),
              Spacer(0, 2),
              P("Lundi 21 décembre : Anthropic entre au Nasdaq-100 pendant que le Congrès américain tranche sur les exportations de puces.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 301,33", "+1,46 %", "Clôture vendredi 18/12 ; semaine +3,33 % " + ref(1, 2)],
    ["Nasdaq Composite", "24 888,18", "+1,92 %", "Clôture vendredi 18/12 " + ref(1, 2)],
    ["Dow Jones", "49 574,63", "+1,23 %", "Clôture vendredi 18/12 " + ref(1, 2)],
    ["Russell 2000", "2 687,17", "≈ +0,7 %", "Clôture vendredi 18/12 " + ref(2)],
    ["VIX", "17,39", "−14,67 %", "Clôture vendredi 18/12 " + ref(2)],
    ["Anthropic (ANT)", "≈ 155 $", "+12,78 %", "Clôture vendredi 18/12 ; niveau arrondi " + ref(3, 21)],
    ["Brent", "89,66 $", "+3 à 4 %", "Règlement jeudi 17/12, dernier connu " + ref(20)],
    ["Or", "3 683,30 $", "+0,8 % (déc.)", "Mercredi 16/12, dernier relevé lu " + ref(7)],
    ["Bitcoin", "≈ 46 300 $", "—", "Dimanche 20/12, instantané " + ref(6)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Contrats à terme : un dimanche sans direction", "sub"),
    P("Dimanche soir, les contrats à terme sur le S&amp;P 500 et le Nasdaq-100 évoluaient de façon contradictoire selon les relevés : de légèrement négatifs (Nasdaq-100 environ −0,15 %) à légèrement positifs (S&amp;P 500 +0,1 %, Nasdaq-100 +0,2 %). Les horaires de relevé diffèrent ; seule la séance de lundi tranchera. " + ref(4, 5) + " " + conf("spéculatif")),
    P("Une série haussière sur fond d’options", "sub"),
    P("Les trois indices ont aligné trois séances de hausse, leur meilleure série depuis avril 2025, selon un récapitulatif, au moment de l’échéance trimestrielle des options et contrats à terme. Cette échéance tire les cours par les couvertures des teneurs de marché ; elle ne dit rien de l’économie. " + ref(2) + " " + conf("probable")),
    P("Le bitcoin à l’écart de la hausse des actions", "sub"),
    P("Le bitcoin cote autour de 46 300 $ alors que les actions de croissance s’envolent : un écart qu’un seul relevé ne permet pas d’expliquer. Les extraits décrivent le rebond depuis le plus bas du 5/12 comme un retour de vendeurs à découvert plutôt qu’un changement de tendance ; cette lecture n’est pas vérifiée. " + ref(6) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Wall Street termine la semaine à +3,3 %, l’IA domine la séance d’entrée à l’indice", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : vendredi 18 décembre ; ouverture américaine lundi 21 à 15 h 30 (Paris).", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. Brent, or et bitcoin sont plus anciens que les indices.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une hausse de trois séances terminée par une échéance d’options record puis suivie d’un événement d’indice <b>dit moins l’appétit des investisseurs que la mécanique du calendrier : les prochains jours, écourtés par Noël, offrent des volumes fins qui amplifient chaque mouvement.</b> "
                       "Objection : la hausse a bien précédé l’échéance, sur trois jours. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["09/12", "Fed : hausse de 25 pb, 4,00–4,25 %, vote 12-0", "Plusieurs sources " + ref(11)],
    ["18/12", "Banque du Japon : 1,50 %, vote 7-2", "Plusieurs sources " + ref(8, 9)],
    ["21/12", "Taux japonais effectif", "Source unique " + ref(9)],
    ["23/12", "PCE de novembre, 14 h 30 Paris", "Plusieurs sources " + ref(12, 13)],
], [40, 150, (FULLW - 16) / 2 - 190])

eco_cols = [
    P("Tokyo : le taux le plus haut depuis 1995", "sub"),
    P("La Banque du Japon a relevé son taux de 1,25 % à 1,50 % le 18 décembre, par 7 voix contre 2 ; le niveau n’avait pas été atteint depuis 1995 selon les extraits, et le relèvement s’applique depuis lundi. Le gouverneur Ueda a lié la faiblesse du yen à l’inflation mais n’a pas donné de calendrier ; un sondage Reuters cité par un site de marché voit 1,75 % d’ici fin mars 2027. Le dollar valait autour de 161 yens ; un relevé parle d’un yen en hausse, un autre d’un yen qui a rendu ses gains : le niveau exact reste incertain. " + ref(8, 9, 10) + " " + conf("probable")),
    P("États-Unis : la Fed a relevé, le PCE arrive", "sub"),
    P("La Fed a relevé sa fourchette de 25 points de base le 9 décembre, à 4,00–4,25 %, à l’unanimité des douze votants ; la médiane des projections place le taux à 4,6 % fin 2027, soit deux hausses de plus. Le PCE de novembre sort mercredi 23 ; une banque attend une inflation sous-jacente de 3,4 % sur un an en cas de petite surprise, d’autres sources 3,2 à 3,3 %. Les sources divergent aussi sur la prochaine réunion : 27 janvier pour l’une, 17 mars pour l’autre. " + ref(11, 13, 14) + " " + conf("probable")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte. Prochaine réunion de la Fed : sources contradictoires (27/01 ou 17/03/2027).", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Deux banques centrales qui montent, un indicateur d’inflation pour trancher", "title"),
              Spacer(0, 2),
              P("Le Japon a relevé son taux ; les États-Unis attendent le PCE, mercredi, en période de faible liquidité.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand la Banque du Japon monte à 1,50 % <b>et que la Fed vise 4,6 % fin 2027, l’écart de taux reste d’environ 2,75 points : le yen faible se finance moins cher qu’il ne se paie, et c’est Tokyo, non Washington, qui subit le coût de cet écart.</b> "
                       "Objection : l’écart cité vient d’un seul site de marché. "
                       + conf("probable") + " pour les décisions ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["17/12/2026", "Au moins huit pétroliers touchés en 24 h ; Brent à 89,66 $", ref(20)],
    ["20/12/2026", "Le Sénat adopte à l’unanimité des textes limitant les exportations de puces", ref(15, 16)],
    ["20/12/2026", "Des services européens retiendraient des renseignements sur l’Ukraine (WSJ)", ref(18)],
    ["21/12/2026", "Vote de la Chambre sur cinq textes (deux tiers requis)", ref(17)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Puces : le Congrès relance l’arme du contrôle", "sub"),
    P("Les dispositions sur les exportations de puces avancées vers la Chine, tirées d’une loi de défense bloquée à la Chambre (rejets des 10 et 15 décembre), ont été reprises en textes séparés adoptés à l’unanimité par le Sénat. Selon CNBC et l’AP, l’affaire touche Nvidia : des responsables américains jugent liée au renseignement chinois une dirigeante de Megaspeed, client de Nvidia récemment sanctionné ; Pékin conteste, et nous n’avons rien vérifié. Politico, cité en extrait, évoque une possible riposte chinoise. Le sort du vote de lundi est inconnu à l’heure de la rédaction. " + ref(15, 16, 17) + " " + conf("probable")),
    P("Ukraine : des renseignements retenus", "sub"),
    P("Selon le Wall Street Journal, repris par un média turc, des services européens retiennent des informations sur les frappes ukrainiennes envers Washington, par défiance envers ses pourparlers avec Moscou ; le même récit crédite leur coopération d’une trêve de fêtes et d’un échange de 3 404 prisonniers. L’émissaire Witkoff veut un nouveau cycle d’Abu Dhabi immédiat ; M. Poutine demande à Kyiv de « confirmer sa légitimité ». Rien de cela n’a été confirmé de première main. " + ref(18, 19) + " " + conf("spéculatif")),
    P("Golfe : pas de fait nouveau depuis jeudi", "sub"),
    P("Dernier relevé : Brent à 89,66 $ après des attaques de pétroliers, Goldman Sachs relevant sa prévision de décembre à 105 $ quand Rystad voit un excédent d’offre en 2027 ; un site cite 174 passages de navires en sept jours jusqu’au 16/12, environ 80 % sous le niveau d’avant-guerre. " + ref(20) + " " + conf("probable")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Le Sénat serre l’étau sur les puces, avant un vote de la Chambre lundi", "title"),
              Spacer(0, 2),
              P("Les États-Unis resserrent l’accès de la Chine aux puces d’IA, à un moment où les relations commerciales restent tendues.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Les récits de guerre et de renseignement sont des affirmations de parties.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Anthropic (ticker ANT) rejoint le Nasdaq-100 lundi 21 décembre, avant l’ouverture. Le titre a gagné environ 13 % vendredi, à un record proche de 155 $, pour une capitalisation voisine de 2 000 Md$ ; il aurait doublé en quatre semaines. " + ref(3, 21) + " " + conf("probable"))
tech1 += qa("2. Comment une société si récente y entre-t-elle ?",
            "Par la règle d’entrée rapide : une valeur nouvellement cotée dont la capitalisation se classe dans les quarante premières de l’indice y est ajoutée après quinze séances de cotation ; l’ajout ne retire pas forcément une autre valeur. " + ref(23, 24) + " " + conf("probable"))
tech1 += qa("3. Quel parcours depuis l’introduction ?",
            "Cotation le 18 ou 19 novembre 2026 à 83 $. La taille de l’opération diverge : 81,3 Md$ pour une source, environ 93,5 Md$ avec l’option de surallocation pour une autre. " + ref(23) + " " + conf("spéculatif"))
tech1 += qa("4. Combien les fonds indiciels achèteront-ils ?",
            "JPMorgan : environ 19 Md$ ; l’édition n° 028 citait 12,7 Md$ ; une analyse juge que les achats forcés pourraient être près de moitié moindres, car l’offre au public (825 millions d’actions, selon elle) ne pèse qu’une faible part des quelque 13,1 milliards d’actions. " + ref(22, 23) + " " + conf("spéculatif"))
tech1 += qa("5. Et les déblocages d’actions ?",
            "Une première tranche d’environ 303 millions d’actions a été libérée le 15/12 ; la suivante, du même ordre, le 5/01/2027, puis jusqu’à 353 millions les 19/01 et 2/02. Ce sont des plafonds, non des ventes ; la place des salariés dans ces tranches diverge selon les sources. " + ref(25) + " " + conf("probable"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Un indice donne un acheteur obligé le jour J ; le déblocage ajoute un vendeur possible dans les semaines qui suivent. Le prix dépend de l’équilibre entre les deux. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Anthropic au Nasdaq-100 : un jour d’achats forcés, des semaines d’offre", "title"), Spacer(0, 2),
              P("Entrée dans l’indice, estimations d’achats contradictoires, tranches de déblocage planifiées jusqu’en février.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un chiffre d’achats indiciels <b>n’a de sens que rapporté au flottant, c’est-à-dire à ce qui s’échange réellement : un titre à 2 000 Md$ dont l’offre au public n’est que de 6 à 8 % ne se comporte pas comme ses pairs.</b> "
                       "Objection : le calcul du flottant par l’indice n’a pas été lu dans la méthodologie. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action fait l’objet de cette page. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés et des mécanismes généraux. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Entrée au Nasdaq-100 le 21/12 ; cours vers 155 $ ; capitalisation voisine de 2 000 Md$ ; estimations d’achats de 19 Md$ (JPMorgan) à environ la moitié ; tranches de déblocage de 303 millions d’actions le 15/12 et le 5/01, puis jusqu’à 353 millions les 19/01 et 2/02. " + ref(22, 23, 25)),
    P("Le mécanisme", "sub"),
    P("Les fonds qui répliquent l’indice doivent détenir le titre à hauteur de son poids : ils achètent à l’entrée, quel que soit le prix. L’achat étant connu à l’avance, des arbitragistes ont pu acheter avant : une analyse cite « beaucoup de front-running » ; nous n’avons pas lu cette page. " + ref(22) + " " + conf("spéculatif")),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un courtier qui chiffre 19 Md$ nourrit le récit d’un soutien ; un analyste qui divise ce chiffre par deux met en garde les acheteurs tardifs ; les détenteurs libérés ont intérêt à une demande forte. Aucun acteur n’a été interrogé ici. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Cours vendredi 18/12", "≈ 155 $ (+12,78 %)", ref(3, 21)],
    ["Capitalisation", "≈ 2 000 Md$", ref(21)],
    ["Achats indiciels (JPM)", "≈ 19 Md$", ref(22)],
    ["Déblocage du 5/01/2027", "≤ 303 M d’actions", ref(25)],
], [96, (FULLW - 16) / 2 - 146, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : un ordre de grandeur", "sub"),
         P("<i>Calcul HUGINN : 19 Md$ représentent environ 1 % d’une capitalisation de 2 000 Md$. À 155 $, une tranche de 303 millions d’actions vaut environ 47 Md$, soit un peu plus de deux fois et demie les achats attendus. Les 353 millions du 19/01 et du 2/02 pèseraient environ 55 Md$ chacune. Un plafond n’est pas une vente ; il fixe pourtant l’ordre de grandeur de l’offre possible.</i>"),
         P("Trois scénarios pour lundi", "sub"),
         P("<b>A. Absorption</b> : la demande indicielle est absorbée sans heurt. " + conf("spéculatif")),
         P("<b>B. Vente sur la nouvelle</b> : le titre recule une fois l’achat forcé exécuté. " + conf("spéculatif")),
         P("<b>C. Poursuite</b> : le momentum prolonge la hausse jusqu’au 5 janvier. " + conf("spéculatif")),
         P("<i>À surveiller : l’ouverture de lundi, les volumes à la clôture, le déblocage du 5 janvier.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("L’entrée à l’indice face aux déblocages : acheteur forcé contre offre planifiée", "title"),
              Spacer(0, 2),
              P("Environ 19 milliards d’achats attendus pèsent peu face aux plafonds de déblocage, de l’ordre de 47 milliards d’actions à 155 $ pour la seule tranche du 5 janvier.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un achat indiciel est <b>un flux ponctuel, connu et déjà en partie dans le cours ; un déblocage est un stock qui reste suspendu au-dessus du titre.</b> "
                       "Objection : nous ignorons combien de ces actions seront vendues. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Une piste plausible mais à prouver : l’outil de traçabilité et de conformité pour les revendeurs de matériel informatique avancé, que le durcissement américain pourrait rendre nécessaire."),
    opp("Le besoin", "Si la Chambre adopte les textes, les distributeurs, intégrateurs et exportateurs de serveurs et de puces devront prouver la destination finale de leurs ventes. Le besoin est plausible ; il n’est pas démontré, aucune version finale du texte n’étant adoptée à cette heure. " + ref(15, 16, 17)),
    opp("Le client", "Distributeurs européens et asiatiques de serveurs, petits intégrateurs, courtiers en matériel : acteurs sans service juridique dédié, exposés à des sanctions pénales. Estimation non chiffrée."),
    opp("Concurrence", "Cabinets de conformité, éditeurs de logiciels de sanctions et de contrôle des exportations déjà établis ; la place d’un entrant tient à un produit simple, vendu à de petits acteurs. À vérifier : tarifs, délais de mise en œuvre."),
    opp("Risque", "Le texte peut échouer à la Chambre ou être modifié ; le besoin disparaîtrait avec lui. Le risque de dépendre d’une décision politique est élevé."),
    opp("Prochain test", "Après le vote, interroger dix revendeurs sur le coût de leur conformité actuelle et ce qu’ils paieraient ; moins de trois réponses positives : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Conformité à l’exportation de matériel d’IA : un besoin plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Un vote qui change la loi crée une demande ; encore faut-il que la loi change.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Une opportunité née d’un texte de loi <b>dépend d’abord du vote, puis de la manière dont la règle sera appliquée : le marché existe quand les premières amendes tombent, non quand le texte est annoncé.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>flottant</b> est la part du capital d’une société effectivement disponible à la négociation : on en retire les titres détenus de façon stable par les fondateurs, les salariés ou l’État, ou bloqués par un engagement de conservation (<i>lock-up</i>). "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Pour Anthropic, l’offre au public porterait sur 825 à 980 millions d’actions sur environ 13,1 milliards, soit 6 à 7,5 % du capital ; chaque tranche de déblocage augmente le flottant. C’est ce qui explique qu’une analyse juge les achats forcés plus faibles que ne le suggèrent les titres de presse. " + ref(23, 25)),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : une société vaut 100 Md$ et 10 % de ses actions sont libres. Un fonds qui veut en acheter pour 1 Md$ pèse sur un flottant de 10 Md$, soit 10 % de ce qui s’échange ; avec 50 % de flottant, la même demande n’en représente que 2 %."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas quel poids retient chaque fournisseur d’indice : certains pondèrent par la capitalisation totale, d’autres par le flottant ; ce point n’a pas été vérifié pour le Nasdaq-100."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni la liquidité d’un titre (volumes réellement échangés), ni la capitalisation (valeur de toutes les actions, libres ou non)."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le calendrier des déblocages et leur part du capital.", "bodyl"),
    P("– Le volume échangé rapporté au flottant.", "bodyl"),
    P("– La méthode de pondération de l’indice suivi.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le flottant : ce qui peut réellement s’échanger", "title"),
              Spacer(0, 2),
              P("Pourquoi une valeur de 2 000 milliards de dollars peut être plus fragile qu’elle n’en a l’air.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le flottant rappelle qu’une capitalisation est <b>un prix multiplié par toutes les actions, alors que le prix se forme sur une petite partie d’entre elles</b> : plus cette partie est étroite, plus un flux modeste le déplace. "
                       "Reste que la même étroitesse protège le cours tant que les vendeurs sont bloqués.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un chiffre d’achats forcés se lit avec le flottant : 12,7, 19 ou la moitié, l’écart est celui des hypothèses. " + ref(22, 23), "bodyl"),
    P("– Une loi qui se vote est une demande qui n’existe pas encore. " + ref(16, 17), "bodyl"),
    P("– Un week-end sans donnée sur le Golfe n’est pas un week-end sans risque. " + ref(20), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 21 : Anthropic entre au Nasdaq-100, vote de la Chambre sur les puces, taux japonais effectif ; mercredi 23 à 14 h 30 (Paris) : PCE de novembre et PIB du troisième trimestre ; jeudi 24 : séance écourtée ; vendredi 25 : Bourse fermée. " + ref(12, 13, 17)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("5 janvier 2027 : nouveau déblocage de 303 millions d’actions ; 19 janvier et 2 février : jusqu’à 353 millions chacun ; prochaine réunion de la Fed : 27 janvier ou 17 mars selon les sources. " + ref(13, 25)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une vente sur la nouvelle après l’entrée à l’indice. " + ref(22, 23) + " " + conf("spéculatif"), "bodyl"),
    P("– Un PCE plus fort que prévu qui relance les taux longs. " + ref(13, 14) + " " + conf("spéculatif"), "bodyl"),
    P("– Une riposte chinoise au durcissement sur les puces. " + ref(16) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Conformité à l’exportation de matériel d’IA : à prouver (page 8). " + conf("spéculatif"), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les achats indiciels contre l’offre libérée. " + ref(22, 25), "bodyl"),
    P("– Les contrôles à l’exportation comme levier politique. " + ref(15, 17), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Séance calme", "Demande indicielle absorbée, volumes réduits avant Noël",
     "Indices stables, titres d’IA sans choc"],
    ["B. Vente sur la nouvelle", "Entrée à l’indice déjà dans le cours, premières ventes de titres libérés",
     "Repli de la valeur, contagion aux introduits récents"],
    ["C. Choc extérieur", "PCE élevé, rejet ou riposte sur les puces, attaque dans le Golfe",
     "Taux longs ou Brent en hausse, pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un événement d’indice, un vote sur les puces, un indicateur d’inflation et un jeudi écourté.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché a retrouvé l’appétit pour l’IA, mais <b>la semaine testera moins la demande qu’il affiche que sa capacité à absorber l’offre qui arrive et le coût politique des puces.</b> "
               "La donnée à attendre est le PCE du 23 décembre. "
               "Objection : plusieurs chiffres reposent sur des sources secondaires. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Friday 12/18/2026", "Chron.com (AP)", "18/12/2026",
        "https://www.chron.com/business/article/how-major-us-stock-indexes-fared-friday-12-18-2026-22588292.php", "secondaire"),
    src(2, "Stocks close higher a third day: Nasdaq up 1.9%, S&P 500 gains 3.3% on the week", "The Company Chronicle", "18/12/2026",
        "https://thecompanychronicle.com/story/stocks-close-nasdaq-up-1-9-percent-sp500-3-3-percent-week-micron-falls-6-2-percent-december-18-2026", "secondaire"),
    src(3, "US Close 18 Dec 2026: S&P 500 +1.46%, ANT +12.78%", "Swingfolio", "18/12/2026",
        "https://swingfolio.com/daily/us/2026-12-18/afternoon", "secondaire"),
    src(4, "Stock futures tick higher after Wall Street posts winning week: Live updates", "CNBC", "20/12/2026",
        "https://www.cnbc.com/2026/12/20/stock-market-today-live-updates.html", "secondaire"),
    src(5, "Wall Street Heads Into PCE Week After Tech Rally — ANT, META, GOOGL, AMZN Stocks In Focus", "Stocktwits", "20/12/2026 (d’après l’adresse)",
        "https://stocktwits.com/news-articles/markets/equity/dow-futures-slip-s-and-p-500-nasdaq-futures-climb-overnight-after-winning-week-on-wall-street-ant-meta-googl-amzn-stocks-in-focus/cNdfvjtRadu", "secondaire"),
    src(6, "Bitcoin Price Today, December 20, 2026: BTC Trades at $46,379", "The Sunday Guardian", "20/12/2026",
        "https://sundayguardianlive.com/business/bitcoin-price-today-december-20-2026-btc-trades-at-46379-4285-lakh-check-latest-bitcoin-price-in-usd-and-inr-market-trends-price-snapshot-more-338693/", "secondaire"),
    src(7, "Gold Price in December 2026 So Far: $3,683 (+0.8%)", "MarketsGrid", "décembre 2026 (relevé du 16/12)",
        "https://marketsgrid.com/market-report/december-2026", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(8, "BOJ Hiked to 1.50% as Expected, But Ueda Stays Mum on Further Tightening", "Babypips", "18/12/2026 (d’après l’adresse)",
        "https://www.babypips.com/news/headline-boj-hiked-150-ueda-mum-future-tightening-2026-12-18", "secondaire"),
    src(9, "Bank of Japan raises rates to 31-year high, signals more hikes as yen risks mount", "SRN News", "décembre 2026 (date non lue)",
        "https://srnnews.com/bank-of-japan-to-raise-rates-to-31-year-high-signal-more-hikes/", "secondaire"),
    src(10, "Japanese Yen Rallies as BoJ Lifts Interest Rates to 31-Year High of 1.50%", "FinScans", "21/12/2026 (d’après l’adresse)",
        "https://finscans.com/news/2026/12/21/japanese-yen-rallies-as-boj-lifts-interest-rates-to-31-year", "secondaire"),
    src(11, "Fed Raises Rates to 4.00%–4.25%, Signals Two 2027 Hikes", "Raisin", "décembre 2026 (date non lue)",
        "https://www.raisin.com/en-us/news/fed-december-2026-rate-decision-2027-dot-plot-savings/", "secondaire"),
    src(12, "What to Look Out for in Economic Data This Week (December 21-25)", "Kiplinger", "21/12/2026 (d’après le titre)",
        "https://www.kiplinger.com/investing/economy/this-weeks-economic-calendar", "secondaire"),
    src(13, "US November PCE Report Due Wednesday as Core Inflation Forecasts Diverge", "FxBrokerTrust", "décembre 2026 (date non lue)",
        "https://www.fxbrokertrust.com/insights/us-november-pce-report-due-wednesday-as-core-inflation-forecasts-diverge", "secondaire"),
    src(14, "Weekly Outlook: PCE and GDP data to guide the Fed’s January rate hike decision", "Futunn", "décembre 2026 (date non lue)",
        "https://news.futunn.com/en/post/1007872633/weekly-outlook-pce-and-gdp-data-to-guide-the-fed", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(15, "US Senate passes chip export controls amid Nvidia scandal", "Al Jazeera", "21/12/2026 (d’après l’adresse)",
        "https://www.aljazeera.com/news/2026/12/21/us-senate-passes-chip-export-controls-amid-nvidia-scandal", "secondaire"),
    src(16, "Senate approves AI chip export control bills amid Nvidia scandal, sends to House", "CNBC", "20/12/2026",
        "https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html", "secondaire"),
    src(17, "House Votes Dec. 21 on Five AI Chip Export Control Bills", "Chip Dispatch", "décembre 2026 (date non lue)",
        "https://chipdispatch.com/articles/house-votes-on-five-ai-chip-export-control-bills", "secondaire"),
    src(18, "Europe’s spy agencies hold back Ukraine intel from US over Russia talks: Report", "Türkiye Today", "20/12/2026 (date de l’extrait)",
        "https://www.turkiyetoday.com/region/europes-spy-agencies-hold-back-ukraine-intel-from-us-over-russia-talks-report-3234909", "secondaire"),
    src(19, "US eyes immediate follow-up Russia-Ukraine peace talks", "Anadolu Agency", "décembre 2026 (date non lue)",
        "https://aa.com.tr/en/russia-ukraine-war/us-eyes-immediate-follow-up-russia-ukraine-peace-talks/4161228", "secondaire"),
    src(20, "Brent Crude Oil Price Today: Brent Crude Nears $88 After Fresh Tanker Attacks In The Strait Of Hormuz…", "The Sunday Guardian", "17/12/2026",
        "https://sundayguardianlive.com/world/brent-crude-oil-price-today-17-december-2026-brent-crude-nears-88-after-fresh-tanker-attacks-in-the-strait-of-hormuz-will-prices-cross-100-per-barrel-check-goldman-sachs-latest-forecast-337370/", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(21, "Anthropic joins Nasdaq-100 after doubling in 4 weeks, now above the median target", "InvestingLive", "décembre 2026 (date non lue)",
        "https://investinglive.com/stocks/anthropic-joins-nasdaq-100-after-doubling-in-4-weeks-now-above-the-median-target/", "secondaire"),
    src(22, "JPMorgan Sees $19 Billion of Index Buying as Anthropic Stock Joins the Nasdaq-100 Monday", "24/7 Wall St.", "20/12/2026",
        "https://247wallst.com/investing/2026/12/20/jpmorgan-sees-19-billion-of-index-buying-as-anthropic-stock-joins-the-nasdaq-100-monday/", "secondaire"),
    src(23, "Anthropic Joins the Nasdaq-100 After a Record $93.5 Billion IPO, But the Forced Buying May Be Half What Headlines Suggest", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/anthropic-joins-nasdaq-100-record-154935727.html", "secondaire"),
    src(24, "Will Anthropic Join the Nasdaq-100? The Fast Entry Rule", "Leverage Shares", "décembre 2026 (date non lue)",
        "https://leverageshares.com/us/insights/anthropic-nasdaq-100/", "secondaire"),
    src(25, "Anthropic’s IPO lockup schedule sets share release dates through February 2027", "Crypto Briefing", "décembre 2026 (date non lue)",
        "https://cryptobriefing.com/anthropic-ipo-lockup-expiration-dates/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 21 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; l’annonce de Nasdaq, le prospectus d’Anthropic, les textes votés au Sénat, les communiqués de la Fed et de la Banque du Japon n’ont pas été lus ; "
             "les estimations d’achats indiciels (19 Md$, moitié moindre, 12,7 Md$ dans l’édition n° 028) divergent, ainsi que la taille de l’introduction, la réaction du yen et la date de la prochaine réunion de la Fed ; "
             "aucun fait daté du 19 ou du 20 décembre n’a été retrouvé pour le Golfe ; l’issue du vote de la Chambre est inconnue ; la définition de la page 9 est générale. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
