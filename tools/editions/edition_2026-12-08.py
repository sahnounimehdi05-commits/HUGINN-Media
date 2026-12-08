"""HUGINN Daily Brief — édition n° 016, mardi 8 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-08.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mardi 8 décembre 2026"
ED = "Édition n° 016"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "016")

HEADLINE = ("Fed mercredi, Broadcom en test, Nvidia sous pression : "
            "la semaine où l’IA doit rassurer, et F5 qui paie 700 M$ pour sécuriser ses agents")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Clôture du lundi 7/12 non retrouvée : dernières clôtures du vendredi 04/12 ; contrats à terme du lundi matin",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("À la veille de la décision de la Fed, les contrats à terme américains reculaient lundi (−0,15 % pour le S&amp;P 500, −0,70 % pour le "
         "Nasdaq selon un extrait de presse) après le décrochage des valeurs de l’IA vendredi. Nvidia doit déposer son 10-Q d’ici mercredi, "
         "Broadcom publie le même soir ; F5 annonce le rachat de Zenity pour environ 700 M$."),
    chart=dict(
        title="Clôtures du vendredi 4 décembre et contrats à terme du lundi 7 décembre (variations)",
        note=("Clôtures du 04/12 : édition n° 013 (S&amp;P 500 −1,47 %, Nasdaq Composite −2,37 %, Dow −0,77 %). Contrats à terme du lundi 7 matin "
              "(extraits de presse, non datés à l’heure près) : S&amp;P 500 −0,15 %, Nasdaq −0,70 % ; ce ne sont pas des clôtures. Séance du 7 non retrouvée. Pas de photographie."),
        bars=[("Nasdaq Composite, clôture 04/12", -2.4, RED), ("S&P 500, clôture 04/12", -1.5, RED), ("Dow, clôture 04/12", -0.8, RED),
              ("Nasdaq, contrats à terme, lun. 07/12", -0.7, GREY), ("S&P 500, contrats à terme, lun. 07/12", -0.15, GREY)],
        xmin=-3, xmax=0, step=1),
    big=dict(value="94,6 %",
             label="probabilité d’une hausse de 25 pb de la Fed mercredi 9 décembre, selon un outil de contrats à terme cité par la presse",
             note="Probabilité de marché rapportée par un extrait, non une prévision de HUGINN ; décision non encore prise."),
    stories=[
        ("Fed : hausse presque acquise",
         "Après le maintien d’octobre (3,75-4 %, deux voix pour une hausse), le marché attend le ton de Kevin Warsh plus que le quart de point."),
        ("Nvidia, Broadcom : l’IA au test",
         "Broadcom a perdu 7,8 % vendredi ; Nvidia doit déposer son 10-Q retardé d’ici mercredi."),
        ("F5 rachète Zenity",
         "Environ 700 M$ pour une start-up de sécurité des agents d’IA : le contrôle des agents devient un produit."),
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
items += item(1, "Fed : hausse de 25 pb quasi acquise mercredi", "Économie", "probable",
              "La Fed décide mercredi 9 décembre avec de nouvelles projections. Un outil de contrats à terme cité par un extrait donnait environ 94,6 % de "
              "probabilité d’une hausse de 25 pb. Elle avait maintenu 3,75-4 % en octobre (10 voix contre 2, Cook et Hammack pour une hausse). " + ref(1, 2, 6, 7))
items += item(2, "Contrats à terme : repli lundi", "Marchés", "probable",
              "Lundi, les contrats sur le S&amp;P 500 reculaient d’environ 0,15 % et ceux du Nasdaq de 0,70 %, selon un extrait de presse ; ce sont des contrats, "
              "non des clôtures. La clôture du lundi 7 n’a pas été retrouvée. " + ref(1, 2))
items += item(3, "Broadcom : −7,8 % vendredi, résultats mercredi", "Technologie", "probable",
              "Broadcom a clôturé à 317,18 $ vendredi après une baisse d’environ 7,8 % avec l’ensemble de l’IA ; il publie mercredi après la clôture, "
              "le jour de la Fed. " + ref(1, 2))
items += item(4, "Nvidia : un 10-Q retardé, attendu d’ici mercredi", "Technologie", "spéculatif",
              "Un extrait indique que Nvidia a jusqu’à mercredi pour déposer son 10-Q, retardé en raison de « faiblesses significatives » du contrôle interne, "
              "et que l’action a perdu environ 2 500 Md$ de capitalisation depuis son pic d’octobre. Source unique, non lue en entier. " + ref(2))
items += item(5, "F5 rachète Zenity pour environ 700 M$", "Technologie", "confirmé",
              "F5 annonce l’acquisition de Zenity, spécialiste de la sécurité des agents d’IA (plus de 50 clients, surtout de grandes entreprises). "
              "Le montant exclut des actions pour les salariés. Clôture et feu vert réglementaire non précisés. " + ref(12, 13, 14, 15))
items += item(6, "Inflation de novembre : jeudi 10", "Économie", "probable",
              "Aucun consensus daté de 2026 n’a été retrouvé aujourd’hui ; HUGINN ne reprend pas ceux de l’édition précédente. Le chiffre sort jeudi 10 décembre. " + ref(3))
items += item(7, "Bitcoin : lourde baisse en début de semaine", "Marchés", "spéculatif",
              "Environ 51 156 $ le 4 décembre à 6 h (heure de New York) selon Fortune ; un extrait évoque 44 500 $ puis 41 000 $ le 5, non recoupé. Aucun cours du 7 ou 8. " + ref(10, 11))
items += item(8, "Budget et Ormuz : rien de nouveau retrouvé", "Géopolitique", "probable",
              "L’échéance fédérale du 11 décembre est reprise de l’édition n° 015 ; aucune page nouvelle n’a pu être lue. Dernier prix du Brent retrouvé : environ 97 $ début septembre. " + ref(16))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> la plupart des sites n’ont pas pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de recherche ; aucune source primaire "
          "(Fed, Broadcom, Nvidia) n’a été lue. Aucune clôture du lundi 7 n’a été retrouvée. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant la décision de la Fed", "title"),
              Spacer(0, 2),
              P("Mardi 8 décembre, la clôture de lundi n’a pas été retrouvée : cette édition décrit des attentes et des contrats, "
                "pas des clôtures.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500, contrats à terme", "—", "≈ −0,15 %", "Lun. 07/12, contrats " + ref(1, 2)],
    ["Nasdaq, contrats à terme", "—", "≈ −0,70 %", "Lun. 07/12, contrats " + ref(1, 2)],
    ["Hausse de 25 pb mercredi", "≈ 94,6 %", "probabilité", "Outil de contrats à terme, lun. 07/12 " + ref(2)],
    ["Broadcom, action", "317,18 $", "≈ −7,8 %", "Clôture du ven. 04/12 " + ref(1, 2)],
    ["Nvidia, action", "≈ 138,80 $", "—", "Cours cité lundi, heure non lue " + ref(2)],
    ["Bitcoin", "≈ 51 156 $", "≈ −1 700 $ sur un jour", "04/12, 6 h New York " + ref(10)],
    ["S&P 500, Nasdaq, Dow", "voir édition n° 013", "−1,47 % ; −2,37 % ; −0,77 %", "Clôtures 04/12, éd. n° 013"],
], [112, 78, 104, FULLW - 294])

mk_cols = [
    P("Une semaine concentrée, un lundi défensif", "sub"),
    P("Les extraits décrivent une ouverture défensive : les valeurs des puces et de l’IA, Nvidia, Micron, Intel et Broadcom, reculent, tandis que le marché attend la Fed, "
      "l’inflation et Broadcom. " + ref(1, 2, 3, 5) + " <i>Quand la décision principale est déjà dans les prix, les marchés réagissent aux deux ou trois phrases qui "
      "entourent la décision.</i> " + conf("probable")),
    P("Taux : la hausse est déjà escomptée", "sub"),
    P("Avec près de 95 % de probabilité, la hausse de mercredi n’est plus une information. Après le maintien d’octobre, où les marchés n’avaient "
      "presque pas bougé sur leurs paris de décembre, c’est la communication qui reste à découvrir. " + ref(6, 7, 8)),
    P("Crypto : plus bas pluriannuel", "sub"),
    P("Le bitcoin valait environ 51 156 $ le 4 décembre à 6 h, soit environ 41 000 $ sous son niveau d’un an plus tôt ; un extrait évoque 44 500 $ puis 41 000 $ le 5, "
      "chiffre non recoupé. " + ref(10, 11)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Avant la Fed, l’IA décroche : le marché attend ses résultats avant de se rassurer", "title"),
              Spacer(0, 2),
              P("Les contrats de lundi ne sont pas des clôtures ; la séance du 7 n’a pas été retrouvée.", "dek"),
              Spacer(0, 5), mk_table,
              P("Les clôtures du 4 décembre sont reprises de l’édition n° 013 ; aucune clôture du 7 n’a été trouvée.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("La semaine réunit un taux, un chiffre d’inflation, deux dossiers d’IA et une échéance politique. "
                       "<b>Quand le quart de point est déjà dans les prix, ce qui bouge les marchés est ce qui ne l’était pas : le ton, les prévisions, la pente.</b> "
                       "Objection : les contrats du lundi matin disent peu de la clôture. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["9 déc.", "Fed + projections", "+25 pb, ≈ 94,6 % " + ref(2)],
    ["9 déc.", "Broadcom, après clôture", "Résultats trimestriels " + ref(1, 2)],
    ["9 déc.", "Nvidia, limite du 10-Q", "Selon un extrait " + ref(2)],
    ["10 déc.", "CPI de novembre", "Consensus non retrouvé " + ref(3)],
    ["11 déc.", "Fin des crédits fédéraux", "Repris de l’éd. n° 015"],
], [44, 90, (FULLW - 16) / 2 - 134])

eco_cols = [
    P("États-Unis : un maintien d’octobre, une hausse attendue", "sub"),
    P("Le 28 octobre, la Fed a laissé son taux à 3,75-4 % par dix voix contre deux, Cook et Hammack votant pour une hausse. Kevin Warsh avait nommé octobre et décembre "
      "comme les deux moments de décision ; le marché attend désormais un quart de point. " + ref(6, 7, 8) +
      " <i>La banque centrale doit rassurer sur sa détermination sans promettre trop de hausses.</i> " + conf("probable")),
    P("La communication comme instrument", "sub"),
    P("Un extrait rapporte que Warsh consacrerait à partir de l’an prochain une des huit réunions à la stratégie plutôt qu’aux taux. " + ref(9) +
      " HUGINN n’a pas pu lire la page entière : information à confirmer."),
    P("Marchés d’actions de fin novembre", "sub"),
    P("Le 1er décembre, le S&amp;P 500 a gagné 0,7 % à 7 344,73 et le Nasdaq 1,5 % à 24 479,21 ; en novembre, le Nasdaq avait cédé 3,8 %, le S&amp;P 500 3,1 % et le Dow 1,8 %. " + ref(4)),
    cal,
    P("Les attentes proviennent d’extraits de presse ; aucun consensus d’inflation daté n’a été trouvé.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Un quart de point connu d’avance : l’enjeu est la pente de 2027", "title"),
              Spacer(0, 2),
              P("La Fed décide mercredi, l’inflation tombe jeudi : le calendrier gouverne le marché.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un calendrier chargé crée l’illusion d’un risque calculable. "
                       "<b>L’aléa de la semaine est celui qui n’a pas de consensus : la pente des projections et la qualité des chiffres d’IA.</b> "
                       "Objection : près de 95 % de probabilité laisse peu de place à la surprise sur le taux. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["13/07/2026", "Le pétrole bondit après des échanges d’attaques États-Unis-Iran près d’Ormuz", ref(16)],
    ["Début sept. 2026", "Brent ≈ 97 $ ; Iran et Oman proches d’un accord de route pour les pétroliers", ref(17)],
    ["Aujourd’hui", "Aucun prix du Brent ni fait daté de la semaine retrouvé", "—"],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Ormuz : un angle mort ce matin", "sub"),
    P("Les derniers repères datés retrouvés sont anciens : échanges d’attaques en juillet, Brent près de 97 $ début septembre, accord de route en discussion entre l’Iran et Oman. "
      + ref(16, 17) + " HUGINN ne reprend donc aucun prix du pétrole du jour : aucun n’a été trouvé."),
    P("Pourquoi cela compte cette semaine", "sub"),
    P("Un pétrole élevé nourrit l’inflation jugée jeudi, et l’énergie fait partie de ce que la Fed doit lire. " + ref(7, 17) +
      " <i>Hypothèse de HUGINN : le prix de l’énergie reste la variable la moins observable de la semaine.</i> " + conf("spéculatif")),
    P("Budget fédéral", "sub"),
    P("L’échéance de financement du 11 décembre et le désaccord sur les crédits de la guerre contre l’Iran viennent de l’édition n° 015 ; "
      "aucune page nouvelle n’a pu être consultée aujourd’hui. " + conf("probable")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz et budget : deux dossiers sans nouvelle datée", "title"),
              Spacer(0, 2),
              P("Un jour sans source récente est aussi une information : il faut le dire.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates des extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Qui achète quoi ?",
            "F5 annonce l’acquisition de Zenity, société de sécurité des agents d’IA basée à Tel Aviv et New York, pour environ 700 M$ hors actions des salariés ; "
            "selon Calcalist cité par SecurityWeek, le total pourrait dépasser 900 M$. " + ref(12, 13, 14))
tech1 += qa("2. Que vend Zenity ?",
            "Une plateforme qui apprend ce que chaque agent doit faire et applique des limites à ses actions dans les applications, les postes de travail "
            "et le cloud ; plus de 50 clients, surtout de grandes entreprises. " + ref(12, 14))
tech1 += qa("3. Quel poids financier ?",
            "F5 inclut environ 20 M$ de revenus de Zenity dans sa prévision relevée et prévient d’un effet négatif à court terme sur ses marges. " + ref(15) +
            " <i>Le prix ne se juge pas sur ce revenu : F5 achète une position avant que le marché des agents n’existe vraiment.</i>")
tech1 += qa("4. Est-ce isolé ?",
            "Non : c’est la troisième acquisition de sécurité de l’IA de F5 depuis septembre 2025, après CalypsoAI (180 M$) et SurePath AI (environ 50 M$, juin 2026). " + ref(14, 16))
tech1 += qa("5. Où est le conflit d’intérêts ?",
            "Cette édition est préparée avec des outils numériques d’aide à la recherche, dont Claude (Anthropic). Un agrégateur évoque un projet d’Anthropic de racheter "
            "une start-up de puces pour 7 Md$ ; HUGINN n’a pas pu le vérifier. " + ref(18) + " " + conf("spéculatif"))
tech1 += qa("6. Que faut-il retenir ?",
            "Que la sécurité des agents passe de la fonction de recherche au poste d’achat de grands groupes. " + ref(12, 14))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("F5 rachète Zenity : surveiller un agent devient un produit", "title"), Spacer(0, 2),
              P("Environ 700 M$ pour apprendre à des entreprises ce que leurs agents d’IA ont le droit de faire.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le prix compte moins que le geste : un équipementier réseau achète la gouvernance des agents avant que les agents soient vraiment déployés. "
                       "<b>Quand la sécurité arrive avant l’usage, c’est que les clients exigent de pouvoir arrêter ce qu’ils n’ont pas encore lancé.</b> "
                       "Objection : le revenu de Zenity est faible face au prix, et la clôture n’est pas confirmée. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé par Anthropic. "
      "Aucun fait d’Anthropic n’est analysé ici, hors la mention de rumeur de la page 6."),
    P("Ce que l’on sait", "sub"),
    P("Broadcom a clôturé vendredi à 317,18 $ après un recul d’environ 7,8 % avec l’ensemble de l’IA et publie mercredi après la clôture. " + ref(1, 2) +
      " Nvidia, d’après un extrait, a jusqu’à mercredi pour déposer son 10-Q et a perdu environ 2 500 Md$ depuis octobre. " + ref(2)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Nvidia a intérêt à présenter ses « faiblesses significatives » comme corrigibles et sans effet sur les chiffres publiés ; ses clients, eux, "
      "ont intérêt à laisser croire que la demande de calcul est certaine. " + ref(2) + " <i>Un 10-Q retardé n’est pas une fraude : c’est un signal que le contrôle interne n’a pas suivi la croissance.</i> "
      + conf("spéculatif")),
    P("Ce qui manque pour trancher", "sub"),
    P("Aucun dépôt réglementaire n’a été lu ; le détail des faiblesses et leur éventuel effet sur les comptes est inconnu ; HUGINN ne calcule pas de prévision de résultat."),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["04/12", "Broadcom : clôture 317,18 $, ≈ −7,8 %", ref(1, 2)],
    ["07/12", "Contrats à terme : S&amp;P ≈ −0,15 %", ref(1)],
    ["09/12", "Fed ; Broadcom ; limite du 10-Q de Nvidia", ref(2)],
    ["10/12", "CPI de novembre", ref(3)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Chiffres de presse ; aucune page ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Réassurance</b> : 10-Q déposé sans révision des comptes, Broadcom maintient sa trajectoire d’IA. " + conf("spéculatif")),
         P("<b>B. Statu quo</b> : dépôt tardif, détails limités, prévision jugée suffisante. " + conf("probable")),
         P("<b>C. Défiance</b> : le 10-Q révèle un effet sur les comptes ou Broadcom déçoit : le thème de la demande d’IA se fragilise. " + conf("spéculatif")),
         P("<i>À surveiller : 10-Q de Nvidia, prévision d’IA de Broadcom, ton de Kevin Warsh.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nvidia et Broadcom : deux documents pour lire la demande d’IA", "title"),
              Spacer(0, 2),
              P("Un dépôt réglementaire retardé et un résultat attendu : le marché demande des preuves avant de rester optimiste.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un seul document ne tranche pas un cycle : <b>le marché demande à deux fournisseurs de preuves ce que leurs clients n’ont pas encore dit.</b> "
                       "Objection : une source unique pour le 10-Q ; l’importance du retard n’est pas établie. "
                       + conf("probable") + " pour la chronologie ; " + conf("spéculatif") + " pour le fil.")),
])

opp_rows = [
    opp("Verdict", "Piste plausible mais non démontrée : un journal d’audit des agents d’IA pour secteurs réglementés. À tester avant de construire."),
    opp("Signal", "F5 paie environ 700 M$ pour Zenity, pour un revenu intégré d’environ 20 M$ ; c’est sa troisième acquisition de sécurité de l’IA en quinze mois. " + ref(14, 15, 16)),
    opp("Idée", "Un outil qui enregistre, pour chaque agent, ses accès, ses actions et ses décisions, dans un format lisible par un auditeur ou un régulateur."),
    opp("Client", "Banques, assureurs, hôpitaux et grandes PME qui déploient des agents mais n’ont pas de grille de contrôle ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Les plateformes de sécurité intègrent la fonction (F5 la distribuera avec Zenity) ; le marché peut se concentrer avant d’exister. " + ref(12, 14)),
    opp("Ce qui changerait", "Une obligation réglementaire de traçabilité des agents ; trois clients prêts à payer pour un pilote."),
    opp("Prochain test", "Dix entretiens avec des responsables conformité ou risques sur la gestion actuelle de leurs agents. Critère d’arrêt : moins de trois besoins exprimés."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Gouverner les agents d’IA : un marché que les grands achètent avant qu’il existe", "title"),
              Spacer(0, 2),
              P("Le rachat de Zenity prouve l’appétit des acquéreurs, pas la solvabilité des clients.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un grand groupe qui achète valide un besoin ; il ne valide pas un client prêt à payer une petite entreprise. "
                       "<b>Le test n’est pas le prix de Zenity : c’est le nombre d’équipes de conformité qui réclament un journal d’agents.</b> "
                       + conf("probable") + " pour le signal ; " + conf("spéculatif") +
                       " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>orientation prospective</b> (<i>forward guidance</i>) est la manière dont une banque centrale annonce, par ses déclarations et ses projections, la trajectoire "
      "probable de ses taux. Elle cherche à orienter les anticipations des marchés plutôt qu’à seulement décider d’un taux aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("La hausse de mercredi est presque acquise ; ce que le marché ne connaît pas est la pente des projections pour 2027, et Kevin Warsh a fait de la communication un sujet de réforme. " + ref(2, 9)),
    P("Un exemple chiffré", "sub"),
    P("Si le marché attend 4,25 % à fin 2027 et que les projections médianes de la banque centrale sont à 4,75 %, les taux longs peuvent monter le jour même sans que le taux directeur change. "
      "Exemple pédagogique de HUGINN, non lié à des données réelles."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas si la banque centrale tiendra sa parole : une projection n’est pas un engagement."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas l’effet de base (7 décembre), le spread de crédit (6), le revenu annualisé (5), l’indice pondéré (4), l’effet d’indexation (3), "
      "le taux neutre (2) ni la prime de terme (1er décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le communiqué et la conférence de presse, mot à mot.", "bodyl"),
    P("– La médiane des projections de taux pour 2027.", "bodyl"),
    P("– La réaction des taux à deux ans le jour même.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’orientation prospective : quand la parole vaut une décision", "title"),
              Spacer(0, 2),
              P("Pourquoi ce que dira Kevin Warsh mercredi peut compter plus que le quart de point.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Une banque centrale agit deux fois : par le taux et par la phrase. "
                       "<b>Quand le taux est connu, c’est la phrase qui fixe le prix des mois suivants.</b> "
                       "C’est la grille de lecture pour mercredi.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La hausse de mercredi est dans les prix ; son ton ne l’est pas. " + ref(2, 6), "bodyl"),
    P("– L’IA est examinée par deux documents : 10-Q et résultats. " + ref(1, 2), "bodyl"),
    P("– La sécurité des agents devient un poste d’acquisition. " + ref(12, 14), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mercredi 9 : Fed, Broadcom, 10-Q ; jeudi 10 : CPI ; vendredi 11 : crédits fédéraux (éd. n° 015). " + ref(2, 3)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17 (édition n° 013) ; clôture de l’acquisition de Zenity ; suite budgétaire."),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une Fed plus ferme sur 2027 que prévu. " + ref(7, 8) + " " + conf("spéculatif"), "bodyl"),
    P("– Un 10-Q de Nvidia révélant un effet sur les comptes. " + ref(2) + " " + conf("spéculatif"), "bodyl"),
    P("– Une prévision de Broadcom sous les attentes. " + ref(1) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un ton de la Fed jugé moins dur que craint. " + ref(6), "bodyl"),
    P("– Un marché de la gouvernance des agents encore ouvert. " + ref(12, 14), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Consolidation de la sécurité de l’IA. " + ref(14, 16), "bodyl"),
    P("– Le bitcoin sous 50 000 $. " + ref(10, 11), "bodyl"),
    P("– Ormuz, un risque devenu routine. " + ref(16, 17), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Hausse conforme, ton mesuré, 10-Q rassurant, Broadcom stable",
     "Rebond des valeurs de l’IA"],
    ["B. Surplace", "Hausse conforme, informations limitées",
     "Indices sans direction"],
    ["C. Durcissement", "Pente 2027 dure, CPI chaud, 10-Q problématique",
     "Retour de la volatilité ; bitcoin sous 50 000 $"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où la banque centrale et l’IA sont jugées au même moment.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la semaine jugera moins un taux que la capacité de l’IA à rassurer pendant qu’une banque centrale resserre. "
               "<b>Si la Fed, le CPI et un 10-Q problématique tombent ensemble, le marché devra déterminer lequel de ces chocs compte le plus.</b> "
               "Objection : rien n’indique que les trois se produiront ensemble. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Broadcom's Fed-Day Earnings Test After Friday's AI Drop (Monday Market Pulse)", "Money Morning", "07/12/2026 (d’après l’adresse)",
        "https://moneymorning.com/2026/12/07/monday-market-pulse-december-7-2026", "secondaire"),
    src(2, "Fed Week: 3 Stocks to Watch - Broadcom, Adobe, Nvidia", "Shattered", "06/12/2026 (d’après l’adresse)",
        "https://shattered.io/fed-meeting-broadcom-adobe-earnings-nvidia-10-q-four-events-dec-9-week-ahead-dec-6/", "secondaire"),
    src(3, "The Week Ahead: Fed Decision, CPI and Broadcom Test Stock Market Rebound", "FXEmpire", "date non lue",
        "https://www.fxempire.com/forecasts/article/the-week-ahead-fed-decision-cpi-and-broadcom-test-stock-market-rebound-1650084", "secondaire"),
    src(4, "Stock Market News for Dec 1, 2026", "Zacks", "01/12/2026 (d’après l’adresse)",
        "https://www.zacks.com/stock/news/3037671/stock-market-news-for-dec-1-2026", "secondaire", reconstructed=True),
    src(5, "The Week Ahead: All eyes on the Fed", "XTB", "date non lue",
        "https://www.xtb.com/en/market-analysis/the-week-ahead-58", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "Warsh Press Conference: Fed Holds Rates at 3.75% to 4% as Cook and Hammack Vote for a Hike", "Admirals", "octobre 2026 (d’après l’adresse)",
        "https://admiralmarkets.com/analytics/traders-blog/warsh-press-conference-october-2026", "secondaire"),
    src(7, "Much ado about nothing? Fed chair Warsh talks up a storm but December rate hike bets barely budge", "investingLive", "date non lue (fin octobre)",
        "https://investinglive.com/central-banks/much-ado-about-nothing-fed-chair-warsh-talks-up-a-storm-but-december-rate-hike-bets-barely-budge/", "secondaire"),
    src(8, "Warsh sticks to the script as Fed holds rates but December hike highly likely", "Portfolio Adviser", "date non lue (fin octobre)",
        "https://portfolio-adviser.com/warsh-sticks-to-the-script-as-fed-holds-rates-but-december-hike-highly-likely/", "secondaire"),
    src(9, "Kevin Warsh To Dedicate One Of Eight Fed Meetings From Next Year To Policy Strategy Instead Of Rate Setting", "StockTwits", "date non lue",
        "https://stocktwits.com/news-articles/markets/equity/breaking-fed-leaves-rates-unchanged/cZU9FEfR9Gm", "secondaire"),
    src(10, "Price of Bitcoin, 12/04/2026", "Fortune", "04/12/2026 (d’après l’adresse)",
        "https://fortune.com/article/price-of-bitcoin-12-04-2026/", "secondaire", reconstructed=True),
    src(11, "Bitcoin falls 4.62% to a one-year low as weakness deepens", "Journal Arta", "03/12/2026 (d’après l’adresse)",
        "https://journalarta.com/en/2026/12/03/bitcoin-falls-4-62-to-a-one-year-low-as-weakness-deepens/", "secondaire"),
]))
G.append(("Technologie et IA", [
    src(12, "F5 to acquire Zenity: Context and control for AI agents", "F5", "décembre 2026 (date exacte non lue)",
        "https://www.f5.com/zenity", "primaire"),
    src(13, "F5, Inc. – Form 8-K, exhibit 99.1 (décembre 2026)", "SEC / F5", "décembre 2026 (d’après l’adresse)",
        "https://www.sec.gov/Archives/edgar/data/0001048695/000104869526000080/exhibit991-december2026.htm", "primaire", reconstructed=True),
    src(14, "F5 bets $700 million on AI agent security with Zenity deal", "SecurityWeek", "date non lue",
        "https://www.securityweek.com/f5-bets-700-million-on-ai-agent-security-with-zenity-deal/amp/", "secondaire", reconstructed=True),
    src(15, "Seattle’s F5 to buy AI agent security startup Zenity for $700M as it raises revenue outlook", "GeekWire", "décembre 2026 (d’après l’adresse)",
        "https://geekwire.com/2026/seattles-f5-to-buy-ai-agent-security-startup-zenity-for-700m-as-it-raises-revenue-outlook", "secondaire", reconstructed=True),
    src(16, "Oil prices jump as US and Iran trade attacks over Strait of Hormuz", "Al Jazeera", "13/07/2026",
        "https://www.aljazeera.com/news/2026/7/13/oil-prices-jump-as-us-and-iran-trade-attacks-over-strait-of-hormuz", "secondaire"),
    src(17, "Oil prices hold near $97 as US-Iran conflict and Hormuz disruptions keep geopolitical premium high", "Gulf News", "début sept. 2026 (date non lue)",
        "https://gulfnews.com/business/energy/oil-prices-hold-near-97-as-us-iran-conflict-and-hormuz-disruptions-keep-geopolitical-premium-high-1.500665326", "secondaire", reconstructed=True),
    src(18, "AI acquisitions news (agrégateur)", "You.com", "date non lue",
        "https://for.you.com/topics/ai-acquisitions-news", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 8 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : la plupart des sites n’ont pas pu être ouverts (accès réseau restreint), faits tirés d’extraits ; aucune clôture du 7 décembre retrouvée ; "
             "les sources n° 1, 2 et 18 sont des extraits non datés à l’heure près ; le 10-Q de Nvidia repose sur une source unique ; aucun consensus d’inflation daté de 2026 retrouvé ; "
             "les extraits sur Ormuz sont anciens. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
