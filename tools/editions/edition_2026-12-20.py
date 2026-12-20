"""HUGINN Daily Brief — édition n° 028, dimanche 20 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-20.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Dimanche 20 décembre 2026"
ED = "Édition n° 028"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "028")

HEADLINE = ("Le Nasdaq gagne 5,5 % sur la semaine ; Anthropic entre lundi dans le Nasdaq-100 après un bond de 13 % vendredi")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Dimanche, marchés fermés : dernières clôtures du vendredi 18/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Vendredi, le S&amp;P 500 a clos à 7 301,33 points (+1,46 %), pour une semaine à +3,33 % ; le Nasdaq a pris 5,51 %. "
         "Lundi 21 décembre, Anthropic entre dans le Nasdaq-100, un événement qui, selon JPMorgan, déclencherait environ 12,7 Md$ d’achats passifs. "
         "Le même jour, la hausse de taux de la Banque du Japon (1,50 %) entre en vigueur."),
    chart=dict(
        title="Variation hebdomadaire, semaine close le 18/12/2026 (%)",
        note=("Clôtures du vendredi 18/12 comparées à celles du 11/12 : Nasdaq Composite +5,51 %, S&amp;P 500 +3,33 %, Dow Jones +1,19 %. "
              "Chiffres d’une dépêche Reuters lue sous forme d’extrait de recherche ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Nasdaq", 5.51, RED), ("S&P 500", 3.33, RED), ("Dow Jones", 1.19, RED)],
        xmin=0, xmax=6, step=1, decimals=2, signed=False),
    big=dict(value="12,7 Md$",
             label="Achats passifs attendus par JPMorgan lors de l’entrée d’Anthropic dans le Nasdaq-100, lundi 21/12",
             note="Estimation d’un seul courtier, rapportée par Reuters ; une autre estimation citée est d’environ 6 Md$."),
    stories=[
        ("Wall Street : une semaine à +3,3 %",
         "S&amp;P 500 à 7 301,33 (+1,46 %), Nasdaq à 24 888,18 (+1,92 %), Dow à 49 574,63 ; Micron perd 6,2 % après ses résultats."),
        ("Anthropic : lundi, l’indice",
         "Entrée au Nasdaq-100 avant l’ouverture du 21/12 ; l’action aurait gagné 12,78 % vendredi (source unique). HUGINN signale un conflit d’intérêts."),
        ("Yen et pétrole : rien de neuf",
         "Dollar autour de 161 yens, Brent près de 90 $ aux dernières données lues ; la décision japonaise s’applique lundi."),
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
items += item(1, "Wall Street : une semaine très haussière", "Marchés", "probable",
              "Clôtures du vendredi 18/12 : S&amp;P 500 7 301,33 (+1,46 %), Nasdaq 24 888,18 (+1,92 %), Dow 49 574,63 (+600,84 points). Sur la semaine : Nasdaq +5,51 %, S&amp;P 500 +3,33 %, Dow +1,19 %. Un volume record d’options (environ 8,3 billions de dollars d’actions) est arrivé à échéance. " + ref(1, 2, 3))
items += item(2, "Anthropic entre lundi au Nasdaq-100", "Technologie", "probable",
              "L’entrée a lieu avant l’ouverture du 21/12, par la règle d’admission rapide des nouvelles sociétés cotées ; l’action aurait gagné 12,78 % vendredi, chiffre d’une seule source. <b>Conflit d’intérêts : voir page 7.</b> " + ref(3, 4, 5, 6))
items += item(3, "Combien d’achats passifs ?", "Marchés", "spéculatif",
              "JPMorgan estime à 12,7 Md$ les achats des fonds indiciels ; une autre estimation citée est d’environ 6 Md$. Les produits qui répliquent l’indice pèsent plus de 800 Md$. " + ref(6, 8))
items += item(4, "Fin du premier blocage des actions", "Marchés", "probable",
              "Le 15/12, jusqu’à 303 millions d’actions (environ 2,2 % du capital) sont devenues vendables ; le titre aurait clôturé à 129,22 $ (+4,9 %) sans vente massive visible, selon plusieurs sources aux chiffres divergents. Prochain déblocage de même taille : 5/01/2027. " + ref(9, 10, 11))
items += item(5, "Micron : deux lectures", "Technologie", "probable",
              "Le titre perd 6,2 % vendredi, l’indice des semi-conducteurs gagne 0,1 %. Reuters cite des freins (contrôles à l’export, Chine, réglementation des centres de données) ; l’édition d’hier retenait la marge brute : les sources ne s’accordent pas sur la cause. " + ref(1, 14))
items += item(6, "Japon : 1,50 % en vigueur lundi", "Économie", "probable",
              "Hausse de 25 points de base décidée le 18/12 par 7 voix contre 2 ; le dollar reste autour de 161 yens aux dernières données lues. Données reprises de l’édition n° 027, sources non rouvertes aujourd’hui. " + ref(14))
items += item(7, "Pétrole : pas de donnée nouvelle", "Géopolitique", "spéculatif",
              "Dernier niveau connu : Brent à 89,66 $ au règlement du jeudi 17/12 (+4 %), après des attaques de pétroliers du Golfe ; rien de daté du 19 ou du 20/12 n’a été retrouvé. " + ref(14))
items += item(8, "Bitcoin : −21 % en décembre", "Marchés", "spéculatif",
              "Le bitcoin aurait perdu environ 21 % en décembre et environ 45 % depuis janvier, quand l’or recule d’environ 14 % sur l’année ; une autre page cite 86 000 $, incompatible avec les autres niveaux. " + ref(12, 13))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Dimanche, les marchés sont fermés : toutes les valeurs sont des clôtures du vendredi 18/12, sauf mention contraire. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant une semaine écourtée par Noël", "title"),
              Spacer(0, 2),
              P("Dimanche 20 décembre : les actions américaines ont fini la semaine en force, et Anthropic fait son entrée dans l’indice vedette de la Bourse technologique.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 301,33", "+1,46 %", "Clôture vendredi 18/12 ; semaine +3,33 % " + ref(1, 2)],
    ["Nasdaq Composite", "24 888,18", "+1,92 %", "Clôture vendredi 18/12 ; semaine +5,51 % " + ref(1, 2)],
    ["Dow Jones", "49 574,63", "+1,23 %", "Clôture vendredi 18/12 ; semaine +1,19 % " + ref(1, 2)],
    ["Micron", "—", "−6,2 %", "Clôture vendredi 18/12 " + ref(1, 2)],
    ["Anthropic (ANT)", "—", "+12,78 %", "Clôture vendredi 18/12, source unique " + ref(3)],
    ["Brent", "89,66 $", "+4 %", "Règlement jeudi 17/12, repris de l’édition 027 " + ref(14)],
    ["Bitcoin", "≈ 46 000 $", "−21 % (déc.)", "Mi-décembre, instantané, sources divergentes " + ref(12, 13)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Une semaine à contre-courant de la précédente", "sub"),
    P("La semaine précédente (close le 11/12), le S&amp;P 500 avait perdu environ 3,2 % et le Dow 3,5 %, avec le Nasdaq à −2,5 %, d’après un résumé de presse ; la suivante efface l’essentiel de la baisse du S&amp;P 500, qui repart de 7 066,17. Une telle oscillation en deux semaines indique un marché sensible aux nouvelles plus qu’à une tendance. " + ref(1, 2, 15) + " " + conf("probable")),
    P("Vendredi des options", "sub"),
    P("Le vendredi 18 a combiné l’échéance trimestrielle des options sur actions, sur indices et des contrats à terme : environ 8,3 billions de dollars d’actions concernés, un record selon la dépêche. Ces jours-là, les volumes et les cours sont influencés par les couvertures des teneurs de marché. " + ref(1) + " " + conf("spéculatif")),
    P("Micron et les semi-conducteurs", "sub"),
    P("Micron a cédé 6,2 % après ses résultats, quand l’indice des semi-conducteurs progressait de 0,1 %. Selon Reuters, la société a mentionné les contrôles à l’exportation, la faiblesse en Chine et la réglementation des centres de données ; l’édition précédente avait mis en avant des marges jugées au plafond. Les deux explications ne s’excluent pas ; aucune n’a été vérifiée dans le communiqué. " + ref(1, 2, 14) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le Nasdaq prend 5,5 % en une semaine, le marché paie l’IA mais trie les valeurs", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : vendredi 18 décembre ; les marchés rouvrent lundi 21.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. Les niveaux de Brent et du bitcoin sont plus anciens que les indices.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une semaine à +5,5 % pour le Nasdaq après une semaine à −2,5 % ne dit pas la direction : <b>elle dit que le marché réagit à des événements ponctuels, dont l’entrée d’une valeur géante à l’indice, plus qu’à un scénario économique.</b> "
                       "Objection : les chiffres hebdomadaires viennent d’un seul résumé. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["09/12", "Fed : hausse de 25 pb, fourchette 4,00–4,25 %", "Source unique " + ref(12)],
    ["18/12", "Banque du Japon : 1,50 %, vote 7-2", "Édition 027 " + ref(14)],
    ["21/12", "Entrée en vigueur du taux japonais", "Édition 027 " + ref(14)],
    ["23/12", "PCE de novembre (États-Unis), 14 h 30 Paris", "Édition 027 " + ref(14)],
], [40, 150, (FULLW - 16) / 2 - 190])

eco_cols = [
    P("Tokyo : la hausse s’applique lundi", "sub"),
    P("La Banque du Japon a relevé son taux de 1,25 % à 1,50 % le 18 décembre, le plus haut niveau depuis 1995, par 7 voix contre 2 ; le relèvement entre en vigueur le 21. Le dollar valait environ 161 yens après la décision. Ces éléments sont repris de l’édition n° 027 ; nous n’avons retrouvé aucun fait nouveau daté du week-end. " + ref(14) + " " + conf("probable")),
    P("États-Unis : la Fed a relevé, le PCE arrive", "sub"),
    P("Un article indique que la Fed a relevé ses taux de 25 points de base le 9 décembre, à 4,00–4,25 %, et que le bitcoin a perdu environ 21 % en décembre pendant que l’or gagnait environ 2 % ; ces deux chiffres viennent d’une même page. Le PCE de novembre, l’indicateur d’inflation que la Fed suit de près, sort mercredi 23 à 14 h 30 (Paris). " + ref(12, 14) + " " + conf("spéculatif")),
    P("Le bitcoin, indicateur de liquidité ?", "sub"),
    P("Une autre page indique −45 % depuis janvier pour le bitcoin et −14 % pour l’or ; une troisième cite 86 000 $, un niveau incompatible. Les écarts montrent qu’aucun prix de cryptoactif n’est établi sans une cotation datée à l’heure. " + ref(12, 13) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une semaine de pause entre la Banque du Japon et le PCE américain", "title"),
              Spacer(0, 2),
              P("Peu de données nouvelles ce dimanche : l’attention se porte sur lundi et mercredi.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand un week-end ne livre aucune donnée, <b>le calendrier devient l’information : une décision japonaise qui s’applique, un indicateur d’inflation américain, un jeudi écourté.</b> "
                       "Objection : les taux de la Fed et les prix du bitcoin reposent sur des sources uniques. "
                       + conf("probable") + " pour les dates ; " + conf("spéculatif") + " pour les niveaux de prix.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09–10/12/2026", "Ukraine, États-Unis et Européens discutent de la suite des pourparlers avec la Russie", ref(16, 17)],
    ["17/12/2026", "Au moins huit pétroliers touchés en 24 h ; Brent +4 % à 89,66 $", ref(14)],
    ["18/12/2026", "L’IRGC annonce une « nouvelle phase » de contrôle d’Ormuz", ref(14)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Golfe : un dossier sans fait nouveau", "sub"),
    P("Les dernières données lues, reprises de l’édition n° 027, font état d’au moins huit pétroliers frappés le jeudi 17 de Bassora à Fujairah, et d’une annonce des Gardiens de la révolution sur une « nouvelle phase » de contrôle du détroit d’Ormuz. Aucune source datée du 19 ou du 20 décembre n’a été retrouvée : nous ne pouvons dire si les attaques ont continué. " + ref(14) + " " + conf("probable")),
    P("Ukraine : des pourparlers à trois", "sub"),
    P("Le 9 décembre, selon Reuters repris par la presse, des responsables ukrainiens, américains et européens ont discuté de la manière de poursuivre les négociations avec la Russie, de garanties de sécurité et de reconstruction ; l’émissaire américain Jared Kushner a prévenu que de « sérieuses difficultés » demeuraient. Aucune avancée n’est indiquée dans les extraits lus. " + ref(16, 17) + " " + conf("probable")),
    P("Ce que cela implique pour les prix", "sub"),
    P("Un conflit qui ne produit pas de nouvelle donnée en fin de semaine laisse les prix à la merci de la première attaque : le pétrole garde sa prime de risque sans qu’aucun volume manquant ne soit prouvé. <i>Lecture de HUGINN, non sourcée.</i> " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Un week-end sans fait nouveau dans le Golfe, des pourparlers ukrainiens sans percée", "title"),
              Spacer(0, 2),
              P("Les informations lues datent de jeudi pour le pétrole et du 9–10 décembre pour l’Ukraine.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Les récits de guerre sont des affirmations de parties au conflit.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Nasdaq a annoncé qu’Anthropic (ticker ANT) rejoindra le Nasdaq-100 avant l’ouverture du lundi 21 décembre 2026. Une source indique que le titre a gagné 12,78 % vendredi ; nous n’avons pas retrouvé cette variation ailleurs. " + ref(3, 4, 5) + " " + conf("spéculatif"))
tech1 += qa("2. Comment une société si récente y entre-t-elle ?",
            "Par la règle d’admission rapide des sociétés nouvellement cotées ; les sources divergent sur son critère exact (quinze séances de cotation pour l’une, test de capitalisation après sept séances pour l’autre). " + ref(5, 8) + " " + conf("spéculatif"))
tech1 += qa("3. Quel parcours boursier ?",
            "Cotation au Nasdaq le 19 novembre 2026, prix d’introduction de 83 $, 980 millions d’actions vendues pour 81,3 Md$ ; record à 121,04 $ le 3 décembre. " + ref(4, 7) + " " + conf("probable"))
tech1 += qa("4. Et le déblocage du 15 décembre ?",
            "Jusqu’à 303 millions d’actions pouvaient être vendues, environ 2,2 % du capital ; le titre aurait fini à 129,22 $ (+4,9 %), alors que le S&amp;P 500 reculait de 1,3 % ce jour-là ; un autre récit parle d’un gain de 5,5 % en séance, chiffres approximatifs. " + ref(9, 10, 11) + " " + conf("probable"))
tech1 += qa("5. Et les autres acteurs de l’IA ?",
            "Un fil d’actualité du 15/12 rapporte qu’OpenAI dit ne pas viser une « auto-amélioration récursive » complète et qu’Anthropic plaide pour des organismes de contrôle indépendants de la sécurité ; ce fil n’a pas été ouvert. " + ref(18) + " " + conf("spéculatif"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Un indice sert de point d’achat obligé pour des centaines de produits ; l’entrée d’un titre dont le flottant vient de s’ouvrir teste la capacité du marché à absorber à la fois des acheteurs passifs et des vendeurs libérés. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Anthropic au Nasdaq-100 : ce que l’on sait avant lundi", "title"), Spacer(0, 2),
              P("Entrée dans l’indice, déblocage des actions, record boursier : trois événements en moins de trois semaines.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Une entrée à l’indice n’est pas une opinion sur l’entreprise : <b>c’est un mécanisme d’achat obligé, dont la taille se compare à celle des ventes qu’il rencontre.</b> "
                       "Objection : les montants viennent d’estimations de courtiers, non de Nasdaq. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action fait l’objet de cette page. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés et des mécanismes généraux. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Entrée au Nasdaq-100 lundi 21/12 ; estimation d’achats passifs de 12,7 Md$ selon JPMorgan (une autre estimation : environ 6 Md$) ; produits indiciels de plus de 800 Md$ ; déblocage de 303 millions d’actions le 15/12 puis d’un volume équivalent le 5/01/2027. " + ref(6, 8, 9, 10)),
    P("Le mécanisme", "sub"),
    P("Les fonds qui répliquent l’indice doivent détenir le titre à hauteur de son poids : ils achètent au moment de l’entrée, qu’ils jugent ou non la valeur chère. Le précédent cité est celui de SpaceX, dont l’action aurait perdu près de 7 % le jour de son entrée en juillet : l’achat est connu à l’avance et peut déjà être dans le cours. " + ref(6, 8) + " " + conf("probable")),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un courtier qui chiffre une demande de 12,7 Md$ nourrit l’idée d’un soutien ; les vendeurs récemment libérés ont intérêt à une demande forte pour sortir ; la société souligne un statut d’indice de référence. Aucun de ces acteurs n’a été interrogé ici. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Prix d’introduction (19/11)", "83 $ ; 980 M d’actions", ref(4, 7)],
    ["Record de clôture (03/12)", "121,04 $", ref(7)],
    ["Déblocage du 15/12", "≈ 303 M d’actions (2,2 %)", ref(9, 10)],
    ["Achats passifs estimés", "12,7 Md$ (JPM) ; ≈ 6 Md$", ref(6, 8)],
], [96, (FULLW - 16) / 2 - 146, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : un ordre de grandeur", "sub"),
         P("<i>Calcul HUGINN : 303 millions d’actions à 129,22 $ représentent environ 39 Md$, trois fois les 12,7 Md$ attendus des fonds indiciels. L’achat passif est donc loin de compenser, à lui seul, un déblocage ; il ne tient que si d’autres acheteurs suivent.</i>"),
         P("Trois scénarios pour lundi", "sub"),
         P("<b>A. Absorption</b> : la demande passive est absorbée sans heurt. " + conf("spéculatif")),
         P("<b>B. Vente sur la nouvelle</b> : le titre baisse comme SpaceX en juillet. " + conf("spéculatif")),
         P("<b>C. Pression différée</b> : le marché attend le 5/01/2027. " + conf("spéculatif")),
         P("<i>À surveiller : l’ouverture de lundi, les volumes, le déblocage du 5 janvier.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Entrée à l’indice et déblocage : qui achète, qui vend, à quel prix ?", "title"),
              Spacer(0, 2),
              P("Les 12,7 milliards d’achats passifs attendus se comparent à près de 39 milliards d’actions devenues vendables.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Les flux passifs sont <b>prévisibles, donc déjà reflétés dans le cours : leur effet réel dépend de ce qui reste d’imprévu, c’est-à-dire de la vente des actionnaires libérés.</b> "
                       "Objection : nous ignorons combien de ces actions ont été réellement vendues ou conservées. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune opportunité assez solide aujourd’hui : les signaux du jour sont financiers (indices, blocages d’actions), non des besoins d’entreprises ou de ménages."),
    opp("Piste 1", "Un suivi des calendriers de déblocage d’actions de sociétés introduites en Bourse : l’information est publique (prospectus) et déjà offerte par des services financiers ; HUGINN n’y voit pas de différenciation. " + ref(9, 10)),
    opp("Piste 2", "Des produits indexés sur les introductions récentes : métier de gestionnaires réglementés, et zone de conseil en investissement que HUGINN écarte."),
    opp("Piste 3", "Un outil de lecture des flux passifs pour petits gérants : le besoin n’est pas démontré, et les chiffres sont des estimations contradictoires. " + ref(6, 8)),
    opp("Risque", "Construire sur un événement ponctuel, dont l’effet est probablement déjà dans les cours."),
    opp("Prochain test", "Si une piste doit être reprise : interroger dix petits gérants sur ce qu’ils paieraient aujourd’hui pour un tel suivi ; moins de trois réponses positives : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : trois pistes écartées", "title"),
              Spacer(0, 2),
              P("Un dimanche de marchés fermés ne produit pas de besoin nouveau, et dire qu’il n’y a rien vaut mieux qu’en fabriquer un.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Chercher une opportunité chaque jour pousse à <b>prendre un thème boursier pour un marché ; la différence tient à ce qu’un client accepte de payer.</b> "
                       "Les pistes ont été écartées sur appréciation de HUGINN, non chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>effet d’indice</b> désigne la variation de cours d’une action liée à son entrée dans un indice (ou à sa sortie), qui oblige les fonds indiciels à acheter (ou à vendre) pour reproduire sa composition. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Anthropic entre lundi dans un indice suivi par des produits de plus de 800 Md$ ; l’estimation d’achats va de 6 à 12,7 Md$ selon les courtiers. Le précédent de SpaceX en juillet (environ −7 % le jour de l’entrée) rappelle que le sens de l’effet n’est pas garanti. " + ref(6, 8)),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si un indice pèse 1 000 Md$ et qu’une valeur y entre avec un poids de 1 %, les fonds qui le répliquent doivent détenir 10 Md$ de cette valeur, achetés en un jour ou deux."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas le prix : si l’entrée est annoncée des semaines avant, des arbitragistes ont déjà acheté, et la hausse peut être faite avant le jour J. Les données sur ce point restent incomplètes."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni un jugement sur la qualité de l’entreprise, ni le déblocage d’actions d’un introduit (« lock-up ») qui, lui, augmente l’offre."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le volume échangé à la clôture de l’avant-veille et à l’ouverture.", "bodyl"),
    P("– L’écart de cours entre l’annonce et le jour de l’entrée.", "bodyl"),
    P("– Le calendrier des déblocages d’actions.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’effet d’indice : quand l’entrée à l’indice crée une demande obligée", "title"),
              Spacer(0, 2),
              P("Pourquoi une valeur peut monter, ou baisser, le jour où elle devient un composant d’indice.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("L’effet d’indice rappelle qu’un prix s’explique parfois <b>par ce que certains sont tenus de faire, non par ce qu’ils pensent</b> : les fonds indiciels n’évaluent pas, ils répliquent. "
                       "Reste que l’effet net dépend de l’offre qui lui fait face.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une semaine à +5,5 % ne fait pas une tendance après une semaine à −2,5 %. " + ref(1, 15), "bodyl"),
    P("– Un flux passif est connu et chiffré à l’avance ; il se compare à l’offre libérée. " + ref(6, 9), "bodyl"),
    P("– Un week-end sans donnée n’est pas un week-end sans risque. " + ref(14), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 21 : entrée d’Anthropic au Nasdaq-100 et taux japonais à 1,50 % ; mercredi 23 à 14 h 30 (Paris) : PCE de novembre ; jeudi 24 : séance écourtée ; vendredi 25 : fermeture habituelle de Noël. " + ref(6, 14)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("5 janvier 2027 : nouveau déblocage d’environ 303 millions d’actions ; prochaine décision de la Fed : un article cite 80 % de chances d’une hausse le 27 janvier. " + ref(9, 14)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une vente sur la nouvelle après l’entrée à l’indice. " + ref(6, 8) + " " + conf("spéculatif"), "bodyl"),
    P("– Un PCE plus fort que prévu qui relance les taux longs. " + ref(14) + " " + conf("spéculatif"), "bodyl"),
    P("– Une reprise des attaques de navires dans le Golfe. " + ref(14) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide aujourd’hui (page 8). " + conf("spéculatif"), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– L’absorption des actions de nouveaux introduits. " + ref(9, 10), "bodyl"),
    P("– La divergence entre actions de l’IA et bitcoin. " + ref(12, 13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Séance calme", "Demande passive absorbée, volumes réduits avant Noël",
     "Indices stables, titres d’IA sans choc"],
    ["B. Vente sur la nouvelle", "Entrée à l’indice déjà dans le cours, ventes des actionnaires libérés",
     "Repli de la valeur, contagion limitée aux introduits récents"],
    ["C. Choc extérieur", "PCE élevé ou nouvelle attaque dans le Golfe",
     "Taux longs ou Brent en hausse, pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des actions au plus haut de semaine, un événement d’indice lundi, un jeudi écourté.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché a retrouvé l’appétit pour l’IA, mais <b>la semaine qui s’ouvre testera surtout sa capacité à absorber l’offre de titres nouveaux, plus que la demande qu’il affiche.</b> "
               "La donnée à attendre est le PCE du 23 décembre. "
               "Objection : plusieurs chiffres reposent sur des sources uniques. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Stocks close higher for third day but Micron weighs on chip rally", "Investing.com (Reuters)", "18/12/2026",
        "https://www.investing.com/news/stock-market-news/equities-climb-in-broad-rally-but-micron-warning-weighs-on-semis-5095535", "secondaire"),
    src(2, "Stocks close higher for third day but Micron weighs on chip rally", "KTWB (Reuters)", "18/12/2026",
        "https://ktwb.com/2026/12/18/equities-climb-in-broad-rally-but-micron-warning-weighs-on-semis/", "secondaire"),
    src(3, "US Stock Trends (December 19): U.S. Stocks Conclude With Three Consecutive Gains, Nasdaq Rises Nearly 2%, Anthropic Surges…", "TechFlow", "19/12/2026 (d’après l’adresse)",
        "https://www.techflowpost.com/en-US/article/36272/us-stocks-dec-19-three-day-rally-nasdaq-up-1-92-anthropic-jumps-13-micron-falls-6", "secondaire", reconstructed=True),
    src(12, "Bitcoin Falls 21% in December While Gold Rises Amid Fed Rate Hike", "KuCoin News", "décembre 2026 (date non lue)",
        "https://www.kucoin.com/news/flash/bitcoin-falls-21-in-december-while-gold-rises-amid-fed-rate-hike", "secondaire"),
    src(13, "Bitcoin down about 45% in 2026 as gold slides roughly 14%", "Crypto Briefing", "décembre 2026 (date non lue)",
        "https://cryptobriefing.com/bitcoin-down-45-percent-2026-gold-14/", "secondaire"),
    src(15, "How major US stock indexes fared Friday, 12/11/2026", "La Nación (AP)", "11/12/2026 (d’après l’adresse)",
        "https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-friday-12112026-nid11122026/", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(14, "HUGINN Daily Brief, édition n° 027 du 19/12/2026 (Banque du Japon, yen, Brent, calendrier du PCE)", "HUGINN", "19/12/2026",
        "https://huginn-media.netlify.app", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(16, "Ukraine, US and Europe weigh peace talks with Russia", "Al Jazeera", "10/12/2026",
        "https://aljazeera.com/news/2026/12/10/ukraine-us-and-europe-weigh-peace-talks-with-russia", "secondaire"),
    src(17, "Ukraine, US and European negotiators discuss further peace talks, security guarantees", "The Star", "10/12/2026",
        "https://www.thestar.com.my/news/world/2026/12/10/ukraine-us-and-european-negotiators-discuss-further-peace-talks-security-guarantees", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(4, "Anthropic stock surges as AI giant wins Nasdaq-100 spot", "The News International", "décembre 2026 (date non lue)",
        "https://www.thenews.com.pk/latest/1426317-anthropic-stock-surges-as-ai-giant-wins-nasdaq-100-spot", "secondaire"),
    src(5, "Anthropic to join tech heavyweights Nasdaq 100 index on Dec 21", "Business Today Malaysia", "12/12/2026 (d’après l’adresse)",
        "https://www.businesstoday.com.my/2026/12/12/anthropic-to-join-tech-heavyweights-nasdaq-100-index-on-dec-21/", "secondaire", reconstructed=True),
    src(6, "Anthropic to Join Nasdaq 100, Paving Way for Passive Fund Buying", "Bloomberg Government / Bloomberg Tax", "décembre 2026 (date non lue)",
        "https://news.bgov.com/artificial-intelligence/anthropic-to-join-nasdaq-100-at-annual-index-review", "secondaire"),
    src(7, "Anthropic Stock Hits a Record as It Gets Fast-Tracked Into the Nasdaq-100", "24/7 Wall St.", "04/12/2026",
        "https://247wallst.com/investing/2026/12/04/anthropic-stock-hits-a-record-as-it-gets-fast-tracked-into-the-nasdaq-100/", "secondaire"),
    src(8, "Anthropic shares rise as Nasdaq-100 inclusion is scheduled for December 21 under Fast Entry rule", "Finviz", "décembre 2026 (d’après l’adresse)",
        "https://finviz.com/news/430113/anthropic-shares-rise-as-nasdaq-100-inclusion-is-scheduled-for-december-21-under-fast-entry-rule", "secondaire", reconstructed=True),
    src(9, "Anthropic falls 3.5% overnight as 303M-share lockup release nears and rival OpenAI model wins praise", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/anthropic-falls-ahead-of-lockup-expiry/", "secondaire"),
    src(10, "Anthropic shares hit record high as first 303M-share lock-up expires without selloff", "Quantumrun", "décembre 2026 (d’après l’adresse)",
        "https://www.quantumrun.com/anthropic-shares-hit-record-high-as-first-303m-share-lock-up-expires-without-selloff/", "secondaire", reconstructed=True),
    src(11, "Anthropic’s lockup expiry puts its hot IPO to the test", "Finimize", "décembre 2026 (d’après l’adresse)",
        "https://finimize.com/content/anthropics-lockup-expiry-puts-its-hot-ipo-to-the-test", "secondaire", reconstructed=True),
    src(18, "AI news: models, safety, OpenAI, Anthropic (live, 15/12/2026)", "Fox News", "15/12/2026 (d’après l’adresse)",
        "https://www.foxnews.com/live-news/ai-news-models-safety-openai-anthropic-12-15-26.amp", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 20 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; l’annonce de Nasdaq, le prospectus d’Anthropic et les communiqués de Micron et de la Banque du Japon n’ont pas été lus ; "
             "la variation de +12,78 % d’Anthropic vendredi, la décision de la Fed du 9/12 et les prix du bitcoin reposent sur des sources uniques ou divergentes ; "
             "les données du Japon, du yen, du Brent et du calendrier du PCE sont reprises de l’édition n° 027 sans nouvelle vérification ; "
             "aucun fait daté du 19 ou du 20 décembre n’a été retrouvé pour le Golfe ; la définition de la page 9 est générale. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
