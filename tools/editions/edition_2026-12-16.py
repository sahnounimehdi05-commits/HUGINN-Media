"""HUGINN Daily Brief — édition n° 024, mercredi 16 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-16.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mercredi 16 décembre 2026"
ED = "Édition n° 024"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "024")


HEADLINE = ("Wall Street perd 1,3 % malgré Oracle : l’inflation à la production relance le pari "
            "d’une hausse en janvier, et Nvidia suspend des puces vers la Chine")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mercredi matin, avant l’ouverture européenne : dernière clôture américaine = mardi 15/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Mardi, le Dow Jones a cédé 1,62 % à 47 713,51 et repasse sous son niveau de début d’année ; le S&amp;P 500 a perdu 1,30 % malgré un Oracle en hausse de près de 10 %. "
         "Un indice des prix à la production sous-jacent à 4,9 % sur un an nourrit les paris sur la Fed ; la BCE est attendue en hausse jeudi. "
         "Nvidia aurait suspendu quatre puces destinées à la Chine."),
    chart=dict(
        title="Variation des indices américains le mardi 15 décembre (clôture, %)",
        note=("Clôtures du 15/12 : Dow Jones −1,62 %, S&amp;P 500 −1,30 %, Nasdaq Composite −0,87 %. "
              "Points publiés par Yahoo/AP, Motley Fool et The Company Chronicle ; pourcentages recoupés par HUGINN. Pas de photographie."),
        bars=[("Dow Jones", -1.62, RED), ("S&P 500", -1.30, RED), ("Nasdaq Composite", -0.87, RED)],
        xmin=-2, xmax=2, step=1),
    big=dict(value="4,9 %",
             label="Indice des prix à la production sous-jacent, sur un an (contre 4,7 % auparavant), +0,4 % sur un mois ; publié mardi 15/12",
             note="Extraits de récapitulatifs ; mois de référence non précisé."),
    stories=[
        ("Wall Street : Dow −1,62 %, S&amp;P −1,30 %",
         "Le Dow passe sous son niveau de fin 2025 ; tous les secteurs reculent malgré Oracle (+9,9 %)."),
        ("Oracle : +38 % de ventes, −24,4 Md$ de trésorerie",
         "Le cloud progresse de 80 %, mais la dépense d’équipement dépasse de loin les flux d’exploitation."),
        ("Nvidia : quatre puces suspendues vers la Chine",
         "Le titre cède 3,6 % vers 119 $, soit environ −19 % en décembre, avant l’audition du ministre du Commerce jeudi."),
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
items += item(1, "Wall Street : cinquième baisse du Dow", "Marchés", "probable",
              "Clôtures du 15/12 : S&amp;P 500 6 893,46 (−1,30 %), Dow 47 713,51 (−1,62 %), Nasdaq 23 106,43 (−0,87 %) ; le S&amp;P 500 perd environ 2,4 % sur la semaine selon un récapitulatif. " + ref(1, 2, 3))
items += item(2, "Prix à la production : 4,9 % sur un an", "Économie", "probable",
              "L’indice sous-jacent a gagné 0,4 % sur un mois ; un récapitulatif chiffre à 82,7 % la probabilité d’une hausse de la Fed en janvier selon CME FedWatch. " + ref(2, 3, 9))
items += item(3, "Oracle : un trimestre bruyant", "Technologie", "probable",
              "Ventes de 22,1 Md$ (+38 %), cloud +80 % à 14,3 Md$, flux de trésorerie disponible de −24,4 Md$ ; le titre gagne près de 10 % à la clôture. " + ref(7, 8))
items += item(4, "Nvidia suspend des puces vers la Chine", "Technologie", "probable",
              "Selon un compte rendu attribué à Reuters, quatre puces autorisées à la vente en Chine sont suspendues ; le titre perd 3,6 % vers 119 $. " + ref(18, 19, 20))
items += item(5, "BCE : hausse attendue jeudi 17", "Économie", "probable",
              "Consensus : +25 points de base, à 2,75 % pour le taux de dépôt, troisième hausse de 2026 ; le marché l’a déjà intégrée, l’attention se porte sur mars. " + ref(9, 10, 11))
items += item(6, "Ormuz : Téhéran pose ses conditions", "Géopolitique", "probable",
              "Le ministre iranien dit que le détroit rouvrirait en deux jours si Washington respecte l’accord d’Islamabad ; Washington nie toute négociation. " + ref(13, 14, 16))
items += item(7, "Or, bitcoin, pétrole : repères inégaux", "Marchés", "spéculatif",
              "Or autour de 3 700 $ l’once (3 695 à 3 726 selon les sources), bitcoin sous 45 000 $ ; dernier Brent daté : 85,06 $ le 11/12. " + ref(4, 5, 6))
items += item(8, "Capital-risque : 180 M$ et 500 M$", "Entrepreneuriat", "probable",
              "All Purpose lève 180 M$ ; Exa aurait levé 500 M$ à 7 Md$ de valorisation (date de la levée non lue). " + ref(22, 23))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Mercredi matin, les marchés américains sont fermés depuis mardi soir : les chiffres sont ceux du 15/12. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant la décision de la BCE", "title"),
              Spacer(0, 2),
              P("Mercredi 16 décembre : l’inflation à la production éclipse Oracle, Nvidia glisse vers un plus bas annuel.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "6 893,46", "−1,30 %", "Clôture du 15/12 " + ref(1, 2, 3)],
    ["Nasdaq Composite", "23 106,43", "−0,87 %", "Clôture du 15/12 " + ref(1, 2, 3)],
    ["Dow Jones", "47 713,51", "−1,62 %", "Clôture du 15/12 " + ref(1, 2, 3)],
    ["Rendement 10 ans US", "≈ 4,83 %", "—", "15/12, intraday, source unique " + ref(4)],
    ["Or", "≈ 3 700 $", "—", "15/12, 3 695 à 3 726 selon sources " + ref(4)],
    ["Bitcoin", "≈ 44 600-44 955 $", "—", "15/12, séance, sources divergentes " + ref(5)],
    ["Brent", "85,06 $", "−5,68 %", "Vendredi 11/12, contrat à terme " + ref(6)],
], [96, 78, 56, FULLW - 230])

mk_cols = [
    P("Un recul large, une seule valeur épargnée", "sub"),
    P("Mardi, le S&amp;P 500 a perdu 91,12 points à 6 893,46, le Dow 786,04 points à 47 713,51 et le Nasdaq 202,32 points à 23 106,43 ; tous les secteurs du S&amp;P 500 ont reculé, d’après un récapitulatif. Le Dow se retrouve environ 0,7 % sous son niveau de fin 2025 et enchaîne une cinquième baisse. " + ref(1, 2, 3) + " " + conf("probable")),
    P("La cause avancée : les prix à la production", "sub"),
    P("Les récapitulatifs attribuent la baisse à un indice des prix à la production sous-jacent de +0,4 % sur un mois et +4,9 % sur un an (4,7 % auparavant), qui ravive la crainte d’une hausse de la Fed en janvier ; l’euro a baissé le même jour. " + ref(2, 3, 9) +
      " Les mêmes textes évoquent aussi la chute de Nvidia et celle du pétrole, qui a pesé sur l’énergie ; ces explications sont celles des commentateurs. " + conf("probable")),
    P("Ce qui manque", "sub"),
    P("Les clôtures de l’Europe et de l’Asie, le cours de l’euro-dollar, le Russell 2000 et le rendement du 10 ans en clôture n’ont pas été retrouvés avec date et heure fiables. Nous ne les publions pas. Le Brent est celui de vendredi."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Oracle bondit, l’indice recule : la production passe avant l’IA", "title"),
              Spacer(0, 2),
              P("Mercredi matin, avant l’ouverture : les chiffres sont ceux de la dernière clôture américaine, le mardi 15 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire. L’or, le bitcoin et le rendement viennent de sources secondaires qui divergent.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un titre qui gagne 10 % le jour où l’indice perd 1,3 % dit que <b>le marché ne punit plus l’IA en bloc : il trie, et c’est la facture de crédit qui commande.</b> "
                       "Objection : un jour d’indicateur chaud fausse la comparaison, et les explications sont celles de récapitulatifs. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["15 déc.", "Prix à la production sous-jacents : 4,9 % sur un an", "Récapitulatifs " + ref(2, 9)],
    ["17 déc.", "BCE : +25 pb attendus (dépôt à 2,75 %)", "Aperçus de presse " + ref(9, 10, 11)],
    ["17 déc.", "Audition du ministre du Commerce, Sénat", "Un seul compte rendu " + ref(19)],
    ["janv.", "Fed : réunion citée pour une hausse possible", "Date non relue"],
], [48, 126, (FULLW - 16) / 2 - 174])

eco_cols = [
    P("Une inflation qui ne cède pas", "sub"),
    P("L’indice des prix à la production hors alimentation et énergie a accéléré à 4,9 % sur un an, contre 4,7 %, avec +0,4 % sur un mois ; un récapitulatif chiffre à 82,7 % les chances d’une hausse de la Fed en janvier selon CME FedWatch. " + ref(2, 3, 9) +
      " Le dollar s’est raffermi face à l’euro sur ces perspectives de Fed. " + ref(12) + " D’après notre édition du 15/12, la fourchette de la Fed est de 4,00-4,25 % depuis le 9 décembre ; non revérifié aujourd’hui. " + conf("probable")),
    P("L’Europe et le test de jeudi", "sub"),
    P("La BCE devrait relever son taux de dépôt de 25 points de base à 2,75 %, une troisième hausse en 2026 après un cycle commencé en juin ; l’inflation de la zone euro était de 3,7 % en novembre. Le marché a déjà intégré le geste : le vrai test est le message sur mars. " + ref(9, 10, 11) + " " + conf("probable")),
    P("Les avis divergent", "sub"),
    P("Selon un texte cité, Deutsche Bank attend que la BCE reste à 2,75 % en 2027 ; d’autres économistes y voient la dernière hausse du cycle. Un autre texte évoque une hausse possible de la Banque d’Angleterre jeudi, que nous n’avons pas pu recouper. " + ref(10, 11) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Les prix à la production font monter la tension avant la BCE", "title"),
              Spacer(0, 2),
              P("Une inflation industrielle de 4,9 % rend les hausses de taux plus difficiles à arrêter.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Des prix à la production qui accélèrent signifient que <b>les coûts des entreprises montent avant d’atteindre les étiquettes : la Fed ne peut pas encore parier sur la fin du cycle.</b> "
                       "Objection : cet indice est volatil et les marges peuvent absorber une partie du choc. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["07/12/2026", "États-Unis : un pétrolier qui forçait le blocus est neutralisé", ref(15)],
    ["15/12/2026", "Iran : plan écrit, réouverture en deux jours si Washington agit d’abord", ref(13, 14)],
    ["15/12/2026", "Iran : sept conditions écrites avant toute réouverture", ref(16)],
    ["15/12/2026", "Washington : le blocus aurait laissé l’Iran sans pétrole en mer", ref(17)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Deux logiques qui ne se rencontrent pas", "sub"),
    P("Mardi à Accra, le ministre iranien Abbas Araghchi a dit que Téhéran rouvrirait le détroit d’Ormuz sous deux jours si les États-Unis respectent l’accord d’Islamabad, avec un plan écrit où Washington agit d’abord. " + ref(13, 14) + " " + conf("probable")),
    P("Washington nie toute négociation", "sub"),
    P("Le président américain a dit qu’il n’y avait pas de discussions ; un porte-parole iranien a confirmé qu’aucune négociation n’était en cours, la seule piste active étant un cadre de passage sûr discuté avec Oman. Le ministre du Trésor soutient que le blocus a laissé l’Iran sans pétrole en mer. " + ref(16, 17) + " " + conf("probable")),
    P("Les conditions de Téhéran", "sub"),
    P("Le président du Parlement iranien aurait fixé une liste de préconditions, dont la levée des sanctions pétrolières et la fin des menaces militaires ; un autre responsable parle de sept conditions écrites. Les récits divergent sur leur liste exacte. " + ref(16) + " " + conf("spéculatif")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait fiable daté du 15/12 sur l’Ukraine, la Chine ou le commerce international n’a été retrouvé ; le budget américain, voté jusqu’au 19 mars selon l’édition du 15/12, n’a pas été revérifié. HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz : un plan écrit à Téhéran, aucune négociation à Washington", "title"),
              Spacer(0, 2),
              P("Chacun demande à l’autre d’agir le premier ; le pétrole reste le thermomètre.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Selon un compte rendu attribué à Reuters, Nvidia a dit à ses clients chinois qu’elle suspendait l’expédition de quatre puces d’IA dont la vente reste autorisée par les contrôles à l’exportation. " + ref(18, 20) + " " + conf("probable"))
tech1 += qa("2. Quelle réaction du cours ?",
            "L’action a clôturé à environ 119,2 $, en baisse de 3,6 %, après un plus bas sur 52 semaines ; elle aurait perdu près de 19 % en décembre, après −5,5 % le 10/12 sur le risque d’amendes. " + ref(18, 19, 20) + " " + conf("probable"))
tech1 += qa("3. Quel contexte politique ?",
            "Devant la commission bancaire du Sénat, Jensen Huang aurait indiqué que des ordinateurs équipés de ses processeurs avaient été acheminés en contrebande vers la Chine ; des élus rédigent un texte plus strict. " + ref(21) + " " + conf("spéculatif"))
tech1 += qa("4. Que surveiller jeudi ?",
            "Le ministre du Commerce, Howard Lutnick, doit s’exprimer jeudi 17 devant la même commission sur les restrictions d’exportation ; la date n’est donnée que par un compte rendu. " + ref(19) + " " + conf("spéculatif"))
tech1 += qa("5. Oracle change-t-il la donne ?",
            "Oracle a rapporté 22,1 Md$ de ventes (+38 %) et gagné près de 10 % à la clôture : la demande d’IA n’est pas remise en cause, mais le financement l’est (page suivante). " + ref(7, 8) + " " + conf("probable"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Une puce suspendue vers la Chine est du chiffre d’affaires qui s’en va, et une politique d’exportation incertaine. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Nvidia : quatre puces suspendues et un plus bas annuel", "title"), Spacer(0, 2),
              P("Après le 10-Q du 10 décembre, la pression passe de la comptabilité à la politique d’exportation.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Les enquêtes de la semaine dernière visaient le passé ; <b>la suspension vers la Chine touche le chiffre d’affaires à venir, et c’est elle qui explique le plus bas annuel.</b> "
                       "Objection : la suspension peut être temporaire et repose sur un seul récit relayé. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la durée.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Les sujets du jour ne concernent ni Anthropic ni un autre éditeur d’outils utilisés par HUGINN. HUGINN n’a aucun conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("Pour le trimestre clos le 30 novembre, Oracle annonce 22,1 Md$ de ventes (+38 %), un cloud en hausse de 80 % à 14,3 Md$, un flux de trésorerie disponible de −24,4 Md$ et une dette d’environ 135 Md$ ; il attend environ −5 Md$ au second semestre de l’exercice. " + ref(7, 8)),
    P("Le mécanisme", "sub"),
    P("Le flux disponible est la trésorerie d’exploitation moins les dépenses d’équipement. Avec environ 31 Md$ de dépenses (ordre de grandeur donné par un récapitulatif), la trésorerie d’exploitation approcherait 6,6 Md$ : <i>calcul HUGINN, à confirmer</i>. Chaque dollar de croissance est financé par la dette. " + ref(8)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La direction a intérêt à parler de croissance du cloud et de retour à un flux positif en 2028 ; les créanciers, à la qualité des contrats ; les vendeurs à découvert, à la dette. Les versions divergent : un texte parle d’un gain de 1 % après séance, un autre de près de 10 % à la clôture. " + ref(7, 8) +
      " <i>Les chiffres de croissance sont solides ; la solidité du financement est la vraie question.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Ventes du trimestre", "22,1 Md$ (+38 %)", ref(8)],
    ["Cloud", "14,3 Md$ (+80 %)", ref(8)],
    ["Flux de trésorerie disponible", "−24,4 Md$", ref(7, 8)],
    ["Dette", "≈ 135 Md$", ref(8)],
], [88, (FULLW - 16) / 2 - 138, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Le cloud paie</b> : les contrats se convertissent en flux et le cycle d’investissement se referme. " + conf("spéculatif")),
         P("<b>B. Le crédit se resserre</b> : la dette à 135 Md$ rencontre des taux plus hauts, les projets ralentissent. " + conf("spéculatif")),
         P("<b>C. Le client flanche</b> : un acheteur majeur d’IA révise ses engagements. " + conf("spéculatif")),
         P("<i>À surveiller : l’émission de dette d’Oracle, les rendements, la décision de la BCE et la réaction de ses clients.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Oracle : la croissance qui consomme plus de cash qu’elle n’en produit", "title"),
              Spacer(0, 2),
              P("Le marché récompense le cloud mais ne dit pas combien de temps il financera le déficit.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le marché paie la croissance d’Oracle, mais <b>le prix du crédit décidera qui peut encore se permettre de croître à perte de trésorerie.</b> "
                       "Objection : un seul trimestre ne fait pas un modèle, et les contrats portent aussi du revenu futur. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Une piste de B2B à prouver : aider les PME industrielles à indexer leurs prix sur l’indice des prix à la production. Demande plausible, marché non démontré."),
    opp("Signal", "L’indice des prix à la production sous-jacent est à 4,9 % sur un an, au-dessus de l’inflation des étiquettes ; les coûts montent plus vite que les prix. " + ref(2, 9)),
    opp("Idée", "Un service qui rédige et suit des clauses de révision de prix liées à un indice publié, pour que le fournisseur répercute la hausse sans renégocier chaque contrat."),
    opp("Client", "Sous-traitants et PME industrielles qui facturent à prix fixe et achètent à prix variable ; décideur : le directeur financier ou le dirigeant."),
    opp("Concurrence", "Cabinets juridiques et logiciels de gestion de contrats offrent déjà des modèles de clauses ; la valeur de la niche serait le suivi automatique des indices. <i>Appréciation HUGINN, non sourcée.</i>"),
    opp("Risque", "Les indices américains de production n’indexent pas les achats d’une PME européenne : il faudrait utiliser des indices locaux ; un client n’accepte pas toujours une clause."),
    opp("Prochain test", "Interroger dix directeurs financiers de sous-traitants : combien ont déjà une clause d’indexation et qui paie le suivi ? Moins de trois réponses positives : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Indexer les contrats sur les prix : une demande plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Quand les coûts montent plus vite que les prix, la clause de révision devient un produit.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Le capital-risque continue d’affluer vers l’IA (All Purpose, 180 M$ ; Exa, 500 M$ à 7 Md$ selon un cabinet d’avocats) " + ref(22, 23) + ", <b>mais l’opportunité du jour est ailleurs : dans l’outil banal qui protège la marge de ceux qui paient l’inflation.</b> "
                       "Le test à retenir est la volonté de payer, non l’intérêt du sujet. "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>indice des prix à la production</b> (PPI) mesure l’évolution des prix que les producteurs reçoivent pour leurs biens et services, avant leur arrivée chez le consommateur. Sa version « sous-jacente » exclut l’alimentation et l’énergie, plus volatiles. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Mardi, l’indice sous-jacent a accéléré à 4,9 % sur un an, et le marché a immédiatement revu à la hausse la probabilité d’un resserrement de la Fed en janvier. " + ref(2, 3, 9) +
      " Un coût de production qui monte se répercute souvent, avec retard, sur les prix à la consommation."),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si un fabricant paie son acier 4,9 % plus cher qu’il y a un an et que l’acier pèse 40 % de son coût, ses coûts augmentent de près de 2 points ; s’il ne peut relever ses prix, sa marge diminue d’autant."),
    P("Ce que l’indice n’explique pas", "sub"),
    P("Il ne dit pas si la hausse sera répercutée sur le consommateur ou absorbée par les marges, ni si elle durera. Il est aussi plus volatil que l’indice des prix à la consommation."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni l’indice des prix à la consommation (ce que paie le ménage), ni l’inflation sous-jacente de l’édition du 11/12 : le PPI s’observe en amont de la chaîne."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les prochains indices de prix à la consommation, pour voir la transmission.", "bodyl"),
    P("– La marge des entreprises dans les résultats trimestriels.", "bodyl"),
    P("– Le message de la BCE sur mars, jeudi.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’indice des prix à la production : l’inflation vue depuis l’usine", "title"),
              Spacer(0, 2),
              P("Ce que paient les entreprises avant que le consommateur le voie.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un indice de production qui accélère est un message envoyé en amont : <b>la pression existe avant d’apparaître dans les prix de détail.</b> "
                       "Reste que sa transmission est incertaine et inégale selon les secteurs.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un indicateur d’amont peut peser plus qu’un bon résultat d’entreprise. " + ref(2, 7), "bodyl"),
    P("– La croissance de l’IA se juge désormais à son financement. " + ref(8), "bodyl"),
    P("– La politique d’exportation pèse sur le chiffre d’affaires des puces. " + ref(18, 19), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 17 : BCE attendue en hausse ; audition du ministre du Commerce sur les exportations. " + ref(9, 19)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Réunion de la Fed de janvier, citée dans les pronostics ; message de la BCE sur mars ; échéance budgétaire américaine du 19 mars 2027 (édition du 15/12, non revérifiée). " + ref(2, 10)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une hausse de la Fed en janvier plus probable. " + ref(2, 3) + " " + conf("probable"), "bodyl"),
    P("– Une restriction d’exportation plus large visant Nvidia. " + ref(19, 21) + " " + conf("spéculatif"), "bodyl"),
    P("– Un blocage durable à Ormuz. " + ref(13, 16) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Indexation des contrats sur les prix (page 8). " + ref(2, 9) + " " + conf("spéculatif"), "bodyl"),
    P("– Des valeurs d’IA triées par leur trésorerie, non par leur récit. " + ref(8), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les coûts industriels avant les prix de détail. " + ref(9), "bodyl"),
    P("– Le financement par dette des centres de calcul. " + ref(8), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "BCE mesurée, prix à la production en repli, Ormuz plus calme",
     "Rebond des valeurs technologiques"],
    ["B. Surplace", "Hausse BCE attendue, message neutre, Fed attentiste",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Inflation persistante, restriction visant Nvidia, ton dur des banques centrales",
     "Baisse des valeurs d’IA ; crédit plus cher"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des coûts qui montent, une IA financée à crédit, un détroit qui reste fermé aux promesses.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : l’IA fait face à trois tests : le coût du crédit, la politique d’exportation et le prix des intrants. "
               "<b>Un excellent trimestre, comme celui d’Oracle, ne suffit plus à éloigner le doute sur le financement.</b> "
               "Objection : une partie des sources est indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Tuesday 12/15/2026", "AP via Yahoo Finance", "15/12/2026",
        "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-211621873.html", "secondaire"),
    src(2, "Stock Market Today, Dec. 15: Oracle’s Gains Aren’t Enough to Overcome Sticky Inflation Data", "Motley Fool", "15/12/2026",
        "https://www.fool.com/coverage/stock-market-today/2026/12/15/stock-market-today-dec-15-oracle-s-surge-isn-t-enough-to-overcome-sticky-inflation-data/", "secondaire"),
    src(3, "Stocks close lower: Dow drops 786 points, and the Dow and Nasdaq are now down for 2026", "The Company Chronicle", "15/12/2026",
        "https://thecompanychronicle.com/story/stocks-close-dow-nasdaq-negative-for-2026-december-15-2026", "secondaire"),
    src(4, "Stock Market today, December 15, 2026: Dow Erases 2026 Gains as Oracle’s Rally Fails to Lift Wall Street, Gold at $3,695", "Eurasia Business News", "16/12/2026",
        "https://eurasiabusinessnews.com/2026/12/16/stock-market-today-december-15-2026-dow-erases-2026-gains-as-oracles-rally-fails-to-lift-wall-street-gold-at-3695/", "secondaire"),
    src(5, "Crypto market December 15, 2026: Bitcoin slips below $45,000", "CryptoTicker", "15/12/2026",
        "https://cryptoticker.io/en/crypto-market-december-15-2026", "secondaire"),
    src(6, "Oil price dip, tech bounce lift market sentiment", "RTTNews", "11/12/2026 (d’après l’extrait)",
        "https://www.rttnews.com/3722643/oil-price-dip-tech-bounce-lift-market-sentiment.aspx?type=cm", "secondaire", reconstructed=True),
    src(7, "Oracle pops 10% as analysts applaud earnings momentum", "CNBC", "15/12/2026",
        "https://www.cnbc.com/2026/12/15/oracle-stock-earnings.html", "secondaire"),
    src(8, "Oracle Cloud Up 80% as Free Cash Flow Hits Negative $24.4B", "Implicator.ai", "décembre 2026 (date non lue)",
        "https://www.implicator.ai/oracle-reports-q2-revenue-up-38-yoy-22-1b-cloud-revenue-up/", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(9, "Euro edges higher after mixed US PPI data, ECB decision looms", "FXStreet", "15/12/2026 (d’après l’adresse)",
        "https://fxstreet.com/news/euro-edges-higher-after-mixed-us-ppi-data-ecb-decision-looms-202612151453", "secondaire", reconstructed=True),
    src(10, "ECB set to close tumultuous year with third rate hike", "Khaleej Times", "décembre 2026 (date non lue)",
        "https://www.khaleejtimes.com/business/ecb-set-to-close-tumultuous-year-with-third-rate-hike-2", "secondaire"),
    src(11, "European macro, 11 December 2026", "MUFG Research", "11/12/2026 (d’après l’adresse)",
        "https://www.mufgresearch.com/macro/european-macro-11-december-2026/", "secondaire", reconstructed=True),
    src(12, "Euro drops as hawkish Fed outlook supports US Dollar", "FXStreet", "16/12/2026 (d’après l’adresse)",
        "https://fxstreet.com/news/euro-drops-as-hawkish-fed-outlook-supports-us-dollar-202612160106", "secondaire", reconstructed=True),
]))
G.append(("Géopolitique et stratégie", [
    src(13, "Iran’s Araghchi says Hormuz will reopen in two days if US honours Islamabad deal", "3news", "15/12/2026 (d’après l’extrait)",
        "https://3news.com/news/world/araghchi-hormuz-reopen-two-days-islamabad-deal", "secondaire"),
    src(14, "Iran offers to reopen Strait of Hormuz within 48 hours if US honours Islamabad agreement: Abbas Araghchi", "24NewsHD", "16/12/2026",
        "https://24newshd.tv/16-Dec-2026/iran-offers-reopen-strait-hormuz-within-48-hours-us-honours-islamabad-agreement-abbas-araghchi", "secondaire"),
    src(15, "U.S. says it disabled tanker trying to run Iran blockade as Hormuz talks stall", "CNBC", "07/12/2026",
        "https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html", "secondaire"),
    src(16, "Iran Sets Seven Written Conditions for Reopening Strait of Hormuz: how 8 outlets framed it", "Newscord", "15/12/2026 (d’après l’adresse)",
        "https://newscord.org/article/iran-sets-seven-written-conditions-for-reopening-strait-of-hormuz--Story_20261215_SignFirstSailLatera5a04d83", "secondaire", reconstructed=True),
    src(17, "US claims Iran left with no oil at sea as Hormuz proposal still on table", "Shipping Telegraph", "décembre 2026 (date non lue)",
        "https://shippingtelegraph.com/shipping-reports/us-claims-iran-left-with-no-oil-at-sea-as-hormuz-proposal-still-on-table/", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(18, "Nvidia Stock (NVDA) Falls 3.6% on Reports of China Chip Halt (Dec 15)", "HeyGoTrade", "15/12/2026",
        "https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-16-2026/", "secondaire"),
    src(19, "Nvidia stock is down 19% in December: could its latest China move make things worse?", "Invezz", "15/12/2026",
        "https://invezz.com/sg/news/2026/12/15/nvidia-stock-is-down-19percent-in-december-could-its-latest-china-move-make-things-worse/", "secondaire"),
    src(20, "Nvidia Drops 3.59% as China Export Fears Deepen", "Chip Dispatch", "15/12/2026 (d’après l’adresse)",
        "https://chipdispatch.com/articles/nvidia-slides-3-59-to-119-18-as-china-export-fears-deepen", "secondaire", reconstructed=True),
    src(21, "Nvidia Stock Falls After Jensen Huang Gets Grilled by Senate Committee Members", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/technology/ai/articles/nvidia-stock-falls-jensen-huang-120706225.html", "secondaire"),
    src(22, "All Purpose Debuts With $180 Million to Build Safe, Capable, and Efficient Collective Intelligence", "GlobeNewswire", "15/12/2026",
        "https://www.globenewswire.com/news-release/2026/12/15/3421527/0/en/all-purpose-debuts-with-180-million-to-build-safe-capable-and-efficient-collective-intelligence.html", "primaire"),
    src(23, "Latham & Watkins Advises Exa in US$500 Million Series D at US$7 Billion Valuation", "Legal Desire", "décembre 2026 (date non lue)",
        "https://legaldesire.com/latham-watkins-advises-exa-in-us500-million-series-d-at-us7-billion-valuation/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 16 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les clôtures européennes et asiatiques, "
             "l’euro-dollar, le rendement du 10 ans en clôture et la décision de la Banque d’Angleterre n’ont pas été retrouvés ; le Brent est celui du 11/12 ; "
             "la fourchette de la Fed vient de l’édition du 15/12 ; l’audition du 17/12 et le recours de Nvidia reposent sur un seul récit ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
