"""HUGINN Daily Brief — édition n° 017, mercredi 9 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-09.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mercredi 9 décembre 2026"
ED = "Édition n° 017"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "017")

HEADLINE = ("Fed aujourd’hui, Nvidia sous enquête interne, Tesla–SpaceX rompent : "
            "la semaine où l’IA doit rassurer, avec des emplois américains en recul de 6 000")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Dernières clôtures retrouvées : séance du 07/12 (probable) ; mardi 08/12 non retrouvé",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Wall Street a terminé en baisse (S&amp;P 500 −1,20 %, Nasdaq −1,69 %) après la rupture des discussions Tesla–SpaceX et le report du 10-Q de Nvidia, "
         "dont les contrôles internes comportent des « faiblesses significatives ». La Fed décide cet après-midi (hausse de 25 pb attendue) ; "
         "Broadcom publie ce soir ; l’inflation tombe jeudi."),
    chart=dict(
        title="Variations de la dernière séance retrouvée (lundi 7 décembre, attribution probable)",
        note=("Clôtures : Anadolu, source unique non recoupée (S&amp;P 500 7 209,54 ; Nasdaq 23 777,27 ; Dow 50 378,31). Tesla et Nvidia : variations "
              "intrajournalières relevées en début de séance par FourWeekMBA, non des clôtures. Séance du mardi 8 non retrouvée. Pas de photographie."),
        bars=[("Tesla, début 07/12", -11.5, GREY), ("Nvidia, début 07/12", -7.1, GREY),
              ("Nasdaq Composite, clôture", -1.69, RED), ("S&P 500, clôture", -1.20, RED), ("Dow Jones, clôture", -0.75, RED)],
        xmin=-16, xmax=0, step=4),
    big=dict(value="−6 000",
             label="emplois salariés américains en novembre (attendu : +86 000 à +90 000), taux de chômage à 4,0 %",
             note="Données du Bureau des statistiques du travail du 4/12, rapportées par la presse ; septembre et octobre révisés de −78 000 au total."),
    stories=[
        ("Fed : hausse presque acquise",
         "Hausse de 25 pb attendue (94,6 % au 4/12) ; Kevin Warsh a abandonné l’orientation prospective : le ton compte plus que le taux."),
        ("Nvidia : enquête et contrôles",
         "10-Q dû aujourd’hui ; une enquête du conseil sur le PDG Jensen Huang et des faiblesses significatives de contrôle."),
        ("Tesla et SpaceX : rupture",
         "Les comités spéciaux n’ont pas trouvé d’accord sur la valorisation d’un rapprochement évoqué à environ 3 500 Md$."),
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
items += item(1, "Wall Street en baisse sur Tesla–SpaceX et Nvidia", "Marchés", "probable",
              "Dernière clôture retrouvée : Dow −0,75 % à 50 378,31 ; S&amp;P 500 −1,20 % à 7 209,54 ; Nasdaq −1,69 % à 23 777,27. L’article cité "
              "attribue la baisse à Tesla–SpaceX et au report du 10-Q de Nvidia, événements du lundi 7 : HUGINN rattache donc la séance au 7. Source unique ; mardi 8 non retrouvé. " + ref(1))
items += item(2, "Fed : hausse de 25 pb attendue cet après-midi", "Économie", "probable",
              "CME FedWatch donnait 94,6 % de chances d’une hausse de 25 pb (à 4,00-4,25 %) au 4 décembre. Warsh a abandonné l’orientation prospective et n’a pas inscrit sa "
              "propre prévision au graphique des points ; une hausse en décembre et deux en 2027 sont escomptées. " + ref(2, 3, 9))
items += item(3, "Emploi américain : −6 000 en novembre", "Économie", "confirmé",
              "Attendu : +86 000 à +90 000. Chômage 4,0 % (4,1 %) surtout parce que 178 000 personnes ont quitté la population active ; salaires +0,2 % sur un mois, +3,0 % sur un an. " + ref(10, 11))
items += item(4, "Nvidia : 10-Q retardé, enquête sur le PDG", "Technologie", "confirmé",
              "Nvidia n’a pas déposé son 10-Q (trimestre clos le 25 octobre) après avoir relevé des faiblesses significatives de contrôle ; échéance prolongée au 9 décembre. "
              "Le conseil enquête depuis le 8 novembre sur les liens de Jensen Huang avec un ancien dirigeant de Megaspeed International. " + ref(18, 19, 20))
items += item(5, "Tesla et SpaceX rompent", "Technologie", "confirmé",
              "Des dépôts 8-K du 7 décembre indiquent que les comités spéciaux n’ont pu s’entendre, notamment sur la valorisation ; ils sont dissous. Tesla a perdu jusqu’à environ 11,5 % en début de séance. " + ref(21, 22))
items += item(6, "Inflation de novembre : jeudi 10", "Économie", "probable",
              "Les prévisions divergent : Continuum attend un indice global stable et +0,3 % pour le cœur ; RBC et un titre Morningstar évoquent −0,1 % sur le mois. Le chiffre est faussé par la fermeture administrative. " + ref(12, 13, 14))
items += item(7, "Budget fédéral : échéance vendredi 11", "Géopolitique", "probable",
              "Le financement provisoire expire le 11 décembre ; le désaccord porte sur des limites aux fonds de la guerre d’Iran et sur 350 Md$ demandés au Pentagone. " + ref(15, 16))
items += item(8, "Bitcoin : remontée après un point bas", "Marchés", "spéculatif",
              "Environ 46 478 $ à 8 h 15 (New York) le 7 décembre selon Fortune, 48 300 $ à 04 h 05 UTC selon CoinStats ; passé sous 42 000 $ le 5. Aucun cours du 8 ou du 9. " + ref(6, 7, 8))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> la plupart des sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de recherche ; aucune source primaire "
          "(Fed, Nvidia, SEC) n’a été lue. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations le jour de la décision de la Fed", "title"),
              Spacer(0, 2),
              P("Mercredi 9 décembre, la clôture du mardi 8 n’a pas été retrouvée : les chiffres de séance sont ceux du lundi 7, sous réserve.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 209,54", "−1,20 %", "Clôture, séance du 07/12 (probable) " + ref(1)],
    ["Nasdaq Composite", "23 777,27", "−1,69 %", "Clôture, séance du 07/12 (probable) " + ref(1)],
    ["Dow Jones", "50 378,31", "−0,75 %", "Clôture, séance du 07/12 (probable) " + ref(1)],
    ["Hausse de 25 pb aujourd’hui", "94,6 %", "probabilité", "CME FedWatch, 04/12 " + ref(2)],
    ["Brent", "91,63 $", "−1,4 %", "Règlement du ven. 04/12 " + ref(4)],
    ["Bitcoin", "≈ 46 478 $", "—", "07/12, 8 h 15 New York " + ref(6)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Une séance de défiance, deux causes d’entreprise", "sub"),
    P("Tesla a reculé jusqu’à 11,5 % en début de séance après la rupture avec SpaceX, Nvidia jusqu’à 7,1 % après le report de son 10-Q. " + ref(22) +
      " <i>La baisse est portée par des événements propres à deux entreprises, mais elles pèsent assez dans l’indice pour qu’il suive.</i> " + conf("probable")),
    P("Pétrole : sous 92 $, malgré la guerre", "sub"),
    P("Le Brent a réglé à 92,94 $ le 3 décembre (−2,5 %) puis 91,63 $ le 4 (−1,4 %), des cours inférieurs à ceux de septembre (environ 97 $, éd. n° 016) : le marché pèse les perspectives de surplus autant que les attaques. " + ref(4, 5)),
    P("Crypto : rebond fragile", "sub"),
    P("Le bitcoin était passé sous 42 000 $ le 5 décembre, avant de remonter vers 46 000-48 000 $ le 7 ; les deux relevés diffèrent d’environ 1 800 $ selon l’heure et la source. " + ref(6, 7, 8) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Avant la Fed, la défiance vise deux entreprises plus que le cycle", "title"),
              Spacer(0, 2),
              P("Les chiffres sont ceux de la dernière séance retrouvée ; le mardi 8 manque.", "dek"),
              Spacer(0, 5), mk_table,
              P("Anadolu, source unique, non recoupée ; la date de séance est déduite des motifs cités.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le marché a abordé la semaine de la Fed avec deux chocs propres à des entreprises. "
                       "<b>Un indice dominé par quelques valeurs d’IA devient sensible aux dossiers de gouvernance autant qu’aux taux.</b> "
                       "Objection : une séance et une source unique ne font pas une tendance. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["9 déc.", "Fed + projections", "+25 pb, 94,6 % (4/12) " + ref(2)],
    ["9 déc.", "Nvidia, limite du 10-Q", "Échéance prolongée " + ref(18)],
    ["9 déc.", "Broadcom, après clôture", "BPA 3,82 $ ; CA 34,86 Md$ " + ref(23)],
    ["10 déc.", "CPI de novembre", "Prévisions divergentes " + ref(12, 13)],
    ["11 déc.", "Fin du financement provisoire", "Pas d’accord " + ref(15)],
    ["17 déc.", "BCE", "Hausse probable ? " + ref(17)],
], [44, 90, (FULLW - 16) / 2 - 134])

eco_cols = [
    P("Emploi : un recul faussé par l’offre de travail", "sub"),
    P("L’économie américaine a perdu 6 000 emplois en novembre alors que les prévisions étaient d’un gain de 86 000 à 90 000 ; le secteur privé a gagné 6 000, l’État fédéral, les États et les collectivités ont perdu 12 000. "
      "Le chômage recule à 4,0 % parce que 178 000 personnes ont quitté la population active ; les salaires progressent de 3,0 % sur un an. " + ref(10, 11) +
      " <i>Un recul d’emplois sans hausse du chômage décrit un marché où l’offre de main-d’œuvre se rétrécit, pas où la demande s’effondre.</i> " + conf("probable")),
    P("La Fed : taux 3,75-4,00 % depuis septembre", "sub"),
    P("La hausse de septembre a porté le taux à 3,75-4,00 % ; le marché attend 4,00-4,25 % aujourd’hui. Warsh a abandonné l’orientation prospective et laissé sa propre prévision hors du graphique des points : "
      "les projections et la conférence de presse sont l’information. " + ref(3, 9)),
    P("Inflation : le piège de la fermeture", "sub"),
    P("L’indice de novembre, jeudi, est affecté par la fermeture administrative : un titre de Morningstar invite à « naviguer » ce rapport. Les prévisions vont de −0,1 % à 0 % pour l’indice global. " + ref(12, 13, 14)),
    cal,
    P("Les prévisions d’inflation proviennent d’aperçus ; elles divergent.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Des emplois en recul, une hausse de taux : la Fed resserre dans un marché du travail qui se rétrécit", "title"),
              Spacer(0, 2),
              P("La Fed décide aujourd’hui, l’inflation tombe jeudi : le calendrier gouverne le marché.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une banque centrale qui relève ses taux le jour où l’emploi recule joue sa crédibilité sur l’inflation. "
                       "<b>Le chiffre des emplois décrit moins un affaiblissement qu’un rétrécissement de l’offre ; c’est ce que la Fed dira de l’énergie et des prix qui décidera.</b> "
                       "Objection : un seul mois d’emploi, révisé de −78 000 sur deux mois, est un signal bruité. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["11/12/2026", "Fin du financement fédéral provisoire (signé le 2/09)", ref(15)],
    ["12/12/2026", "Début d’un éventuel arrêt de l’administration", ref(15)],
    ["17/12/2026", "Réunion de la BCE (selon Morningstar)", ref(17)],
    ["Aujourd’hui", "Aucun fait daté d’Ormuz retrouvé pour décembre", "—"],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Budget : la guerre d’Iran dans le texte", "sub"),
    P("Le financement provisoire signé le 2 septembre expire le 11 décembre. Des démocrates veulent limiter les fonds de la guerre d’Iran dans tout nouveau texte ; "
      "des républicains semblent prêts à accepter certaines limites en échange de crédits pour le Pentagone, dont une demande de 350 Md$ pour reconstituer des munitions. "
      + ref(15, 16) + " Les parlementaires attendent un financement jusqu’en mars ou avril. " + conf("probable")),
    P("Pourquoi cela compte pour les marchés", "sub"),
    P("Un arrêt administratif retarderait des statistiques, déjà faussées par la fermeture précédente, au moment où la Fed lit l’inflation. " + ref(13) +
      " <i>Hypothèse de HUGINN : le risque budgétaire est sous-estimé parce qu’il paraît routinier.</i> " + conf("spéculatif")),
    P("BCE : un marché partagé", "sub"),
    P("Un article de Morningstar évoque 89 % de probabilité d’une hausse de 25 pb le 17 décembre avec un taux à 2,50 % ; un autre annonce plutôt un maintien, avec un taux de 2,00 %. "
      "Les deux niveaux sont incompatibles : HUGINN ne tranche pas et n’a pas lu la BCE. " + ref(17) + " " + conf("spéculatif")),
    P("Ormuz", "sub"),
    P("Aucun fait daté de décembre sur le détroit n’a été retrouvé ; les attaques de pétroliers citées par les recherches datent de mars à octobre.", "body"),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Le budget américain suspendu à la guerre d’Iran", "title"),
              Spacer(0, 2),
              P("Une échéance au lendemain de la Fed : le calendrier politique et le calendrier monétaire se recouvrent.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Les 8-K de Tesla et de SpaceX, le 7 décembre, indiquent que leurs comités spéciaux n’ont pu s’entendre sur les termes, notamment la valorisation ; ils sont dissous et les conseillers congédiés. " + ref(21))
tech1 += qa("2. Quelle taille ?",
            "Des médias avaient évoqué un rapprochement en actions d’environ 3 500 Md$, que la presse disait possible dès décembre. Les chiffres de valorisation en litige n’ont pas été retrouvés. " + ref(21))
tech1 += qa("3. Qui paie ?",
            "Tesla a cédé jusqu’à environ 11,5 % en début de séance (363,26 $), les actions de SpaceX sont restées globalement stables selon un extrait ; l’action Tesla avait monté depuis l’annonce des discussions. " + ref(21, 22))
tech1 += qa("4. Est-ce fini ?",
            "Un extrait souligne qu’il n’est pas certain que les discussions soient définitivement closes ; les deux groupes restent liés par des projets d’IA et des participations. " + ref(21, 22) +
            " <i>Un comité dissous ne tue pas un rapprochement : il en retire seulement le cadre de gouvernance.</i>")
tech1 += qa("5. Pourquoi les comités ?",
            "Les deux groupes sont liés à Elon Musk, et un titre de presse parle de conseils « proches de Musk » : d’où les comités spéciaux. Lecture de HUGINN, non vérifiée dans les dépôts.")
tech1 += qa("6. Que faut-il retenir ?",
            "Que le marché avait déjà payé une partie du rapprochement et que la valeur d’un conglomérat d’IA se décide par une négociation de gouvernance autant que par la technologie. " + conf("spéculatif"))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Tesla et SpaceX renoncent : la valorisation d’un empire d’IA ne se négocie pas", "title"), Spacer(0, 2),
              P("Deux comités spéciaux, aucun accord, et une action Tesla qui avait déjà intégré le rapprochement.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un rapprochement évalué à environ 3 500 Md$ échoue sur le prix, pas sur la stratégie. "
                       "<b>Quand un marché paie d’avance un mariage entre deux groupes d’un même dirigeant, la rupture est un événement de gouvernance, non de technologie.</b> "
                       "Objection : les termes ne sont pas publics ; la rupture peut être tactique. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Aucun conflit d’intérêts avec les sociétés citées n’est connu de HUGINN."),
    P("Ce que l’on sait", "sub"),
    P("Nvidia n’a pas déposé son 10-Q du trimestre clos le 25 octobre dans les délais, après avoir relevé des faiblesses significatives de contrôle interne ; "
      "l’échéance prolongée tombe le 9 décembre. Le 3 décembre, la société a jugé que sa conclusion antérieure sur l’efficacité des contrôles, et l’avis de son auditeur, ne devaient plus être invoqués. " + ref(18, 19, 20)),
    P("L’enquête", "sub"),
    P("Le conseil enquête depuis le 8 novembre sur les liens de Jensen Huang avec un ancien dirigeant de Megaspeed International ; il constate que la direction n’a pas déclaré ces relations comme l’exige la politique de conflits d’intérêts et n’a pas donné « le bon exemple ». "
      "L’enquête touche aussi d’éventuels manquements aux règles d’exportation, et Nvidia réévalue certains envois à Taïwan. " + ref(18, 19, 20)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Nvidia a intérêt à dire que les comptes déjà publiés ne comportent pas d’erreur connue, ce qu’elle affirme ; les investisseurs, eux, veulent savoir si les contrôles ont changé les chiffres. " + ref(19, 20) +
      " <i>Une faiblesse significative n’est pas la preuve d’une erreur : c’est la preuve que l’on ne pouvait pas en être sûr.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["08/11", "Ouverture de l’enquête du conseil", ref(18, 19)],
    ["03/12", "Non-fiabilité de la conclusion de contrôle", ref(18)],
    ["07/12", "Report du 10-Q ; Nvidia −7,1 % (début)", ref(22)],
    ["09/12", "Échéance prolongée du 10-Q", ref(18)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Dates des extraits ; aucun dépôt n’a été lu.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Dépôt sobre</b> : 10-Q déposé sans révision de comptes, faiblesses décrites et corrigées. " + conf("probable")),
         P("<b>B. Nouveau délai</b> : l’enquête empêche le dépôt à temps ; Nvidia demande une dérogation ou s’expose à des sanctions de cotation. " + conf("spéculatif")),
         P("<b>C. Révision</b> : le 10-Q révèle un effet sur les comptes ou sur l’exportation. " + conf("spéculatif")),
         P("<i>À surveiller : le dépôt d’aujourd’hui, le détail des faiblesses, et la publication de Broadcom ce soir (prévision d’IA : 21,7 Md$ attendus). " + "</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nvidia : quand la gouvernance devient un risque d’exploitation", "title"),
              Spacer(0, 2),
              P("Un 10-Q retardé, une enquête sur le PDG et des contrôles jugés défaillants : l’action d’un fournisseur central de l’IA.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un dépôt réglementaire retardé change la nature du risque : <b>de la demande de calcul à la fiabilité de l’information.</b> "
                       "Objection : Nvidia indique n’avoir connaissance d’aucune erreur dans les comptes publiés. "
                       + conf("confirmé") + " pour la chronologie ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste assez solide aujourd’hui. Une hypothèse seulement, à tester avant de construire : la surveillance continue des contrôles et des conflits d’intérêts pour sociétés cotées de taille moyenne."),
    opp("Signal", "Nvidia, l’une des plus grandes capitalisations, a découvert des faiblesses significatives et une relation non déclarée de son PDG ; elle a dû écarter la conclusion de son auditeur. " + ref(18, 19, 20)),
    opp("Idée", "Un outil qui rapproche déclarations de conflits d’intérêts, contrats et flux, et alerte le comité d’audit avant le dépôt réglementaire."),
    opp("Client", "Comités d’audit de sociétés cotées entre quelques centaines de millions et quelques milliards de capitalisation ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Un cas unique ne fait pas un marché ; les cabinets d’audit et les éditeurs de logiciels de conformité occupent déjà le terrain."),
    opp("Ce qui changerait", "Une vague de faiblesses significatives déclarées ; un durcissement des sanctions ; trois comités d’audit prêts à payer un pilote."),
    opp("Prochain test", "Dix entretiens avec des présidents de comités d’audit. Critère d’arrêt : moins de trois cas où l’alerte tardive a coûté cher."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Détecter les conflits d’intérêts avant le régulateur : une niche encore hypothétique", "title"),
              Spacer(0, 2),
              P("L’affaire Nvidia montre le coût d’un contrôle défaillant, pas l’existence d’un marché.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un incident célèbre ne démontre pas qu’un client paiera. "
                       "<b>Le test n’est pas la gravité du cas Nvidia : c’est le nombre de comités d’audit qui, avant l’incident, auraient payé pour le voir venir.</b> "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Une <b>faiblesse significative</b> (<i>material weakness</i>) est une déficience du contrôle interne de l’information financière telle qu’il existe une possibilité raisonnable qu’une anomalie "
      "significative des comptes ne soit pas prévenue ou détectée à temps. C’est une définition générale de la réglementation américaine (SOX, SEC), non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Nvidia déclare de telles faiblesses, ce qui l’a conduite à retarder son 10-Q et à écarter la conclusion de son auditeur sur l’efficacité de ses contrôles. " + ref(18, 20)),
    P("Un exemple chiffré", "sub"),
    P("Si un groupe saisit à la main des remises commerciales dans 40 contrats sans contrôle indépendant, une erreur de 1 % sur 2 Md€ de chiffre d’affaires fausse les comptes de 20 M€ : le contrôle manque, même si aucune erreur n’a eu lieu. "
      "Exemple pédagogique de HUGINN, non lié à des données réelles."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas que les chiffres sont faux : il dit que l’on ne pouvait pas le savoir. Le dépôt d’un 10-Q ne prouve pas non plus que la faiblesse est corrigée."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas l’orientation prospective (8 décembre), l’effet de base (7), le spread de crédit (6), le revenu annualisé (5), l’indice pondéré (4), l’effet d’indexation (3), "
      "le taux neutre (2) ni la prime de terme (1er décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le texte du 10-Q : nature et correction des faiblesses.", "bodyl"),
    P("– L’avis du nouvel auditeur ou la réaction de PwC.", "bodyl"),
    P("– Toute révision de chiffres déjà publiés.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La faiblesse significative : quand on ne peut plus prouver que les comptes sont justes", "title"),
              Spacer(0, 2),
              P("Pourquoi cette expression a pesé sur un titre de plusieurs milliers de milliards.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un contrôle interne se juge à ce qu’il permet de prouver, pas à ce qu’il a empêché. "
                       "<b>Le marché sanctionne l’incertitude sur les comptes avant, parfois sans, la preuve d’une erreur.</b> "
                       "C’est la grille de lecture pour le dépôt d’aujourd’hui.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La hausse de la Fed est dans les prix ; son ton ne l’est pas. " + ref(2, 3), "bodyl"),
    P("– Deux dossiers de gouvernance, Nvidia et Tesla–SpaceX, ont dominé une séance. " + ref(1, 21, 22), "bodyl"),
    P("– L’emploi recule sans que le chômage monte : l’offre de travail se rétrécit. " + ref(10, 11), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mercredi 9 : Fed, 10-Q, Broadcom ; jeudi 10 : CPI ; vendredi 11 : financement fédéral. " + ref(2, 12, 15)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17 (niveau de taux contesté selon les sources) ; suite du dossier Nvidia ; relations Tesla–SpaceX. " + ref(17)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une Fed plus ferme sur 2027 que prévu. " + ref(3, 9) + " " + conf("spéculatif"), "bodyl"),
    P("– Un 10-Q de Nvidia révélant un effet sur les comptes. " + ref(18, 19) + " " + conf("spéculatif"), "bodyl"),
    P("– Un arrêt administratif américain dès le 12. " + ref(15) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un ton de la Fed jugé moins dur que craint. " + ref(4), "bodyl"),
    P("– Des prix du pétrole sous 92 $ qui allègent l’inflation. " + ref(4, 5), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Gouvernance des groupes d’IA. " + ref(18, 21), "bodyl"),
    P("– Le bitcoin entre 42 000 et 48 000 $. " + ref(6, 7, 8), "bodyl"),
    P("– Inflation « faussée » par les données administratives. " + ref(13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Hausse conforme, ton mesuré, 10-Q sobre, Broadcom au-dessus de 21,7 Md$ d’IA",
     "Rebond des valeurs de l’IA"],
    ["B. Surplace", "Hausse conforme, 10-Q limité, CPI conforme",
     "Indices sans direction"],
    ["C. Durcissement", "Pente 2027 dure, CPI chaud, 10-Q problématique, arrêt administratif",
     "Retour de la volatilité ; bitcoin sous 42 000 $"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une journée où la banque centrale et l’IA sont jugées au même moment.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : l’IA est désormais jugée sur sa gouvernance autant que sur sa demande. "
               "<b>Si la Fed, le 10-Q et le CPI tombent ensemble dans le mauvais sens, le marché devra choisir quel choc compte le plus.</b> "
               "Objection : rien n’indique que les trois se produiront ensemble. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "US stocks close lower on Tesla-SpaceX fallout, Nvidia delay", "Anadolu Agency", "séance du 07/12/2026 (déduit) ; date de l’article non lue",
        "https://aa.com.tr/en/economy/us-stocks-close-lower-on-tesla-spacex-fallout-nvidia-delay/4151203", "secondaire", reconstructed=True),
    src(2, "A 94.6% hike probability sets the stage for the Fed and CPI", "CME Group", "04/12/2026 (d’après l’adresse)",
        "https://www.cmegroup.com/videos/2026/12/04/a-94-6-hike-probability-sets-the-stage-for-the-fed-and-cpi-12-.hideRightRail.hideHeader.hideSubnav.hideFooter.hideAddThisExt.html", "primaire", reconstructed=True),
    src(3, "The Hike Is Priced, Clarity Isn't: Why Warsh's Silence Is the Real Year-End Risk", "Mitrade", "07/12/2026 (d’après l’adresse)",
        "https://www.mitrade.com/insights/news/live-news/article-3-2300628-20261207", "secondaire"),
    src(4, "Brent dips 1.4% on Dec 4 as US jobs fall and oil stocks rise", "Nation Thailand", "04/12/2026",
        "https://www.nationthailand.com/news/world/40074290", "secondaire"),
    src(5, "The Week in Oil: Crude Between Surplus Prospects, Middle East Attacks", "Morningstar / Dow Jones", "04/12/2026 (d’après l’adresse)",
        "https://www.morningstar.com/news/dow-jones/202612045861/the-week-in-oil-crude-between-surplus-prospects-middle-east-attacks", "secondaire"),
    src(6, "Price of Bitcoin, 12/07/2026", "Fortune", "07/12/2026 (d’après l’adresse)",
        "https://fortune.com/article/price-of-bitcoin-12-07-2026/", "secondaire", reconstructed=True),
    src(7, "Crypto market December 7, 2026: Bitcoin at $48,300 after AI all-clear, Fed week ahead", "CryptoTicker / CoinStats", "07/12/2026",
        "https://cryptoticker.io/en/crypto-market-december-7-2026/", "secondaire"),
    src(8, "Bitcoin Tumbles Below $42,000 on AI-Driven Encryption Fears", "Bloomberg Tax", "date non lue (5/12 selon un extrait)",
        "https://news.bloombergtax.com/financial-accounting/bitcoin-tumbles-below-42-000-on-ai-driven-encryption-fears", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(9, "What to Expect from the Fed's Last Meeting of 2026", "Morningstar", "décembre 2026 (date non lue)",
        "https://www.morningstar.com/economy/what-expect-feds-last-meeting-2026", "secondaire"),
    src(10, "US job market shrinks as economy loses 6,000 jobs", "Al Jazeera", "04/12/2026 (d’après l’adresse)",
        "https://www.aljazeera.com/amp/economy/2026/12/4/us-job-market-shrinks-as-economy-loses-6000-jobs", "secondaire", reconstructed=True),
    src(11, "US suffers surprise job losses in November, but labor market not unraveling", "Korea Times", "05/12/2026 (d’après l’adresse)",
        "https://www.koreatimes.co.kr/world/20261205/us-suffers-surprise-job-losses-in-november-but-labor-market-not-unraveling", "secondaire"),
    src(12, "Preview: Due December 10 - U.S. November CPI - Gasoline to slip but core rate to remain firm", "Continuum Economics", "décembre 2026",
        "https://continuumeconomics.com/a/709c624a/preview-due-december-10-us-november-cpi-gasoline-to-slip-but-core-rate-to-remain-firm", "secondaire"),
    src(13, "Consumer Price Index Seen Down 0.1% Over Month — Data Week Ahead", "Morningstar / Dow Jones", "04/12/2026 (d’après l’adresse)",
        "https://www.morningstar.com/news/dow-jones/202612046105/consumer-price-index-seen-down-01-over-month-data-week-ahead", "secondaire"),
    src(14, "US week ahead: Fed hike won't solve the inflation problem", "RBC Economics", "décembre 2026 (date non lue)",
        "https://www.rbc.com/en/economics/us-week-ahead/us-week-ahead-fed-hike-wont-solve-the-inflation-problem/", "primaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(15, "Congress faces Dec. 11 deadline to avoid another government shutdown", "WJLA", "début décembre 2026 (date non lue)",
        "https://wjla.com/news/local/story/congress-government-shutdown-deadling-holidays-capitol-hill-extension-funding-gap-givernment-operations-defense-spending-iran-military-washington-dc-local-maryland", "secondaire", reconstructed=True),
    src(16, "Hemp, Iran war, food stamps: what is in play as US Congress weighs mega bill to avert shutdown", "CP24", "07/12/2026 (d’après l’adresse)",
        "https://www.cp24.com/news/world/2026/12/07/hemp-iran-war-food-stamps-what-is-in-play-as-us-congress-weighs-mega-bill-to-avert-shutdown/", "secondaire", reconstructed=True),
    src(17, "ECB Leaves Rates Unchanged, Cites Energy Shock as Inflation Driver as December Hike Moves Into Focus", "Morningstar", "date non lue",
        "https://global.morningstar.com/en-eu/economy/ecb-leaves-rates-unchanged-cites-energy-shock-inflation-driver-december-hike-moves-into-focus", "secondaire"),
]))
G.append(("Technologie et IA", [
    src(18, "Nvidia misses 10-Q deadline after finding 'material weaknesses' in controls", "The Next Web", "décembre 2026 (date non lue)",
        "https://thenextweb.com/news/nvidia-material-weaknesses-10-q-delay-puri-board-investigation", "secondaire"),
    src(19, "Nvidia crisis deepens as material weaknesses in financial controls emerge, delays filing", "SCMP", "décembre 2026 (date non lue)",
        "https://www.scmp.com/tech/big-tech/article/3376975/nvidia-crisis-deepens-material-weaknesses-financial-controls-emerge-delays-filing", "secondaire", reconstructed=True),
    src(20, "Nvidia delays its 10-Q and reports material weaknesses in its financial controls, citing the Huang investigation", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/nvidia-delays-10-q-material-weaknesses", "secondaire"),
    src(21, "Tesla, SpaceX suddenly end mega-merger talks over valuation", "Star Advertiser", "07/12/2026 (d’après l’adresse)",
        "https://www.staradvertiser.com/2026/12/07/breaking-news/tesla-spacex-suddenly-end-mega-merger-talks-over-valuation/", "secondaire", reconstructed=True),
    src(22, "Tesla Down 11.5% in Early Trade: AI News Stocks on Monday", "FourWeekMBA", "07/12/2026",
        "https://fourweekmba.com/ai-stocks-at-the-open-monday-7-dec-movers/", "secondaire"),
    src(23, "What to Watch When Broadcom Reports on Dec. 9", "The Motley Fool", "02/12/2026 (d’après l’adresse)",
        "https://fool.com/investing/2026/12/02/what-to-watch-when-broadcom-reports-on-dec-9", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 9 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : la plupart des sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; la clôture du mardi 8 n’a pas été retrouvée et celle du 7 repose sur une source unique ; "
             "les cours du bitcoin et les prévisions d’inflation divergent selon les sources ; les niveaux de taux de la BCE sont contradictoires ; la définition de la page 9 est générale. "
             "Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
