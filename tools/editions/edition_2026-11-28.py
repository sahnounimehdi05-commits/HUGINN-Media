"""HUGINN Daily Brief — édition n° 006, samedi 28 novembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-11-28.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 28 novembre 2026"
ED = "Édition n° 006"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "006")

HEADLINE = ("Wall Street signe sa meilleure semaine depuis avril 2025, mais les marchés de taux "
            "attendent toujours une hausse de la Fed le 9 décembre")

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées le 28/11/2026 (heure de Paris) · publication différée le 29/11",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Les actions américaines gagnent 5,6 % en quatre séances, tirées vendredi par les valeurs de la mémoire. "
         "Dans le même temps, le taux à 10 ans remonte à 4,94 %, le bitcoin repasse sous 60 000 $ et une obligation "
         "CoreWeave rend encore près de 18 % : le rebond est celui des actions, pas encore celui du crédit "
         "ni de la politique monétaire."),
    chart=dict(
        title="Variation sur la semaine du 23 au 27 novembre 2026",
        note=("Rouge : indices américains · gris : indices européens · gris clair : or, Brent, bitcoin. "
              "Wall Street : quatre séances (fermée jeudi). Bitcoin : calcul HUGINN entre les clôtures du 20 et du 27/11 "
              "(Investing.com). Pas de photographie."),
        bars=[("Nasdaq Composite", 6.7, RED), ("S&P 500", 5.6, RED), ("Dow Jones", 5.5, RED),
              ("FTSE 100 (Londres)", 3.4, GREY), ("Or (once)", 3.2, MID), ("Brent (janvier)", 3.1, MID),
              ("IBEX 35 (Madrid)", 2.7, GREY), ("DAX (Francfort)", 2.6, GREY), ("Bitcoin", 1.7, MID)],
        xmax=7, step=1),
    big=dict(value="99 %",
             label="Probabilité d’une hausse des taux de la Fed le 9 décembre, selon les prix de marché",
             note=("Calcul de marché relayé par investingLive le 27/11 ; 70 points de base de hausses cumulées "
                   "sont anticipés d’ici fin 2027. Ce n’est ni une prévision de HUGINN ni un sondage.")),
    stories=[
        ("La meilleure semaine depuis avril 2025",
         "S&P 500 +5,6 %, Nasdaq +6,7 % ; vendredi, SanDisk +16 % et Micron +7,6 % après une démonstration "
         "Kioxia-Nvidia."),
        ("SAP : au moins 10 000 postes",
         "Selon Bloomberg, 9 à 10 % des effectifs seraient concernés ; le groupe affirme qu’aucune décision "
         "n’est prise."),
        ("Un banquier aux Finances à Brasília",
         "Lula choisit le président de Bradesco ; le réal reprend près de 4 % en une séance."),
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
items += item(1, "Wall Street finit novembre sur sa meilleure semaine depuis avril 2025", "Marchés", "probable",
              "Vendredi, en séance écourtée (fin à 19 h, heure de Paris), le S&P 500 gagne 1,60 % à 7 297,49 points et "
              "le Nasdaq 2,31 % ; sur quatre séances, +5,6 % et +6,7 %. " + ref(1, 2) + " L’Europe suit : DAX +0,9 %, "
              "FTSE 100 +0,8 %, IBEX 35 +1,7 %. " + ref(3) + " <i>Une demi-séance de fin de mois, à faibles volumes : "
              "le signal est réel mais fragile.</i>")
items += item(2, "Taux : le 10 ans américain remonte à 4,94 %, la Fed reste attendue en hausse", "Marchés", "probable",
              "Le rendement à 10 ans gagne 9 points de base vendredi, après un plus bas de deux mois à 4,80 % mercredi. "
              + ref(5, 11) + " Les prix de marché donnent 99 % de chances d’une hausse de la Fed le 9 décembre, 95 % "
              "pour la BCE et la Banque d’Angleterre, 74 % pour la Banque du Japon. " + ref(9))
items += item(3, "Or et pétrole rebondissent sur la semaine ; le bitcoin décroche", "Marchés", "probable",
              "L’once d’or clôture à 3 652 $ (+2,4 % vendredi, +3,2 % sur la semaine), encore 32 % sous son record de "
              "janvier. " + ref(6) + " Le Brent de janvier finit à 95,44 $ (+3,1 % sur la semaine). " + ref(7) +
              " Le bitcoin, lui, clôture vendredi sous 60 000 $ et recule encore samedi, vers 59 200 $. " + ref(8))
items += item(4, "France : l’inflation retombe à 2,9 %, sous les attentes", "Économie", "confirmé",
              "Selon l’estimation provisoire de l’Insee, les prix augmentent de 2,9 % sur un an en novembre, après "
              "3,4 % en octobre, et reculent de 0,7 % sur un mois. " + ref(12) + " Le consensus attendait 3,2 % ; "
              "l’énergie ralentit de 24,1 % à 19,2 % sur un an. " + ref(13))
items += item(5, "Tokyo : inflation sous-jacente à 2,9 %, plus haut depuis seize mois", "Économie", "probable",
              "L’indice hors produits frais accélère de 2,6 % à 2,9 % (3,0 % attendu) ; hors produits frais et énergie, "
              "il ne monte qu’à 2,5 %. " + ref(14) + " Une hausse du taux directeur à 1,5 % reste attendue les 17 "
              "et 18 décembre. " + ref(15) + " <i>C’est l’énergie, plus que la demande, qui pousse les prix.</i>")
items += item(6, "Iran : un navire forcé à l’arrêt, Téhéran promet de briser le blocus", "Géopolitique", "probable",
              "Le commandement central américain dit avoir désemparé jeudi un vraquier battant pavillon des Palaos "
              "parti de Bandar Abbas ; six navires ont été immobilisés et 158 détournés depuis la mi-juillet. "
              + ref(19) + " Le chef de la marine des Gardiens de la révolution juge « imminente » l’heure de briser "
              "le blocus. " + ref(20))
items += item(7, "SAP envisagerait au moins 10 000 suppressions de postes", "Technologie", "probable",
              "Selon Bloomberg, relayé, chaque département doit identifier des réductions, surtout dans le produit, "
              "l’ingénierie et la vente, soit 9 à 10 % d’effectifs supérieurs à 110 000. " + ref(28) +
              " SAP affirme qu’aucune décision n’a été prise. " + ref(29))
items += item(8, "Brésil : Lula confie les Finances au président de Bradesco", "Économie", "probable",
              "Luiz Carlos Trabuco Cappi prendra le ministère en janvier ; le dollar recule de près de 4 % face au réal, "
              "à 5,48, et l’ETF brésilien EWZ gagne 13 % avant l’ouverture. " + ref(17) + " <i>Le marché paie une "
              "promesse de discipline budgétaire, pas encore un budget.</i>")

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction ; elle paraît en différé, le dimanche 29 novembre, les données restant "
          "celles connues le samedi 28. La plupart des sources sont secondaires et plusieurs viennent d’un même média "
          "de marché (investingLive), ce qui limite les recoupements : les écarts entre sources sont signalés. "
          "Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la semaine", "title"),
              Spacer(0, 2),
              P("Wall Street rouvrait vendredi pour une demi-séance après Thanksgiving ; les marchés sont fermés samedi. "
                "Les chiffres sont ceux des clôtures du vendredi 27 novembre, sauf mention.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 297,49", "+1,60 % (sem. +5,6 %)", "Clôture 27/11, séance écourtée " + ref(2, 1)],
    ["Nasdaq Composite", "24 129,50", "+2,31 % (sem. +6,7 %)", "Clôture 27/11 " + ref(2, 1)],
    ["Dow Jones", "50 774,94", "+1,18 % (sem. +5,5 %)", "Clôture 27/11 " + ref(2, 1)],
    ["DAX", "25 441,24", "+0,9 % (sem. +2,6 %)", "Clôture 27/11 " + ref(3)],
    ["FTSE 100", "10 698,81", "+0,8 % (sem. +3,4 %)", "Clôture 27/11 " + ref(3)],
    ["Euro Stoxx 50", "6 091,65", "+1,28 %", "Fin de séance 27/11, contrat de différence " + ref(4)],
    ["CAC 40", "non relevé", "+0,58 %", "Contrat de différence, 27/11 ; clôture officielle non lue " + ref(4)],
    ["Rendement du Trésor 10 ans", "4,94 %", "+9 pb", "Clôture 27/11 " + ref(5)],
    ["Rendement du Trésor 2 ans", "4,72 %", "non relevée", "Clôture 27/11 " + ref(5)],
    ["USD/JPY", "≈ 159,50", "en hausse", "Séance du 27/11, en cours " + ref(11)],
    ["Or (once, comptant)", "3 652,33 $", "+2,41 % (sem. +3,2 %)", "Clôture 27/11 " + ref(6)],
    ["Brent (janvier)", "95,44 $", "−1,17 % (sem. +3,1 %)", "Règlement 27/11 " + ref(7)],
    ["WTI (janvier)", "83,08 $", "non relevée", "Règlement 27/11 " + ref(7)],
    ["Bitcoin", "59 242", "−1,11 %", "Fin de journée 28/11 (marché continu) " + ref(8)],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Une reprise menée par la mémoire", "sub"),
    P("La séance de vendredi a été celle des valeurs que novembre avait le plus punies. Micron gagne 8,7 %, Dell "
      "6,7 %, AMD 4,6 %, Broadcom 3,8 %, Amazon 4,0 % et Meta 3,1 %, quand Nvidia ne progresse que de 0,9 %. "
      + ref(1) + " SanDisk clôture à 85,36 $ (+15,96 %), mais reste environ 41 % sous son niveau du 30 octobre. "
      + ref(25) + " L’indice « Fear &amp; Greed » était tombé à 9 en début de semaine. " + ref(1)),
    P("Deux sources, deux chiffres", "sub"),
    P("investingLive donne +1,39 % pour le S&P 500 et +8,7 % pour Micron ; d’autres relais publient +1,60 % et "
      "+7,60 %. Nous retenons la clôture la plus répétée ; la hausse hebdomadaire de 5,6 % est commune. "
      + ref(1, 2, 25)),
    P("L’Europe garde le cap", "sub"),
    P("La hausse européenne est portée par l’IA et les banques : ASML, Infineon et Nokia gagnent plus de 3,5 %, "
      "Santander et UniCredit plus de 4 %. Les inflations française et espagnole, plus faibles que prévu, ont "
      "réduit les paris sur de nouvelles hausses de la BCE l’an prochain, après celle attendue en décembre, et la "
      "baisse des rendements souverains a soutenu les banques. " + ref(4)),
    P("Les taux ne suivent pas", "sub"),
    P("Le rendement à 10 ans remonte à 4,94 % et la courbe reste pentue, jusqu’à 5,33 % sur 30 ans. " + ref(5) +
      " <i>Des actions qui montent avec des taux longs qui montent : la combinaison n’est tenable que si la "
      "croissance suit. C’est ce que testeront l’ISM mardi et l’emploi vendredi.</i>"),
    P("Or, pétrole, bitcoin : trois chemins", "sub"),
    P("L’or retrouve 3 652 $ après un plus bas de quinze mois mercredi, mais perd encore 16,4 % depuis janvier. "
      + ref(6) + " Le Brent signe sa première semaine de hausse de novembre sur les attaques de pétroliers dans "
      "le détroit d’Ormuz et contre des installations saoudiennes ; le WTI, lui, perd 0,9 % sur la semaine. "
      + ref(22) + " Le bitcoin n’a pas profité du rebond : sous 60 000 $ vendredi soir, il glisse encore samedi. "
      + ref(8)),
    P("Le crédit de l’IA, toujours cher", "sub"),
    P("Samedi matin, l’obligation CoreWeave 9,25 % échéance 2030 cote 78,03 à l’achat, soit 17,98 % de rendement. "
      + ref(31) + " La société prévoit 37 à 39 Md$ d’investissements en 2026 ; son action reste plus de 77 % "
      "sous son record. " + ref(30) + " <i>Le crédit n’a pas participé à la fête du vendredi.</i>"),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Les actions votent pour la reprise, les taux et le crédit s’abstiennent", "title"), Spacer(0, 2),
              P("Séance du vendredi 27 novembre ; marchés fermés samedi. Les chiffres de clôture sont de sources "
                "secondaires ; les écarts entre elles sont signalés.", "dek"), Spacer(0, 5), mk_table,
              P("Sources : voir numéros. Les niveaux « non relevés » n’ont pas été trouvés dans une source lue ; "
                "rien n’a été estimé.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le rebond de la semaine a les caractéristiques d’un rachat de positions vendeuses : il "
                       "arrive après un indice de peur à 9, sur une demi-séance, et porte d’abord sur les titres les "
                       "plus punis. <b>Le vrai signal viendra du crédit : tant que les obligations des opérateurs de "
                       "calcul ne remontent pas, les actions avancent seules.</b> Objection : un rebond de cette ampleur marque parfois un vrai creux ; seule la suite le dira. " + conf("probable") + " pour le constat.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
cb = table([
    ["Banque centrale", "Réunion", "Prix de marché", "Cumul fin 2027"],
    ["Réserve fédérale", "9 déc.", "99 % de hausse", "+70 pb"],
    ["BCE", "déc.", "95 % de hausse", "+58 pb"],
    ["Banque d’Angleterre", "déc.", "95 % de hausse", "+83 pb"],
    ["Banque du Canada", "déc.", "81 % de hausse", "+110 pb"],
    ["Banque du Japon", "17–18 déc.", "74 % de hausse", "+61 pb"],
    ["BNS (Suisse)", "déc.", "65 % de statu quo", "+58 pb"],
    ["RBA (Australie)", "8 déc.", "100 % de statu quo", "−54 pb"],
], [70, 42, 70, (FULLW - 16) / 2 - 182])

eco_cols = [
    P("L’inflation reflue en France", "sub"),
    P("Selon l’Insee, les prix à la consommation augmenteraient de 2,9 % sur un an en novembre, après 3,4 % en "
      "octobre ; l’indice harmonisé, celui qui sert à la BCE, ralentirait de 3,7 % à 3,2 %. Prochaine publication, "
      "définitive : le 11 décembre. " + ref(12) + " L’énergie explique l’essentiel du repli (+19,2 % sur un an "
      "après +24,1 %), grâce aux produits pétroliers ; les services ralentissent aussi, de 2,6 % à 2,3 %. "
      + ref(13) + " Le même jour, investingLive signale une révision en baisse du PIB français du troisième "
      "trimestre et une inflation espagnole elle aussi en recul ; le chômage allemand de novembre a augmenté plus que "
      "prévu. " + ref(10) + " Les chiffres détaillés de ces trois publications n’ont pas été lus."),
    P("<i>Le reflux est réel mais mécanique : il suit le pétrole. Il ne règle pas la question de la BCE, qui "
      "regarde une zone euro dont l’inflation harmonisée atteignait 4,0 % en octobre, au-dessus de sa propre "
      "projection de 3,6 % pour le quatrième trimestre.</i> " + ref(18), "bodyi"),
    P("Tokyo : l’énergie fait le travail", "sub"),
    P("L’inflation hors produits frais de la capitale japonaise monte à 2,9 % (3,0 % attendu), l’indice global à "
      "2,8 % ; hors produits frais et énergie, elle n’atteint que 2,5 % (2,7 % attendu). " + ref(14) +
      " Pour Masato Koike (Sompo Institute Plus), une instabilité persistante sur l’IA et les puces pourrait faire "
      "renoncer la Banque du Japon à monter ses taux en décembre, même si ce n’est pas son scénario central. "
      + ref(15)),
    P("Un tour de vis presque partout", "sub"),
    P("Le tableau ci-dessous résume les anticipations publiées le 27 novembre. Elles décrivent un monde où la "
      "plupart des grandes banques centrales s’apprêtent à relever leurs taux en même temps, l’Australie faisant "
      "exception. " + ref(9)),
    cb,
    P("Source : investingLive, 27/11 [9]. Prix de marché, pas des prévisions ; voir le concept du jour, page 9.",
      "note"),
    P("États-Unis : un déficit qui pèsera sur le PIB", "sub"),
    P("Le déficit commercial de biens d’octobre se creuse à 149,5 Md$, contre 133,0 Md$ attendus et 135,9 Md$ le "
      "mois précédent ; les stocks des grossistes progressent de 0,9 %, ce qui compensera en partie l’effet sur "
      "le PIB. " + ref(16)),
    P("Brésil : le choix d’un banquier", "sub"),
    P("Lula nomme Luiz Carlos Trabuco Cappi, président du conseil de Bradesco, ministre des Finances à partir de "
      "janvier. Le dollar tombe à 5,48 réais, contre 5,95 en début de semaine et plus de 6 après la réélection "
      "d’octobre ; les taux de swap longs reculent de plus de 60 points de base. Les analystes chiffrent à plus de "
      "80 milliards de réais l’effort nécessaire pour dégager un excédent primaire, avec une dette publique proche de "
      "83 % du PIB, et une partie du Parti des travailleurs conteste la nomination. " + ref(17)),
    P("<i>Le précédent invite à la prudence : en 2014, Trabuco avait décliné la même offre de Dilma Rousseff, et "
      "Joaquim Levy, autre dirigeant de Bradesco, n’avait tenu qu’environ un an.</i> " + ref(17), "bodyi"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("L’inflation recule là où l’énergie recule, et les banques centrales serrent quand même", "title"),
              Spacer(0, 2),
              P("France, Japon, États-Unis, Brésil : quatre publications de vendredi, une même tension entre des prix "
                "qui se calment et des politiques monétaires qui se durcissent.", "dek"), Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Les banques centrales n’ont pas le même problème. En France, le reflux suit le pétrole et "
                       "peut s’inverser avec lui ; à Tokyo, l’inflation de fond hors énergie recule légèrement. "
                       "<b>Une hausse synchronisée des taux face à des inflations qui divergent augmente le risque "
                       "d’un resserrement de trop, en Europe d’abord.</b> Objection : l’inflation harmonisée de la zone "
                       "euro reste au-dessus de la projection de la BCE, ce qui justifie sa prudence. "
                       + conf("spéculatif") + " pour le risque d’excès.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Iran", "Navire désemparé jeudi ; Téhéran annonce des opérations contre le blocus " + ref(19, 20),
     "Une action iranienne effective contre la marine américaine, ou un accord négocié via le Qatar et le Pakistan"],
    ["Pétrole", "Brent +3,1 % sur la semaine ; OPEP+ réunie dimanche 29 " + ref(7, 18),
     "Un report des références de production 2027, ou des quotas relevés pour l’Irak"],
    ["Puces d’IA", "Nvidia suspend ses serveurs vers quatre pays d’Asie du Sud-Est " + ref(23),
     "Des licences accordées rapidement, ou une extension à d’autres pays"],
    ["Espagne", "Élections législatives anticipées dimanche 29 " + ref(18),
     "Une majorité absolue (176 sièges) pour un bloc, ou une impasse"],
], [52, 196, FULLW - 248])

geo_cols = [
    P("Le blocus, entre démonstration et usure", "sub"),
    P("Le commandement central américain (Centcom) affirme qu’un avion a tiré jeudi des « munitions de précision » "
      "sur la poupe du Pacific Archer, un navire battant pavillon des Palaos parti de Bandar Abbas, qui tentait de "
      "forcer le blocus ; il dit en avoir immobilisé six et détourné 158 depuis son lancement, à la mi-juillet, après "
      "l’échec d’un accord éphémère. " + ref(19) + " Le commandant de la marine des Gardiens de la révolution "
      "juge « imminente » l’heure de briser le blocus ; celui de la force aérospatiale lui fait écho. " + ref(20) +
      " Le chef de la marine régulière, l’amiral Shahram Irani, affirme sur la télévision d’État que ces opérations "
      "ont déjà commencé. " + ref(21)),
    P("<i>Deux marines iraniennes, deux calendriers : « imminent » pour l’une, « en cours » pour l’autre. Cette "
      "discordance ressemble davantage à une surenchère de communication qu’à un ordre d’opération. Le marché l’a lu "
      "ainsi : le Brent reculait au même moment de 1,52 $, à 95,08 $.</i> " + ref(20) + " " + conf("spéculatif") +
      " pour l’interprétation.", "bodyi"),
    P("Adam Button (investingLive) avance une autre hypothèse : l’escalade pourrait préparer une sortie, alors que "
      "le Congrès envisage de limiter la capacité de Donald Trump à mener la guerre. " + ref(20) + " Rien, dans "
      "les sources lues, ne permet de trancher."),
    P("OPEP+ : la vraie question est 2027", "sub"),
    P("Les ministres se réunissent dimanche. Les sources attendent des objectifs inchangés au moins pour le premier "
      "trimestre 2027 ; l’enjeu est ailleurs, dans les références de production fondées sur un audit indépendant "
      "des capacités. L’Irak conteste son estimation, le Kazakhstan veut davantage, et Alexandre Novak juge que "
      "l’audit doit d’abord être terminé d’ici la fin de l’année : la décision pourrait glisser. " + ref(18) +
      " Bagdad négocie déjà avec l’OPEP un relèvement de son plafond, selon son ministre du pétrole. " + ref(22)),
    P("Puces : Washington ferme une route", "sub"),
    P("Nvidia a demandé à ses partenaires d’arrêter les livraisons de serveurs équipés de ses puces vers la "
      "Malaisie, Singapour, la Thaïlande et l’Indonésie, selon le Financial Times, relayé par Reuters. La mesure "
      "suit de nouvelles règles américaines, entrées en vigueur la semaine précédente, qui imposent des licences "
      "d’exportation pour fermer les routes utilisées par des acheteurs chinois ; Dell et Supermicro ont prévenu "
      "leurs clients. On ignore si l’arrêt est temporaire. " + ref(23) + " La société singapourienne Megaspeed, "
      "citée dans notre édition n° 005, a été ajoutée à la liste noire commerciale américaine. " + ref(18)),
    P("Espagne : un pari électoral", "sub"),
    P("Pedro Sánchez a convoqué des élections anticipées après avoir perdu des votes sur le logement ; la plupart "
      "des sondages donnent la majorité au bloc PP-Vox, sans certitude. Bureaux fermés à 20 h, premières "
      "estimations à la même heure, sièges connus avant minuit. " + ref(18)),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz, Vienne, Madrid : un week-end de décisions après une semaine de mots", "title"),
              Spacer(0, 2),
              P("Le blocus de l’Iran se durcit dans les communiqués plus que sur l’eau ; le pétrole attend surtout "
                "dimanche, entre la réunion de l’OPEP+ et un scrutin espagnol.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros. Le scrutin et la réunion de dimanche sont postérieurs à "
                             "l’arrêt des données.", "note")]),
])

# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Pourquoi la mémoire a-t-elle mené le rebond ?",
            "Kioxia et Nvidia ont relié 144 disques SSD Kioxia XD8 à un système GB200 NVL72 : environ 1,1 pétaoctet "
            "brut et près de 60 téraoctets de mémoire étendue en flash par nœud. SanDisk, qui produit sa flash en "
            "coentreprise avec Kioxia, a bondi dans la foulée. " + ref(24))
tech1 += qa("2. Le rebond efface-t-il novembre ?",
            "Non. SanDisk reste environ 41 % sous sa clôture du 30 octobre ; Micron, Western Digital et Seagate "
            "restent de 20 % à 41 % sous leurs niveaux de fin octobre. " + ref(25))
tech1 += qa("3. Qu’est-ce qui freine l’optimisme ?",
            "TrendForce estime que les hausses de prix contractuels de la DRAM classique pourraient se réduire "
            "jusqu’en 2027, et BNP Paribas a dégradé Micron le 24 novembre. " + ref(26))
tech1 += qa("4. Pourquoi SAP taille-t-il dans ses effectifs ?",
            "Selon Bloomberg, relayé, le groupe étudierait au moins 10 000 suppressions, soit 9 à 10 % d’un effectif de "
            "plus de 110 000 personnes, pour se réorganiser autour de l’IA ; le chiffre pourrait changer après les "
            "discussions avec les représentants du personnel. " + ref(28) + " SAP dit qu’aucune décision n’est prise. "
            + ref(29))
tech1 += qa("5. Que change l’arrêt des serveurs Nvidia en Asie du Sud-Est ?",
            "Des commandes déjà passées par des clients de quatre pays sont bloquées chez les assembleurs, le temps de "
            "se conformer aux licences américaines. " + ref(23) + " <i>Le coût immédiat est pour les centres de "
            "données régionaux ; le coût stratégique, pour la confiance dans les chaînes d’approvisionnement.</i>")
tech1 += qa("6. Qui lève de l’argent malgré tout ?",
            "Sierra, spécialiste des agents d’IA pour la relation client, lève 1,75 Md$ pour une valorisation de "
            "30 Md$ ; Marlowe 277 M$ et Avicena plus de 100 M$. " + ref(32) + " À Londres, Agon, qui développe de "
            "l’IA pour des systèmes militaires autonomes, lève 70 M$ pour environ 450 M$ de valorisation ; à Paris, "
            "HoloSolis plus de 15 M€ pour une usine solaire. " + ref(33))
tech1 += qa("7. Que surveiller dans les jours qui viennent ?",
            "Nvidia tient sa conférence GTC à Washington du 30 novembre au 3 décembre, et Jensen Huang doit témoigner "
            "devant la commission bancaire du Sénat, probablement le jeudi 3 décembre, sur sa réintégration comme "
            "directeur général. " + ref(18))
tech1 += qa("8. Et le crédit des infrastructures d’IA ?",
            "Il reste le point faible : près de 18 % de rendement sur une obligation CoreWeave samedi matin. " + ref(31))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Huit questions sur une semaine de l’IA : mémoire, emplois, frontières", "title"), Spacer(0, 2),
              P("Le rebond boursier s’est concentré sur les composants ; les décisions de fond, elles, portent sur les "
                "effectifs et les exportations.", "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("La semaine sépare deux IA. Celle du matériel retrouve des acheteurs dès qu’une démonstration "
                       "technique promet de desserrer un goulet d’étranglement. Celle des logiciels d’entreprise "
                       "commence à se payer en emplois : <b>quand SAP envisage 10 000 suppressions, l’IA devient "
                       "une ligne de coût à réduire autant qu’un produit à vendre.</b> Objection : rien n’est décidé "
                       "chez SAP, et un seul média est à l’origine du chiffre. " + conf("probable") +
                       " pour le constat, " + conf("spéculatif") + " pour sa généralisation.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Ce qui a été montré", "sub"),
    P("La démonstration annoncée vendredi associe 144 SSD Kioxia XD8 à un rack Nvidia GB200 NVL72. Résultat : environ "
      "1,1 pétaoctet de capacité brute et près de 60 téraoctets de mémoire étendue par nœud, de quoi, selon les "
      "promoteurs, servir des modèles de très grande taille. " + ref(24) + " L’idée : utiliser la flash, abondante, "
      "comme réserve derrière la mémoire HBM, rare et chère, qui entoure les processeurs graphiques."),
    P("Pourquoi le marché a réagi si fort", "sub"),
    P("SanDisk sortait d’un mois noir : environ −48 % sur un mois avant vendredi, après un regroupement d’actions "
      "réalisé le 19 novembre. " + ref(26) + " Une lettre spécialisée rapporte que des dirigeants de Micron "
      "auraient indiqué que leurs clients ne pourraient obtenir qu’environ la moitié des volumes de DRAM demandés "
      "en 2026 " + ref(27) + " ; source unique, non recoupée. La mémoire était donc à la fois très vendue et "
      "réputée rare : un terrain idéal pour un rachat de positions."),
    P("Ce que la démonstration ne prouve pas", "sub"),
    P("<i>Une preuve de concept n’est ni un produit ni une commande. La flash est beaucoup plus lente que la HBM : "
      "elle peut prolonger la mémoire pour certaines charges, l’inférence sur de longs contextes par exemple, pas "
      "la remplacer pour l’entraînement.</i> Les sources lues ne donnent ni latence, ni coût, ni calendrier "
      "commercial. " + ref(24) + " " + conf("spéculatif") + " pour toute conclusion sur la demande."),
    P("Le contre-signal des prix", "sub"),
    P("Le même jour, TrendForce prévoit que les hausses de prix contractuels de la DRAM classique se réduiront "
      "jusqu’en 2027, et BNP Paribas avait dégradé Micron trois jours plus tôt. " + ref(26) + " <i>Si la rareté "
      "s’atténue, la thèse d’une hausse des prix de la mémoire perd son moteur, et la flash « au secours » des GPU "
      "devient une question de volumes plutôt que de marges.</i>"),
]
deep_tbl = table([
    ["Mesure", "Valeur", "Source et nature"],
    ["SanDisk, 27/11", "85,36 $ (+15,96 %)", "Clôture " + ref(25)],
    ["SanDisk vs 30/10", "≈ −41 %", "Calcul de la source " + ref(25)],
    ["Micron, 27/11", "+7,60 % / +8,7 %", "Deux sources discordantes " + ref(25, 1)],
    ["Capacité de la démonstration", "≈ 1,1 Po brut", "Annonce Kioxia-Nvidia, relayée " + ref(24)],
    ["Mémoire étendue par nœud", "≈ 60 To", "Idem " + ref(24)],
    ["DRAM servie en 2026", "≈ 50 % des demandes", "Propos rapportés, source unique " + ref(27)],
], [96, 78, (FULLW - 16) / 2 - 174])
deep2 = [deep_tbl, P("Po : pétaoctet ; To : téraoctet. Aucune donnée de latence ou de coût n’a été publiée.", "note"),
         P("Analyse : trois scénarios pour la mémoire", "sub"),
         P("<b>A. Rebond technique</b> (le plus probable à court terme) : le rachat de positions s’épuise, les cours "
           "retrouvent la tendance du secteur des semi-conducteurs. " + conf("probable")),
         P("<b>B. Nouvel usage confirmé</b> : des clients annoncent des déploiements de mémoire étendue en flash ; la "
           "flash gagne une demande liée à l’inférence. " + conf("spéculatif")),
         P("<b>C. Retour du doute</b> : les prix contractuels fléchissent plus vite que prévu et le crédit des "
           "opérateurs de calcul reste sous tension. " + conf("spéculatif")),
         P("<i>Indicateur à suivre : les publications de résultats de Micron et les prix de la flash NAND, que les "
           "investisseurs surveillent déjà selon le Motley Fool.</i> " + ref(2), "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("La flash au secours du GPU : rebond de fond ou de soulagement ?", "title"), Spacer(0, 2),
              P("Une démonstration Kioxia-Nvidia a fait bondir SanDisk de 16 %. Ce qu’elle montre, ce qu’elle ne montre "
                "pas, et ce que disent les prix.", "dek"), Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le marché a acheté une promesse d’ingénierie au prix d’une révision de bénéfices. <b>Tant "
                       "qu’aucun client ne chiffre un déploiement, le bond de SanDisk mesure surtout l’excès de "
                       "pessimisme de novembre.</b> Objection : la mémoire est le goulet d’étranglement le plus "
                       "documenté de l’IA, et toute solution crédible mérite une prime. " + conf("probable") +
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
    opp("Problème", "Les restructurations « par l’IA » vont libérer des ingénieurs logiciels expérimentés en Europe "
        "(SAP en étudierait au moins 10 000 suppressions, surtout dans le produit et l’ingénierie " + ref(28) +
        "), au moment où des jeunes sociétés industrielles et de défense lèvent des fonds et recrutent : Agon "
        "70 M$ à Londres, HoloSolis plus de 15 M€ à Paris. " + ref(33) + " Les deux mondes se connaissent mal : "
        "habilitations, cycles de vente publics, contraintes matérielles."),
    opp("Client", "D’un côté, les entreprises qui restructurent et cherchent à reclasser plutôt qu’à licencier sec ; "
        "de l’autre, les jeunes entreprises de défense, d’énergie et d’industrie qui manquent d’ingénieurs "
        "seniors."),
    opp("Solution", "Un programme de passerelle de huit à douze semaines : évaluation technique, formation courte aux "
        "contraintes du secteur visé (systèmes embarqués, sûreté, marchés publics), mise en relation et période "
        "d’essai encadrée. Le service est vendu à l’employeur sortant, qui finance la transition, et à l’employeur "
        "d’arrivée, qui paie une commission au placement."),
    opp("Marché", "Non chiffré. Le volume dépend de décisions qui ne sont pas prises : SAP dit n’avoir rien "
        "décidé. " + ref(29) + " Les levées de la semaine montrent une demande, pas sa taille."),
    opp("Concurrence", "Cabinets d’outplacement généralistes, plateformes de recrutement, écoles de reconversion. "
        "Aucun acteur spécialisé dans ce passage précis n’est apparu dans nos sources, ce qui ne prouve pas qu’il "
        "n’existe pas."),
    opp("Modèle", "Forfait par salarié pris en charge par l’employeur sortant ; commission de placement ; à terme, "
        "contrats-cadres avec des groupes industriels."),
    opp("Obstacles", "Habilitations de sécurité longues à obtenir ; écarts de salaires entre grands éditeurs et "
        "jeunes entreprises ; droit du travail et dispositifs de reclassement différents d’un pays à l’autre, à "
        "vérifier pays par pays ; risque que les suppressions annoncées n’aient pas lieu."),
    opp("Premier test", "En six semaines : interroger vingt jeunes entreprises de défense et d’énergie sur leurs "
        "postes seniors non pourvus et dix responsables RH de grands éditeurs sur leur budget de reclassement. "
        "Critère d’arrêt : moins de cinq entreprises prêtes à payer une commission, ou aucun budget de reclassement "
        "identifié."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Une passerelle entre le logiciel qui licencie et l’industrie qui recrute", "title"),
              Spacer(0, 2),
              P("Quand un grand éditeur envisage des milliers de suppressions et que des jeunes entreprises de défense "
                "lèvent des dizaines de millions, le chaînon manquant est un service de transition.", "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Cette opportunité est plus fragile qu’elle n’en a l’air : elle repose sur une restructuration "
                       "qui n’est pas décidée et sur des levées de fonds qui ne disent rien des recrutements réels. "
                       "<b>Sa force est de ne pas dépendre de la conjoncture boursière de l’IA</b>, mais de la "
                       "réallocation des compétences qu’elle provoque. " + conf("spéculatif") + " pour le marché ; "
                       + conf("probable") + " pour l’existence du besoin si les suppressions se confirment.",
                       title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Quand une dépêche annonce « 99 % de chances d’une hausse de la Fed », ce chiffre ne vient ni d’un sondage ni "
      "d’un modèle d’économiste : il est déduit des prix de contrats financiers dont la valeur dépend du taux "
      "directeur futur, principalement les contrats à terme sur le taux des fonds fédéraux et les swaps de taux "
      "au jour le jour. On parle de <b>probabilité implicite</b>."),
    P("Comment on la calcule", "sub"),
    P("Un contrat à terme sur les fonds fédéraux cote 100 moins le taux moyen attendu sur le mois. Si le taux actuel "
      "est r et que le marché paie comme si le taux moyen allait être r + 0,25 point, on en déduit qu’une hausse "
      "d’un quart de point est entièrement intégrée. S’il paie r + 0,20 point, la hausse est jugée probable à "
      "environ 80 %. Le calcul suppose des pas d’un quart de point et doit tenir compte de la date de la réunion "
      "dans le mois."),
    P("Lire les chiffres de la semaine", "sub"),
    P("investingLive publie 99 % pour une hausse de la Fed le 9 décembre, 25 points de base attendus d’ici la fin de "
      "l’année et 70 d’ici fin 2027 ; pour la Banque du Japon, 74 % et 18 points de base. " + ref(9) + " La "
      "lecture correcte est : <i>les positions prises sur ces contrats sont cohérentes avec une hausse quasi certaine "
      "de la Fed et une hausse probable, mais non acquise, de la Banque du Japon</i>."),
    P("Pourquoi ce n’est pas une vraie probabilité", "sub"),
    P("Les prix incorporent une prime de risque : des investisseurs paient pour se couvrir contre un scénario, ce "
      "qui gonfle sa probabilité apparente. Sur des marchés peu liquides, quelques ordres suffisent à déplacer le "
      "chiffre. Et la probabilité change chaque jour : elle décrit l’opinion du marché à un instant, pas l’avenir."),
    P("À ne pas confondre", "sub"),
    P("La probabilité implicite n’est pas la prévision des économistes interrogés, ni le « graphique à points » "
      "des dirigeants de la Fed, ni la décision elle-même. Un écart entre les trois est une information en soi."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le chiffre après l’emploi américain de vendredi 4 décembre : une forte révision signalerait un doute réel. "
      + ref(18), "bodyl"),
    P("– L’écart entre la hausse attendue d’ici fin 2026 et le cumul attendu d’ici fin 2027, qui mesure la "
      "durée du cycle. " + ref(9), "bodyl"),
    P("– Pour la Banque du Japon, le passage au-dessus ou au-dessous de 50 % : c’est là que la décision devient un "
      "pari. " + ref(9), "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La probabilité implicite d’une décision de taux", "title"),
              Spacer(0, 2),
              P("« 99 % de chances d’une hausse » : un chiffre qui sonne comme une certitude et n’est qu’un prix.",
                "dek"), Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La probabilité implicite est le thermomètre le plus rapide de la politique monétaire, et le "
                       "plus mal lu. <b>À 99 %, elle ne dit pas que la Fed montera ses taux ; elle dit qu’une "
                       "absence de hausse surprendrait presque tout le monde, et coûterait cher à ceux qui ont parié "
                       "dessus.</b> C’est cette asymétrie qu’il faut garder en tête cette semaine.",
                       title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Les actions ont rebondi plus vite que tout le reste : taux longs en hausse, crédit de l’IA toujours cher, "
      "bitcoin en baisse. " + ref(5, 8, 31), "bodyl"),
    P("– L’inflation reflue là où l’énergie reflue (France), pas encore dans ses composantes de fond (Tokyo, hors "
      "énergie, à 2,5 %, mais en hausse sur l’année). " + ref(12, 14), "bodyl"),
    P("– L’IA se paie désormais aussi en emplois et en frontières : SAP, Nvidia en Asie du Sud-Est. " + ref(28, 23),
      "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Dimanche 29 : OPEP+ et législatives espagnoles. Lundi 30 : indices PMI officiels chinois, conférence Nvidia à "
      "Washington, sortie de Strategy des indices MSCI à la clôture. Mardi 1er : inflation de la zone euro, ISM "
      "manufacturier (55,2 attendu). Jeudi 3 : ISM des services, audition de Jensen Huang au Sénat (date probable). "
      "Vendredi 4 : emploi américain (90 000 créations attendues, chômage à 4,1 %). " + ref(18, 34)),
    P("Moyen terme (décembre)", "sub"),
    P("Fed le 9, inflation américaine le 10, Banque du Japon les 17 et 18 ; décisions de la BCE et de la Banque "
      "d’Angleterre en décembre, avec une hausse comme scénario central. " + ref(18)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi américain solide qui pousse le 10 ans au-delà de 5 % et casse le rebond. " + conf("spéculatif"),
      "bodyl"),
    P("– Une action iranienne effective contre le blocus. " + conf("spéculatif"), "bodyl"),
    P("– Une rechute du crédit des opérateurs de calcul. " + conf("probable") + " que le sujet revienne.", "bodyl"),
    P("Opportunités", "sub"),
    P("– Le reflux de l’inflation française, s’il se confirme le 11 décembre, desserre la pression sur la BCE pour "
      "2027. " + ref(12, 4), "bodyl"),
    P("– Les services de transition pour les compétences libérées par les restructurations (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le nombre de banques centrales en phase de hausse simultanée. " + ref(9), "bodyl"),
    P("– Les écarts de prix entre Brent et WTI, signe d’une prime géopolitique concentrée sur le Golfe. " + ref(7),
      "bodyl"),
    P("– Le sort des obligations CoreWeave après la publication de l’emploi. " + ref(31), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "Emploi proche de 90 000, ISM stable, OPEP+ sans surprise",
     "Rebond qui se tasse ; la Fed monte le 9 comme prévu"],
    ["B. Rebond élargi", "Emploi faible, taux longs en baisse, crédit de l’IA détendu",
     "Les obligations rejoignent les actions ; la hausse de la Fed devient discutée"],
    ["C. Rechute", "Emploi et salaires forts, 10 ans au-dessus de 5 %, incident dans le Golfe",
     "Retour de la vente sur les valeurs de l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine de rebond, puis une semaine d’examens : l’emploi américain dira si les actions ont eu "
                "raison avant les taux.", "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le rebond de novembre est une respiration, pas encore un retournement. <b>Il le "
               "deviendra si les taux longs et le crédit le confirment ; tant que l’obligation CoreWeave rend près "
               "de 18 % et que le marché attend une hausse de la Fed, l’optimisme reste porté par les seules "
               "actions.</b> Objection : les marchés actions anticipent souvent avant le crédit. "
               + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "At the close: S&P 500 records best week since April 2025", "investingLive", "27/11/2026, 18 h 17 GMT",
        "https://investinglive.com/stocks/at-the-close-s-p-500-records-best-week-since-april-2025/", "secondaire",
        "Adam Button"),
    src(2, "Stock Market Today, Nov. 27: S&P 500 Posts Best Week in 19 Months as AI Stocks Rebound",
        "Yahoo Finance (The Motley Fool)", "27/11/2026",
        "https://finance.yahoo.com/markets/stocks/articles/stock-market-today-nov-27-215016732.html", "secondaire"),
    src(3, "DAX rises 0.9% at the European close", "Alertachart (données iTick)", "27/11/2026",
        "https://www.alertachart.com/news/2026-11-27-european-close-27-november-dax-0-9-ftse-100-0-8-3e4735",
        "secondaire"),
    src(4, "European Stocks Close Sharply Higher (page Euro Area Stock Market)", "Trading Economics", "27/11/2026",
        "https://tradingeconomics.com/euro-area/stock-market", "secondaire"),
    src(5, "U.S. Treasury Yield Curve", "StreetStats", "clôture du 27/11/2026",
        "https://streetstats.finance/rates/treasuries", "secondaire"),
    src(6, "Gold price today · Saturday, November 28, 2026", "GoldPrice.com", "28/11/2026",
        "https://goldprice.com/gold-price-today", "secondaire"),
    src(7, "Oil Prices Fall Friday as Markets Await OPEC+ Decision", "EnergyNow", "27/11/2026",
        "https://energynow.com/2026/11/oil-prices-fall-friday-as-markets-await-opec-decision-brent-posts-first-weekly-gain-in-november-wti-extends-losing-streak/",
        "secondaire"),
    src(8, "Bitcoin Historical Data", "Investing.com", "consulté le 28/11/2026",
        "https://www.investing.com/crypto/bitcoin/historical-data", "secondaire"),
    src(9, "How have interest rate expectations changed after this week's events?", "investingLive",
        "27/11/2026, 11 h 28 GMT",
        "https://investinglive.com/central-banks/how-have-interest-rate-expectations-changed-after-this-week-s-events-10/",
        "secondaire"),
    src(10, "investingLive European session wrap: Post-Thanksgiving optimism lifts stocks, gold", "investingLive",
        "27/11/2026, 12 h 53 GMT",
        "https://investinglive.com/news/investinglive-european-session-wrap-post-thanksgiving-optimism-lifts-stocks-gold/",
        "secondaire"),
    src(11, "Japanese Yen slips as calmer equity markets lifts US Treasury yields", "TMGM", "27/11/2026",
        "https://www.tmgm.com/en/analysis/market-news/article/japanese-yen-slips-as-calmer-equity-markets-lifts-us-treasury-yields-202611271539",
        "secondaire"),
]))
G.append(("Économie mondiale", [
    src(12, "Tableau de bord de la conjoncture", "Insee", "27/11/2026",
        "https://www.insee.fr/fr/statistiques/2107840", "primaire"),
    src(13, "Inflation en France : 2,9 % en novembre, sous les attentes", "France Épargne", "27/11/2026",
        "https://www.france-epargne.fr/news/linflation-francaise-ralentit-bien-plus-que-prevu-en-novembre-freinee-par-lenergie",
        "secondaire"),
    src(14, "Tokyo November core CPI rises to 2.9% y/y, just shy of 3.0% expected", "Finwire (dépêche investingLive)",
        "26/11/2026, 23 h 30 GMT",
        "https://finwire.io/news/stock-markets-news/tokyo-november-core-cpi-rises-to-29-yy-just-shy-of-30-expected",
        "secondaire"),
    src(15, "Tokyo Core Inflation at 16-Month High, Backs BOJ Hike Case", "GuruTrade", "27/11/2026",
        "https://www.gurutrade.com/news/tokyo-core-inflation-at-16-month-high-bolsters-case-for-boj-hike-1795797186.html",
        "secondaire"),
    src(16, "October US advance goods trade balance -149.5B vs -133.0B expected", "investingLive", "27/11/2026",
        "https://investinglive.com/news/october-us-advance-goods-trade-balance-149-5b-vs-133-0b-expected/",
        "secondaire"),
    src(17, "Brazil's EWZ up 13% as Lula hands the finance ministry to a banker", "investingLive",
        "27/11/2026, 14 h 15 GMT",
        "https://investinglive.com/stocks/brazil-s-ewz-up-13-as-lula-hands-the-finance-ministry-to-a-banker/",
        "secondaire", "Adam Button"),
    src(18, "Week in Focus Nov 30th-Dec 4th 2026: Highlights Include US NFP, ISM PMIs, NVDA Hearings and the "
            "Spanish Election", "Newsquawk", "28/11/2026",
        "https://www.newsquawk.com/headlines/week-in-focus-nov-30th-dec-4th-2026-highlights-include-us-nfp-ism-pmis-nvda-hearings-and-the-spanish-election",
        "secondaire"),
]))
G.append(("Géopolitique", [
    src(19, "US military says it fired on ship violating Iran blockade", "RTÉ", "28/11/2026",
        "https://www.rte.ie/news/middle-east/2026/1128/1600973-us-military-iran/", "secondaire"),
    src(20, "IRGC Navy commander says breaking the US naval blockade is imminent", "investingLive",
        "27/11/2026, 15 h 13 GMT",
        "https://investinglive.com/commodities/irgc-navy-commander-says-breaking-the-us-naval-blockade-is-imminent/",
        "secondaire", "Adam Button"),
    src(21, "Breaking through enemy blockade is underway: Iran Navy chief dismisses US blockade", "ANI",
        "28/11/2026",
        "https://aninews.in/news/world/middle-east/breaking-through-enemy-blockade-is-underway-iran-navy-chief-dismisses-us-blockade-in-strait-of-hormuz20261128042046/",
        "secondaire"),
    src(22, "Oil notches first weekly gain in November on supply fears", "Reuters, via AOL", "27/11/2026",
        "https://www.aol.com/articles/brent-trades-near-months-high-015047000.html", "secondaire",
        "Arathy Somasekhar"),
    src(23, "Nvidia halts server shipments to four Southeast Asian countries, FT reports", "Reuters, via Investing.com",
        "26/11/2026",
        "https://www.investing.com/news/stock-market-news/nvidia-halts-server-shipments-to-four-southeast-asian-countries-ft-reports-5052112",
        "secondaire"),
]))
G.append(("Technologie et IA", [
    src(24, "SanDisk Stocks Jump 12.85% After Kioxia and Nvidia Stretch GPU Memory With SSDs", "GuruFocus",
        "27/11/2026",
        "https://www.gurufocus.com/news/9228804/sandisk-stocks-jump-1285-after-kioxia-and-nvidia-stretch-gpu-memory-with-ssds",
        "secondaire"),
    src(25, "Sandisk jumps 16% as memory stocks rebound, but it is still 41% below where October ended",
        "The Company Chronicle", "27/11/2026",
        "https://thecompanychronicle.com/story/sandisk-surges-16-percent-memory-stocks-micron-western-digital-seagate-still-down-november-27-2026",
        "secondaire"),
    src(26, "SanDisk Jumps 10% as Investors Return to Beaten-Down Memory Stocks", "24/7 Wall St.", "27/11/2026",
        "https://247wallst.com/investing/2026/11/27/sandisk-jumps-10-as-investors-return-to-beaten-down-memory-stocks-micron-and-sk-hynix-rise-6-despite-trendforce-dram-warning/",
        "secondaire"),
    src(27, "Micron Rebounds 7.60% as DRAM Tightness Persists", "456x Research (lettre Substack)", "28/11/2026",
        "https://456xresearch.substack.com/p/micron-rebounds-760-as-dram-tightness", "secondaire"),
    src(28, "SAP is reportedly weighing at least 10,000 job cuts in an AI overhaul", "Quartz", "27/11/2026",
        "https://qz.com/sap-job-cuts-ai-restructuring-112726", "secondaire", "Cris Tolomia"),
    src(29, "Bloomberg Reports SAP Is Considering at Least 10,000 Job Cuts; Company Says No Decision Has Been Made",
        "GSM Global News", "27/11/2026", "https://gsmglobalnews.com/article/d20261127-sub7361-sap1.html",
        "secondaire"),
    src(30, "CoreWeave bond yields are approaching 19%. Why even stock investors should pay attention",
        "investingLive", "26/11/2026",
        "https://investinglive.com/stocks/coreweave-bond-yields-are-approaching-19-why-even-stock-investors-should-pay-attention/",
        "secondaire"),
    src(31, "CRWV 9.250% 01Jun2030 Corp (USD)", "Bondsupermart (fiche obligataire)", "prix au 28/11/2026, 9 h 12",
        "https://www.bondsupermart.com/bsm/bond-factsheet/USU2069EAA83", "secondaire"),
]))
G.append(("Entrepreneuriat et stratégie", [
    src(32, "Weekly Startup Funding Roundup: Sierra Raises USD 1.75 Billion, Marlowe USD 277 Million",
        "Analytics Insight", "27/11/2026",
        "https://analyticsinsight.net/news/weekly-startup-funding-roundup-sierra-raises-usd-175-billion-marlowe-usd-277-million",
        "secondaire"),
    src(33, "Top Funding Wrap Of The Week – 23 November – 27 November 2026", "Startuprise", "28/11/2026",
        "https://startuprise.co.uk/top-funding-wrap-of-the-week-12", "secondaire"),
    src(34, "MSCI to Remove Strategy From Global Indexes on November 30", "Financefeeds", "25/11/2026",
        "https://financefeeds.com/msci-to-remove-strategy-from-global-indexes-on-november-30-as-bitcoin-trades-20-below-companys-cost-basis/",
        "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement lu",
             "Toutes les sources ont été consultées entre le 28 et le 29 novembre 2026. Primaire : émise par l’acteur "
             "concerné ; secondaire : média, agrégateur ou lettre.", G,
             "Limites : une seule source primaire (Insee) ; plusieurs chiffres de marché viennent d’un même média "
             "(investingLive) et de relais de Reuters, Bloomberg ou du Financial Times que nous n’avons pas lus à la "
             "source. Les écarts relevés (S&P 500 et Micron vendredi) sont signalés page 3. Les niveaux du CAC 40 et de "
             "l’Euro Stoxx 50 proviennent de contrats de différence, non de la clôture officielle. Le chiffre du "
             "bitcoin sur la semaine est un calcul HUGINN.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
