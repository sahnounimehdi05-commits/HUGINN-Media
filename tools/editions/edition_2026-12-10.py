"""HUGINN Daily Brief — édition n° 018, jeudi 10 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-10.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Jeudi 10 décembre 2026"
ED = "Édition n° 018"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "018")

HEADLINE = ("La Fed relève ses taux à l’unanimité, Broadcom porte sa cible d’IA à 125 Md$ "
            "et Wall Street termine stable : l’inflation de novembre tombe ce matin")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Dernières clôtures : séance du mercredi 09/12 (après la décision de la Fed) ; Broadcom et Nvidia : après-bourse",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("La Fed a relevé son taux de 25 pb, sans dissidence, et son tableau de projections laisse deux hausses en 2027 ; l’indice S&amp;P 500 a effacé une baisse de 1,4 % "
         "pour finir à 7 258,07. Broadcom, dont la hausse d’après-bourse reste à confirmer, relève à 125 Md$ sa cible d’IA pour l’exercice 2027 ; "
         "le Sénat bloque le financement fédéral à la veille de l’échéance."),
    chart=dict(
        title="Variations du mercredi 9 décembre : clôtures, après-bourse et bitcoin",
        note=("Clôtures du 09/12 : S&amp;P 500 +0,01 % (7 258,07), Nasdaq +0,16 % (24 063,38), Dow −0,01 % ; l’échelle arrondit à une décimale. Broadcom : +4,26 % "
              "(329,85 $ contre 316,37 $) et Nvidia : +2,2 % en après-bourse, non des clôtures. Bitcoin : +5,41 % (50 131 $) selon un seul récapitulatif. Pas de photographie."),
        bars=[("Bitcoin, récap. du 09/12", 5.4, RED), ("Broadcom, après-bourse", 4.3, GREY), ("Nvidia, après-bourse", 2.2, GREY),
              ("Nasdaq Composite, clôture", 0.2, RED), ("S&P 500, clôture", 0.0, RED), ("Dow Jones, clôture", 0.0, RED)],
        xmin=-2, xmax=8, step=2),
    big=dict(value="125 Md$",
             label="cible de chiffre d’affaires IA de Broadcom pour l’exercice 2027, contre 115 Md$ auparavant",
             note="Résultats du quatrième trimestre publiés le 09/12 après la clôture ; chiffres relayés par la presse, non lus dans le communiqué."),
    stories=[
        ("Fed : hausse unanime",
         "Hausse de 25 pb, vote 12 contre 0 selon un direct de presse ; Kevin Warsh ne publie toujours pas sa propre projection de taux."),
        ("Broadcom : IA +245 %",
         "Chiffre d’affaires IA de 22,3 Md$ au trimestre, mais des garanties de financement client qui interrogent les analystes."),
        ("Budget : le Sénat bloque",
         "La Chambre a voté 344 contre 74 un financement jusqu’au 19 mars ; le Sénat l’a repoussé 45 contre 50, la date limite est demain."),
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
items += item(1, "La Fed relève son taux de 25 pb, sans dissidence", "Économie", "probable",
              "Selon un direct de Yahoo Finance, le vote est de 12 contre 0 ; le communiqué est ramené à 132 mots et l’« orientation accommodante » a disparu. "
              "Warsh affirme que la pression politique « n’a joué aucun rôle » et ne publie pas de point sur le graphique. La fourchette de 4,00-4,25 % vient d’autres sources. " + ref(6, 7, 8))
items += item(2, "Wall Street termine stable après un creux à −1,4 %", "Marchés", "probable",
              "S&amp;P 500 +0,01 % à 7 258,07 ; Nasdaq +0,16 % à 24 063,38 ; Dow −0,01 %. Les rendements longs ont reculé après la décision ; l’immobilier ancien est au plus bas depuis plus de 16 ans. " + ref(1, 2, 3))
items += item(3, "Broadcom : IA à 22,3 Md$ et cible 2027 relevée", "Technologie", "probable",
              "Chiffre d’affaires du trimestre de 35,4 Md$ ou environ (sources divergentes), BPA de 3,91 $, IA +245 % sur un an ; cible IA 2027 à 125 Md$ ; rachat d’actions jusqu’à 20 Md$. "
              "L’ampleur de la hausse d’après-bourse diffère selon les sources (de +0,6 % à +4,3 %). " + ref(16, 18))
items += item(4, "Nvidia dépose son 10-Q à temps, une assignation s’ajoute", "Technologie", "probable",
              "Le dépôt a été salué (+2,2 % en après-bourse) mais fait état d’une assignation d’un grand jury de la Justice américaine liée à Megaspeed, non révélée jusqu’ici. "
              "Huang doit de nouveau témoigner au Sénat aujourd’hui. Source unique pour la date du dépôt. " + ref(21, 22))
items += item(5, "Financement fédéral : la Chambre vote, le Sénat bloque", "Géopolitique", "probable",
              "Stopgap jusqu’au 19 mars adopté 344 contre 74, sans limite aux fonds de la guerre d’Iran ; une motion de procédure sénatoriale rejetée 45 contre 50. Échéance : vendredi 11. " + ref(12, 13, 14))
items += item(6, "Inflation de novembre : publication ce matin", "Économie", "probable",
              "Consensus : indice global −0,1 % sur un mois, environ +3,7 % sur un an ; cœur +0,2 % à +0,3 %. Le résultat n’était pas encore retrouvé à la rédaction. " + ref(9, 10))
items += item(7, "Cognition à 78 Md$ ; 606 M$ levés par quatre jeunes pousses", "Entrepreneuriat", "probable",
              "Le développeur d’agents de programmation a levé plus de 3 Md$ ; son revenu récurrent annualisé serait passé de 0,9 à plus de 1,4 Md$. Atom Computing a levé 355 M$ (5,9 Md$). " + ref(23, 24))
items += item(8, "Bitcoin : rebond, relevés divergents", "Marchés", "spéculatif",
              "Environ 50 131 $ (+5,41 %) selon un récapitulatif, au-dessus de 48 100 $ selon un autre, en cours de journée. Aucune clôture homogène. " + ref(3, 4))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> la plupart des sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits renvoyés par un moteur de recherche ; aucune source primaire "
          "(Fed, Broadcom, SEC) n’a été lue. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations au lendemain de la hausse de la Fed", "title"),
              Spacer(0, 2),
              P("Jeudi 10 décembre, la Fed a relevé ses taux, Broadcom a publié, et l’inflation de novembre est attendue à 8 h 30 (New York).", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 258,07", "+0,01 %", "Clôture du 09/12 " + ref(1, 2)],
    ["Nasdaq Composite", "24 063,38", "+0,16 %", "Clôture du 09/12 " + ref(1, 2)],
    ["Dow Jones", "n.d.", "−0,01 %", "Clôture du 09/12 " + ref(1)],
    ["Rendement du Trésor à 10 ans", "4,94-4,99 %", "en baisse", "09/12, selon l’heure " + ref(3)],
    ["Brent", "89,70 $", "−1,16 %", "Un récapitulatif, 09/12 " + ref(3, 5)],
    ["Or", "3 780-3 843 $", "hausse modérée", "09/12, sources divergentes " + ref(3, 4, 5)],
    ["Bitcoin", "≈ 50 131 $", "+5,41 %", "09/12, un récapitulatif " + ref(3, 4)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Une séance retournée par la décision", "sub"),
    P("Le S&amp;P 500 a perdu jusqu’à 1,4 % en séance avant de terminer à +0,01 % ; les rendements longs ont reculé après la décision, ce qui a soutenu les valeurs de croissance (Nasdaq +0,16 %). " + ref(1, 2) +
      " <i>Un marché qui absorbe une hausse annoncée et deux autres en projet sans que les taux longs montent signale que l’inflation anticipée n’augmente pas.</i> " + conf("probable")),
    P("Immobilier : le prix du crédit se voit", "sub"),
    P("Les promoteurs ont été sous pression, les taux hypothécaires restant élevés ; les ventes de logements anciens ont atteint leur plus bas niveau depuis plus de 16 ans. " + ref(1)),
    P("Après-bourse : Broadcom et Nvidia", "sub"),
    P("Broadcom a clôturé à 316,37 $ et affichait environ +4 % après les résultats ; l’action reste inférieure de plus d’un tiers à son sommet de juin. Nvidia gagnait 2,2 % après son dépôt. " + ref(16, 21) +
      " Ces mouvements ne sont pas des clôtures. " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Après la Fed, un marché qui ne bouge plus : l’IA reprend la main", "title"),
              Spacer(0, 2),
              P("Les chiffres sont ceux de la clôture du 9 décembre ; ceux du 10 ne sont pas encore connus.", "dek"),
              Spacer(0, 5), mk_table,
              P("Plusieurs récapitulatifs d’agrégateurs ; les niveaux de l’or, du rendement à 10 ans et du bitcoin varient selon l’heure.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un indice qui revient à l’équilibre après un creux de 1,4 % décrit un marché qui avait déjà escompté la hausse. "
                       "<b>Le message n’est pas dans le taux mais dans les rendements longs : ils baissent malgré la promesse de deux hausses de plus.</b> "
                       "Objection : une séance stable ne fait pas une tendance, et le CPI de ce matin peut tout déplacer. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["10 déc.", "CPI de novembre, 8 h 30 NY", "Global −0,1 % ; cœur +0,2-0,3 % " + ref(9, 10)],
    ["10 déc.", "Huang, Sénat bancaire", "Second témoignage " + ref(21)],
    ["11 déc.", "Fin du financement provisoire", "Sénat bloqué " + ref(12, 14)],
    ["17 déc.", "BCE", "Hausse probable " + ref(11)],
], [44, 90, (FULLW - 16) / 2 - 134])

eco_cols = [
    P("La Fed : une hausse unanime sans promesse", "sub"),
    P("La hausse de 25 pb était attendue ; le communiqué a été raccourci à 132 mots et l’« orientation accommodante » supprimée, et le tableau des projections laisse deux hausses en 2027. "
      "Warsh dit que le comité a retiré « une seconde dose d’accommodation », juge l’inflation « élevée » et ne publie pas son propre point. " + ref(6, 7, 8) +
      " <i>Un comité unanime, une prévision de chaîne de hausses et un président qui s’abstient de dessiner sa trajectoire : le signal est plus ferme que la forme.</i> " + conf("probable")),
    P("Pression politique", "sub"),
    P("CNBC rapporte qu’une proche du président Trump a écrit aux gouverneurs pour demander des baisses ; Warsh dit ne pas avoir reçu ce message et que la pression n’a « joué aucun rôle ». " + ref(7, 8) + " " + conf("probable")),
    P("Inflation : un chiffre attendu en baisse", "sub"),
    P("Pour novembre, le consensus est d’un indice global de −0,1 % sur un mois, le premier recul depuis juin, surtout grâce à l’énergie, et d’une hausse annuelle d’environ 3,7 % ; "
      "le cœur est attendu à +0,2 % ou +0,3 % selon les prévisionnistes. Le chiffre n’avait pas été publié dans les sources retrouvées. " + ref(9, 10)),
    cal,
    P("Les prévisions proviennent d’aperçus ; elles divergent légèrement.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Fed resserre sans dissidence ; l’inflation dira si deux hausses de plus sont nécessaires", "title"),
              Spacer(0, 2),
              P("Le CPI de ce matin est le premier test de la trajectoire annoncée hier.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une banque centrale qui supprime son biais accommodant et annonce deux hausses, avec un président qui n’affiche pas sa trajectoire, déplace la discussion du niveau des taux vers sa propre crédibilité. "
                       "<b>Si l’indice des prix recule comme prévu, le marché pourra lire la hausse comme un ajustement ; s’il surprend à la hausse, 2027 devient la cible.</b> "
                       "Objection : un seul mois, énergétique, ne dit presque rien du cœur. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Chambre : stopgap jusqu’au 19/03, 344-74", ref(12, 13)],
    ["09/12/2026", "Sénat : clôture rejetée 45-50 (selon un récit)", ref(14)],
    ["11/12/2026", "Date limite de financement", ref(12)],
    ["17/12/2026", "Réunion de la BCE", ref(11)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Budget : une Chambre unie, un Sénat divisé", "sub"),
    P("La Chambre a adopté par 344 voix contre 74 un financement provisoire jusqu’au 19 mars, avec des dotations annuelles pour les anciens combattants, la construction militaire et le Législatif. "
      "Le texte ne limite pas les fonds de la guerre d’Iran, ce que plusieurs élus demandaient. " + ref(12, 13) + " " + conf("probable")),
    P("Ce que veut le Sénat", "sub"),
    P("Les républicains du Sénat veulent y ajouter des dizaines de milliards d’urgence pour le Pentagone, 12,5 Md$ pour le contrôle aérien, la loi annuelle de défense et un « farm bill » de cinq ans ; "
      "les démocrates ont fait échouer la motion (45 contre 50), faute de connaître le contenu final. Les récits divergent sur le report ou l’échec du vote. " + ref(12, 14, 15)),
    P("Pourquoi cela compte pour les marchés", "sub"),
    P("Un arrêt de l’administration retarderait des statistiques au moment où la Fed lit l’inflation. " +
      "<i>Hypothèse de HUGINN : le texte de la Chambre devient la seule issue sans arrêt, ce qui donne au Sénat un pouvoir de négociation dont il peut se servir une journée.</i> " + conf("spéculatif")),
    P("BCE : hausse attendue le 17", "sub"),
    P("La BCE a laissé son taux à 2,50 % à sa dernière réunion ; la plupart des économistes attendent une hausse en décembre, avec une inflation que DWS voit monter à au moins 4 % dans les prochains mois. " + ref(11) + " " + conf("probable")),
    P("Iran et Ormuz", "sub"),
    P("Aucun fait daté de décembre sur les négociations ou le détroit n’a été retrouvé ; les récits consultés datent d’avril à juillet. Un récapitulatif de marché évoque la poursuite d’attaques de navires près du Golfe. " + ref(5)),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : le budget bloqué au Sénat à un jour de l’échéance", "title"),
              Spacer(0, 2),
              P("La Chambre a voté ; sans accord sénatorial, une partie de l’administration s’arrête samedi.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Quels chiffres ?",
            "Pour le quatrième trimestre de l’exercice 2026, la presse relève un chiffre d’affaires d’environ 35,4 Md$ (un récapitulatif) et un BPA de 3,91 $ contre 3,85 $ attendus ; "
            "l’IA atteint 22,3 Md$ (+245 %) contre 21,3 Md$ attendus ; le trimestre suivant est guidé à environ 38,7 Md$, contre 36,98 Md$ de consensus. " + ref(16, 18))
tech1 += qa("2. Quelle cible ?",
            "La cible IA 2027 passe de 115 à 125 Md$, celle de 2028 reste à 230 Md$ ; un rachat d’actions jusqu’à 20 Md$ est autorisé jusqu’à fin 2027. " + ref(16, 18))
tech1 += qa("3. Pourquoi l’action reste-t-elle basse ?",
            "Elle reste inférieure de plus d’un tiers à son sommet de juin, car les investisseurs doutent de la durée des dépenses d’infrastructure d’IA ; certains analystes saluent un trimestre « au-dessus des attentes ». " + ref(16, 17))
tech1 += qa("4. Quel signal faible ?",
            "Des analystes attirent l’attention sur des garanties de financement de plus de 50 Md$ de baux de baies d’IA, dont une garantie évoquée à 43 Md$ pour un client ; l’analyse détaillée est page suivante. " + ref(17, 19))
tech1 += qa("5. Et la concurrence ?",
            "Le cours, la cible et les marges vont dépendre des clients concentrés dans les grands laboratoires d’IA. Aucune donnée sur la concentration n’a été retrouvée ce jour.")
tech1 += qa("6. Que faut-il retenir ?",
            "Que la demande d’IA se confirme dans les chiffres, mais que le marché regarde désormais qui finance cette demande. " + conf("probable"))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Broadcom relève sa cible d’IA à 125 Md$ : la demande est là, la question est qui la finance", "title"), Spacer(0, 2),
              P("Un trimestre au-dessus des attentes, une action encore loin de son sommet.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un fournisseur qui annonce +245 % d’IA et une action qui reste à plus d’un tiers sous son sommet dit que le marché ne doute plus de la demande mais de son financement. "
                       "<b>La croissance de l’IA se lit désormais autant dans le bilan des fournisseurs que dans leur chiffre d’affaires.</b> "
                       "Objection : les chiffres viennent de reprises de presse ; le communiqué n’a pas été lu. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Aucun conflit d’intérêts avec les sociétés citées n’est connu de HUGINN."),
    P("Ce que l’on sait", "sub"),
    P("Broadcom garantit des paiements de location de baies d’IA : un accord de juin évoqué à environ 29 Md$, un autre d’octobre pouvant atteindre environ 43 Md$ ; "
      "la presse évoque aussi plus de 50 Md$ de financement envisagé pour un autre client. Les montants totaux varient selon les sources et le total de 72 Md$ est un calcul d’un média, non du dépôt. " + ref(17, 19, 20)),
    P("Le mécanisme", "sub"),
    P("En cas de défaut d’un client, Broadcom peut reprendre le bail, revendre les baies au vendeur à prix fixé sous conditions ou organiser une vente. La société juge la probabilité d’un paiement faible. "
      "Elle porte déjà environ 64,9 Md$ de dette pour 19,6 Md$ de trésorerie, selon un média. " + ref(19, 20)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Broadcom a intérêt à présenter ces garanties comme un moyen d’accélérer la demande avec un risque limité ; ses clients, des laboratoires d’IA, ont intérêt à ce que d’autres portent le coût du matériel. " + ref(17, 20) +
      " <i>Un fournisseur qui garantit ceux qui achètent ses puces finance en partie sa propre croissance : le risque ne disparaît pas, il change de bilan.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["juin", "Premier accord, ≈ 29 Md$", ref(19, 20)],
    ["oct.", "Second accord, jusqu’à ≈ 43 Md$", ref(19)],
    ["09/12", "Trimestre ; cible IA 2027 : 125 Md$", ref(16, 18)],
    ["2029", "Plafond hypothétique cité : 370 Md$", ref(20)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Dates et montants des extraits ; aucun dépôt n’a été lu.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Demande tenue</b> : les clients paient, les garanties restent hors du compte de résultat. " + conf("probable")),
         P("<b>B. Ralentissement</b> : un client réduit ses commandes ; Broadcom reprend des baies et doit les revendre. " + conf("spéculatif")),
         P("<b>C. Défaut</b> : sous un défaut de 25 %, une analyse citée chiffre la perte à environ 10,5 Md$ (42 Md$ si tous défaillent). " + ref(20) + " " + conf("spéculatif")),
         P("<i>À surveiller : le détail des engagements dans le dépôt trimestriel, la valeur de revente des baies, et la réaction de Nvidia et d’AMD.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Broadcom : quand le fournisseur garantit le client", "title"),
              Spacer(0, 2),
              P("Des garanties de bail de plusieurs dizaines de milliards, un client concentré et un marché qui regarde le bilan.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un fournisseur qui garantit les paiements de ses clients change la nature du risque : <b>de la demande de puces à la solvabilité des laboratoires d’IA.</b> "
                       "Objection : Broadcom juge faible la probabilité d’un paiement et dispose de mécanismes de revente. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste assez solide aujourd’hui. Une hypothèse seulement, à tester : la valorisation indépendante et la revente de baies d’IA d’occasion, nécessaires si des garanties sont appelées."),
    opp("Signal", "Broadcom garantit des baux de baies d’IA et peut reprendre puis revendre le matériel ; un marché secondaire de baies suppose des prix de référence qui n’existent pas encore. " + ref(17, 19, 20)),
    opp("Idée", "Un service d’évaluation et de courtage de baies d’IA d’occasion pour bailleurs, assureurs et garants : état, âge, valeur résiduelle, logistique de remise en état."),
    opp("Client", "Bailleurs d’équipement, fournisseurs de puces garants et assureurs de crédit ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Aucun défaut n’est constaté ; un marché de l’occasion n’existe que si le matériel perd de la valeur vite et si des défauts surviennent."),
    opp("Ce qui changerait", "Un premier défaut ou une reprise de baux par un fournisseur ; des assureurs proposant des produits de valeur résiduelle ; des écarts de prix visibles entre générations de puces."),
    opp("Prochain test", "Dix entretiens avec bailleurs et assureurs. Critère d’arrêt : moins de trois acteurs prêts à payer pour une valorisation indépendante."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Évaluer et revendre des baies d’IA d’occasion : un marché qui n’existe qu’en cas de défaut", "title"),
              Spacer(0, 2),
              P("Les garanties de Broadcom créent un besoin hypothétique : fixer le prix de baies que personne n’a encore revendues.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un risque nommé n’est pas un marché ouvert. "
                       "<b>Le test n’est pas la taille des garanties : c’est le nombre d’acteurs qui paieraient, avant le premier défaut, pour connaître la valeur de revente.</b> "
                       + conf("spéculatif") + " pour la taille de la niche. Autres signaux du jour : Cognition (78 Md$) et Atom Computing (informatique quantique, 355 M$) montrent des capitaux abondants. " + ref(23, 24), title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>financement par le fournisseur</b> (<i>vendor financing</i>) désigne le cas où le vendeur d’un bien aide son client à l’acheter : prêt, crédit-bail, garantie de loyer ou rachat du matériel en cas de défaut. "
      "C’est une définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Broadcom garantit des baux de baies d’IA pour des clients et peut reprendre le matériel en cas de défaut ; des analystes y voient un risque que le fournisseur porte à la place de ses clients. " + ref(17, 19, 20)),
    P("Un exemple chiffré", "sub"),
    P("Un vendeur garantit 10 Md€ de loyers ; si 25 % des loyers sont défaillants et que le matériel repris se revend à 60 % de sa valeur, la perte est de 2,5 Md€ × 40 % = 1 Md€. "
      "Exemple pédagogique de HUGINN, non lié à des données réelles."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas que le client est insolvable : il dit que le risque de crédit est partagé avec le vendeur, et que les ventes futures dépendent de la capacité du client à se financer."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas la faiblesse significative (9 décembre), l’orientation prospective (8), l’effet de base (7), le spread de crédit (6), le revenu annualisé (5), l’indice pondéré (4), l’effet d’indexation (3), "
      "le taux neutre (2) ni la prime de terme (1er)."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le montant des garanties dans le dépôt trimestriel de Broadcom.", "bodyl"),
    P("– La valeur de revente observée des baies de génération précédente.", "bodyl"),
    P("– La concentration des clients sur quelques laboratoires.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le financement par le fournisseur : quand celui qui vend aide à acheter", "title"),
              Spacer(0, 2),
              P("Pourquoi il compte pour la lecture d’un trimestre à +245 % d’IA.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Une croissance financée par le vendeur ne prouve pas la demande finale : elle prouve la capacité du vendeur à la soutenir. "
                       "<b>La question utile n’est pas combien le fournisseur vend, mais combien il garantit.</b> "
                       "C’est la grille de lecture pour les prochains trimestres de l’IA.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La Fed a relevé son taux sans dissidence et laisse deux hausses en 2027 ; les rendements longs ont pourtant reculé. " + ref(1, 3, 7), "bodyl"),
    P("– L’IA se confirme dans les chiffres de Broadcom, mais le débat porte sur le financement. " + ref(16, 17, 20), "bodyl"),
    P("– Un budget bloqué au Sénat peut s’ajouter au risque d’inflation. " + ref(12, 14), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 10 : CPI, témoignage de Huang ; vendredi 11 : financement fédéral. " + ref(9, 12, 21)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17 ; dépôt trimestriel de Broadcom ; suite des enquêtes sur Nvidia. " + ref(11, 21)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un CPI supérieur aux attentes réveillant la perspective de hausses en 2027. " + ref(9, 10) + " " + conf("spéculatif"), "bodyl"),
    P("– Des garanties de financement qui pèsent sur le bilan de Broadcom. " + ref(19, 20) + " " + conf("spéculatif"), "bodyl"),
    P("– Un arrêt de l’administration dès samedi. " + ref(12, 14) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Une demande d’IA qui se confirme (+245 %). " + ref(16), "bodyl"),
    P("– Un recul de l’énergie qui allège l’inflation. " + ref(9, 10), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Financement et garanties de l’infrastructure d’IA. " + ref(17, 19), "bodyl"),
    P("– Enquêtes autour de Nvidia et Megaspeed. " + ref(21), "bodyl"),
    P("– Levées géantes : Cognition, Atom Computing. " + ref(23, 24), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "CPI en baisse comme prévu, accord budgétaire du Sénat, Broadcom confirme la tenue de la demande",
     "Rendements stables, valeurs d’IA en hausse"],
    ["B. Surplace", "CPI conforme, financement prolongé de justesse",
     "Indices sans direction"],
    ["C. Durcissement", "Cœur de CPI chaud, arrêt administratif, doutes sur le financement de l’IA",
     "Retour de la volatilité ; rendements en hausse"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une banque centrale qui resserre, une IA qui se finance, un budget suspendu.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la question de 2027 n’est plus l’existence de la demande d’IA mais la solidité de ses financeurs. "
               "<b>Si l’inflation force la Fed à tenir ses deux hausses, le coût du financement deviendra la variable centrale de toute la chaîne.</b> "
               "Objection : rien n’indique encore de défaut ni de dégradation. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Nasdaq advances, Dow and S&P 500 end flat as the Fed points to two more hikes in 2027", "TradingView News (Seeking Alpha)", "09/12/2026 (déduit du contenu)",
        "https://www.tradingview.com/news/seekingalpha:9cd80d894094b:0-nasdaq-advances-dow-and-s-p-500-end-flat-as-the-fed-points-to-two-more-hikes-in-2027/", "secondaire"),
    src(2, "S&P 500 ends flat Wednesday as Fed forecast for more rate hikes puts traders on edge: Live updates", "CNBC", "09/12/2026 (adresse datée du 08/12)",
        "https://www.cnbc.com/2026/12/08/stock-market-today-live-updates.html", "secondaire"),
    src(3, "Financial & Forex Market Recap: Dec. 9, 2026", "Babypips", "09/12/2026 (d’après l’adresse)",
        "https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-09", "secondaire", reconstructed=True),
    src(4, "Fed decision day showdown: Bitcoin holds above $48,100 and Gold reclaims $3,802", "FXStreet", "09/12/2026 (d’après l’adresse)",
        "https://www.fxstreet.com/analysis/fed-decision-day-showdown-bitcoin-holds-above-48-100-and-gold-reclaims-3-802-202612091011", "secondaire"),
    src(5, "Gold, Oil and Bitcoin Today (9 December 2026): Fed Decision at 19:00 GMT", "Economies.com", "09/12/2026",
        "https://www.economies.com/investing/commodities/gold/gold-oil-and-bitcoin-today-9-december-2026-fed-decision-at-19-00-gmt-209", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "Fed interest rate decision December 2026: Live updates", "CNBC", "09/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/09/fed-rate-decision-december-2026-live-updates.html", "secondaire"),
    src(7, "Interest rates live updates: Federal Reserve raises rates by 25 basis points, Warsh says he did not receive Trump's email", "Yahoo Finance", "09/12/2026",
        "https://finance.yahoo.com/economy/live/fed-meeting-live-updates-federal-reserve-meets-for-final-interest-rate-decision-of-2026-with-dot-plot-in-focus-153511028.html", "secondaire"),
    src(8, "Here are the five key takeaways from the Fed rate decision and Warsh's press conference", "CNBC", "09/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/09/fed-rate-decision-warshs-press-conference-takeaways.html", "secondaire"),
    src(9, "Consumer Price Index (CPI) for November 2026 is Projected to Rise 3.7% Year-Over-Year", "FactSet Insight", "décembre 2026 (date non lue)",
        "https://insight.factset.com/consumer-price-index-cpi-for-november-2026-is-projected-to-rise-3.7-year-over-year", "secondaire"),
    src(10, "US CPI preview: the 3 numbers that could decide a January Fed hike after Wednesday's move", "investingLive", "09-10/12/2026 (date non lue)",
         "https://investinglive.com/news/us-cpi-preview-the-3-numbers-that-could-decide-a-january-fed-hike-after-wednesday-s-move", "secondaire"),
    src(11, "ECB Leaves Rates Unchanged, Cites Energy Shock as Inflation Driver as December Hike Moves Into Focus", "Morningstar", "date non lue",
         "https://global.morningstar.com/en-eu/economy/ecb-leaves-rates-unchanged-cites-energy-shock-inflation-driver-december-hike-moves-into-focus", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(12, "US House passes stopgap funding bill as government shutdown looms", "Al Jazeera", "09/12/2026 (d’après l’adresse)",
        "https://www.aljazeera.com/news/2026/12/9/us-house-passes-stopgap-funding-bill-as-government-shutdown-looms", "secondaire"),
    src(13, "House passes stopgap to prevent shutdown, fund government through March 19", "The Hill", "09/12/2026 (date non lue)",
        "https://thehill.com/homenews/house/6269240-house-passes-bipartisan-stopgap-measure", "secondaire"),
    src(14, "Senate Democrats block 'shell bill' to fund government, avoid shutdown", "The Hill", "date non lue",
        "https://thehill.com/homenews/senate/6270332-senate-democrats-block-thune-funding-bill/", "secondaire"),
    src(15, "Republicans are on divergent paths as they try to avoid another government shutdown", "NPR", "09/12/2026 (d’après l’adresse)",
        "https://npr.org/2026/12/09/nx-s1-6070659/government-funding-congress-shutdown", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(16, "Broadcom beats on earnings and issues strong guidance as AI chip sales soar 245%", "CNBC", "09/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/09/broadcom-avgo-q4-2026-earnings-report.html", "secondaire"),
    src(17, "'Absolutely Crushes It': Analysts Laud Broadcom's Beat And Raise Quarter, $50B Compute Lease Guarantees Draw Attention", "Yahoo Finance", "09-10/12/2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/absolutely-crushes-analysts-laud-broadcom-023813442.html", "secondaire", reconstructed=True),
    src(18, "Broadcom lifts 2027 AI target to $125B, won't restate $230B", "AI Stock Wire", "décembre 2026 (d’après l’adresse)",
        "https://aistockwire.com/blog/broadcom-avgo-q4-fy2026-earnings-ai-target-125-billion-december-2026", "secondaire", reconstructed=True),
    src(19, "Broadcom's AI Rack Backstop Can Reach $43B, 1.8x Its Cash", "FourWeekMBA", "date non lue",
        "https://fourweekmba.com/ai-broadcoms-ai-rack-backstop-can-reach-43b-1-8x-its-cash/", "secondaire"),
    src(20, "Broadcom's $60 Billion AI Debt Deal Hides a $370 Billion Question Nobody on Wall Street Wants to Answer", "24/7 Wall St.", "24/08/2026 (d’après l’adresse)",
        "https://247wallst.com/investing/2026/08/24/broadcoms-60-billion-ai-debt-deal-hides-a-370-billion-question-nobody-on-wall-street-wants-to-answer/", "secondaire"),
    src(21, "Nvidia's 10-Q signals the Huang investigations are only beginning, with a new subpoena", "investingLive", "décembre 2026 (date non lue)",
        "https://investinglive.com/stocks/nvidia-s-10-q-signals-the-huang-investigations-are-only-beginning-with-a-new-subpoena/", "secondaire"),
    src(22, "Nvidia missed its 10-Q deadline and flagged control weaknesses", "Finimize", "décembre 2026 (date non lue)",
        "https://finimize.com/content/nvidia-missed-its-10-q-deadline-and-flagged-control-weaknesses", "secondaire", reconstructed=True),
    src(23, "AI Coding Startup Cognition Valued at $78 Billion in New Round", "Bloomberg", "03/12/2026 (d’après l’adresse)",
        "https://www.bloomberg.com/news/articles/2026-12-03/ai-coding-startup-cognition-valued-at-78-billion-in-new-round", "secondaire"),
    src(24, "4 AI Startups Raised $606M: Atom Computing Took $355M of It", "FourWeekMBA", "08/12/2026 (selon un extrait)",
        "https://fourweekmba.com/ai-4-ai-startups-raised-606m-atom-computing-took-355m-of-it", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 10 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : la plupart des sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; le CPI du 10 n’était pas retrouvé ; "
             "les résultats de Broadcom et le dépôt de Nvidia ne reposent que sur la presse ; les cours du bitcoin, de l’or et du rendement à 10 ans divergent selon l’heure ; "
             "le vote de 12 contre 0 vient d’un seul direct ; la définition de la page 9 est générale. "
             "Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
