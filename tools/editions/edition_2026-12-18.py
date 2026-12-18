"""HUGINN Daily Brief — édition n° 026, vendredi 18 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-18.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Vendredi 18 décembre 2026"
ED = "Édition n° 026"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "026")

HEADLINE = ("La BCE relève ses taux à 2,75 %, la Banque d’Angleterre surprend en les laissant à 4 %")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Vendredi matin, avant l’ouverture européenne : décisions des banques centrales du jeudi 17/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Jeudi, la BCE a relevé son taux de dépôt de 0,25 point à 2,75 %, sa troisième hausse de 2026, et l’euro a progressé de 0,27 % face au dollar. "
         "La Banque d’Angleterre a maintenu son taux à 4 % par 5 voix contre 4, alors que les marchés pariaient sur une hausse. "
         "Les valeurs de l’IA ont de nouveau mené le rebond, mais Micron n’a pas convaincu après la clôture."),
    chart=dict(
        title="Taux de dépôt de la BCE en 2026 (%, après chaque décision)",
        note=("Début 2026 : 2,00 % (déduit : 2,25 % après la hausse de juin) ; 11/06 : 2,25 % ; 10/09 : 2,50 % ; 17/12 : 2,75 %. "
              "Chiffres issus d’articles de presse (voir sources 6 à 9) ; le communiqué de la BCE n’a pas pu être ouvert. Pas de photographie."),
        bars=[("Début 2026", 2.00, RED), ("Juin", 2.25, RED), ("Septembre", 2.50, RED), ("Décembre", 2.75, RED)],
        xmin=0, xmax=3, step=1, decimals=2, signed=False),
    big=dict(value="5-4",
             label="Vote de la Banque d’Angleterre pour maintenir le taux à 4 % jeudi, contre une hausse que les marchés estimaient à 81 % de chances",
             note="Un seul article ; le procès-verbal officiel n’a pas été lu."),
    stories=[
        ("BCE : troisième hausse de l’année",
         "Taux de dépôt à 2,75 %, prévisions d’inflation relevées en raison des coûts de l’énergie liés à la guerre."),
        ("Londres : le pari de la hausse perdu",
         "Statu quo à 4 % par 5 voix contre 4, après une hausse en novembre ; la livre et les taux courts en sont l’enjeu."),
        ("Puces : rebond, puis déception Micron",
         "Les semi-conducteurs rebondissent jeudi ; après la clôture, les résultats de Micron « ne parviennent pas à impressionner »."),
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
items += item(1, "BCE : +25 pb, dépôt à 2,75 %", "Économie", "probable",
              "Troisième hausse de 2026 (après juin et septembre), annoncée jeudi 17/12 ; prévisions d’inflation relevées à cause du coût des carburants lié à la guerre ; l’euro gagne 0,27 % à 1,0697 $. " + ref(1, 2, 8, 9))
items += item(2, "Banque d’Angleterre : statu quo 5-4", "Économie", "probable",
              "Taux maintenu à 4,00 % alors que les marchés donnaient 81 % de chances à une hausse (données LSEG citées) ; le taux avait été relevé à 4 % en novembre. " + ref(2, 10))
items += item(3, "Un rebond mondial des actions", "Marchés", "probable",
              "Un indice mondial d’actions gagne plus de 2 % jeudi ; avant l’ouverture américaine, les contrats à terme S&amp;P 500 gagnaient environ 1 % et ceux du Nasdaq 100 environ 1,5 % ; VIX autour de 22. " + ref(1, 3, 4))
items += item(4, "Micron : une publication sans élan", "Technologie", "probable",
              "Après la clôture de jeudi, les contrats à terme du Nasdaq reculent : les résultats de Micron « ne parviennent pas à impressionner » ; une synthèse parle d’un titre à −5 % en séance prolongée. " + ref(13, 14))
items += item(5, "Clôtures américaines de jeudi : non confirmées", "Marchés", "spéculatif",
              "Une synthèse de recherche cite +3,2 % pour le S&amp;P 500 ; deux sources divergent sur la date et l’ampleur du rebond (+1,17 % mercredi, selon l’AP). Chiffres non retenus. " + ref(15, 16))
items += item(6, "Sortie de Christine Lagarde", "Économie", "probable",
              "La présidente de la BCE a annoncé son départ dès février, selon un article d’octobre ; le changement de direction pèse sur le message pour 2027. " + ref(7))
items += item(7, "Puces et Chine : le précédent de 2025", "Géopolitique", "probable",
              "Rappel : en décembre 2025, Trump avait autorisé les ventes de puces H200 de Nvidia à la Chine contre 25 % des recettes ; aucun fait nouveau daté du 17/12/2026 n’a été retrouvé. " + ref(12))
items += item(8, "Inflation de guerre", "Géopolitique", "probable",
              "Les hausses de 2026 sont liées par la presse à la guerre avec l’Iran et au prix de l’énergie ; la BCE le cite pour relever ses prévisions. " + ref(2, 8, 9))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Vendredi matin, les marchés américains sont fermés depuis jeudi soir ; la clôture américaine du 17/12 n’a pas pu être confirmée. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations au lendemain des banques centrales", "title"),
              Spacer(0, 2),
              P("Vendredi 18 décembre : la BCE a monté, Londres a attendu, et les puces restent la variable des marchés.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Euro / dollar", "1,0697 $", "+0,27 %", "Jeudi 17/12, après la décision BCE " + ref(1)],
    ["Indice mondial d’actions", "non précisé", "> +2 %", "Jeudi 17/12, séance " + ref(1)],
    ["Contrats S&amp;P 500", "non retrouvé", "≈ +1 %", "Jeudi, avant l’ouverture, à terme " + ref(4)],
    ["Contrats Nasdaq 100", "non retrouvé", "≈ +1,5 %", "Jeudi, avant l’ouverture, à terme " + ref(4)],
    ["VIX", "≈ 22", "≈ −6 %", "Jeudi, séance, source unique " + ref(1)],
    ["S&amp;P 500", "6 974,08", "+1,17 %", "Dernière clôture confirmée : mercredi 16/12 " + ref(17)],
    ["Brent, or, bitcoin, 10 ans US", "non retrouvé", "—", "Aucune valeur datée fiable"],
], [96, 78, 56, FULLW - 230])

mk_cols = [
    P("Un rebond avant les décisions, une réaction après", "sub"),
    P("Jeudi, des contrats à terme en hausse d’environ 1 % (S&amp;P 500) et 1,5 % (Nasdaq 100) annonçaient une ouverture américaine tonique, après un Nasdaq 100 qui avait déjà gagné environ 2 % mercredi ; un indice mondial d’actions a dépassé +2 % dans la séance, avec l’euro en hausse après la décision de la BCE. " + ref(1, 3, 4) + " " + conf("probable")),
    P("La clôture américaine : un trou dans nos sources", "sub"),
    P("Une synthèse évoque un S&amp;P 500 en hausse de 3,2 % à 7 196,60 et un Nasdaq de 4,1 % à 24 420,18. Ces valeurs sont arithmétiquement cohérentes avec la clôture de mercredi, mais un article de CNBC porte une date du 16/12 et décrit déjà un rebond de 4 % du Nasdaq, alors que l’AP a donné +1,17 % pour le S&amp;P 500 le 16/12. Nous ne retenons donc aucune clôture du 17/12. " + ref(15, 16, 17) + " " + conf("spéculatif")),
    P("Micron, après la cloche", "sub"),
    P("Les résultats de Micron, publiés après la clôture, ont fait reculer les contrats du Nasdaq : « ils ne parviennent pas à impressionner » après un fort rebond de l’IA, selon le titre de l’article ; une autre synthèse évoque une baisse d’environ 5 % du titre en séance prolongée. " + ref(13, 14) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Les puces rebondissent, Micron refroidit le vendredi", "title"),
              Spacer(0, 2),
              P("Vendredi matin : seule la clôture américaine de mercredi est confirmée ; jeudi, nous n’avons que des indications de séance.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un marché qui rebondit de plus de 2 % avant de douter d’un résultat de Micron dit que <b>l’attente est devenue plus lourde que la nouvelle : même une publication correcte ne suffit plus à un secteur qui a déjà été racheté.</b> "
                       "Objection : la baisse en séance prolongée est une seule synthèse et peut s’effacer à l’ouverture. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["11/06", "BCE : première hausse depuis 2023, dépôt à 2,25 %", "Presse " + ref(8)],
    ["10/09", "BCE : deuxième hausse, dépôt à 2,50 %", "Presse " + ref(9)],
    ["04/11", "Banque d’Angleterre : hausse à 4,00 % (8-1)", "Source officielle, résumé " + ref(10)],
    ["17/12", "BCE : dépôt à 2,75 % ; BoE : statu quo 5-4", "Presse " + ref(1, 2)],
    ["févr.", "Départ annoncé de Christine Lagarde", "Un article d’octobre " + ref(7)],
], [40, 130, (FULLW - 16) / 2 - 170])

eco_cols = [
    P("La BCE : une hausse attendue, une année refermée", "sub"),
    P("Le 17 décembre, la BCE a relevé de 0,25 point son taux de dépôt à 2,75 %, troisième hausse de l’année après celles de juin (2,25 %) et de septembre (2,50 %), en relevant ses prévisions d’inflation en raison des coûts de carburant liés à la guerre. Un sondage Reuters publié avant la réunion donnait les 73 économistes interrogés favorables à ce relèvement. " + ref(1, 2, 6, 8, 9) +
      " Les avis divergent sur la suite : 34 économistes y voyaient la fin du cycle, d’autres une nouvelle hausse au premier trimestre 2027, et les marchés pariaient sur deux hausses d’ici mars. " + ref(6, 11) + " " + conf("probable")),
    P("Londres : l’autre surprise", "sub"),
    P("La Banque d’Angleterre a laissé son taux à 4,00 % par 5 voix contre 4, alors que les opérateurs donnaient 81 % de chances à une hausse (données LSEG citées par un seul article). Elle l’avait relevé de 0,25 point en novembre, par 8 voix contre 1, un membre ayant voté pour 0,50 point. " + ref(2, 10) + " " + conf("probable")),
    P("La Fed, hors champ", "sub"),
    P("Nous n’avons retrouvé aucun fait fiable daté du 17/12 sur la Fed ; nous ne le comblons pas par une hypothèse."),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La BCE serre, Londres hésite : le cycle se désynchronise", "title"),
              Spacer(0, 2),
              P("Deux banques centrales face au même choc énergétique, deux réponses.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand la BCE monte et que la Banque d’Angleterre, qui a déjà monté, s’arrête à une voix près, <b>le choc énergétique ne produit plus une réponse commune : il révèle des économies plus ou moins capables d’absorber des taux plus hauts.</b> "
                       "Objection : un vote 5-4 peut basculer dès la réunion suivante et ne prouve pas un changement de doctrine. "
                       + conf("probable") + " pour les décisions ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["06/2026", "La BCE relève ses taux « alors que la guerre en Iran alimente l’inflation »", ref(8)],
    ["09/2026", "Deuxième hausse, liée au conflit au Moyen-Orient", ref(9)],
    ["17/12/2026", "Prévisions d’inflation relevées : coûts de carburant liés à la guerre", ref(2)],
    ["09/12/2025", "Trump autorise les puces H200 de Nvidia vers la Chine (25 % des recettes)", ref(12)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("L’énergie comme canal de la guerre", "sub"),
    P("Les trois hausses de la BCE en 2026 sont présentées par la presse comme une réponse à une inflation nourrie par le conflit avec l’Iran et par le coût de l’énergie. Le 17 décembre, l’institution a justifié ses prévisions plus élevées par le prix des carburants. " + ref(2, 8, 9) + " " + conf("probable") + " Une guerre se transmet ainsi à la politique monétaire de pays qui n’y participent pas, par le prix du baril et le coût du crédit."),
    P("Washington et Pékin : pas de fait nouveau", "sub"),
    P("Nous n’avons retrouvé aucun compte rendu daté du 17/12/2026 sur les exportations de puces ou la rencontre Trump-Xi évoquée les jours précédents. Le précédent le plus net reste la décision de décembre 2025 : H200 autorisées vers des clients chinois approuvés, avec 25 % des ventes reversés à l’État américain, Blackwell et Rubin exclues, et des élus opposés à la mesure. " + ref(12) + " " + conf("probable")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Ni niveau du Brent daté du 17/12, ni développement fiable sur Ormuz ou sur l’Ukraine ce jour-là. HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("La guerre arrive aux ménages européens par le crédit", "title"),
              Spacer(0, 2),
              P("Un conflit lointain, une facture locale : l’énergie fixe désormais le rythme des banques centrales.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Jeudi, les valeurs liées à l’IA ont mené un rebond mondial et les contrats du Nasdaq 100 gagnaient environ 1,5 % avant l’ouverture ; l’attention se portait sur Micron, qui publiait après la clôture. " + ref(1, 3, 4) + " " + conf("probable"))
tech1 += qa("2. Et la publication de Micron ?",
            "Selon un titre de Yahoo Finance, les résultats « ne parviennent pas à impressionner » après un fort rebond ; une synthèse précise que la prévision dépasse les attentes mais que le titre recule d’environ 5 % après la clôture. Nous n’avons pas lu le communiqué. " + ref(13, 14) + " " + conf("spéculatif"))
tech1 += qa("3. Que valait l’attente ?",
            "Avant la publication, une source citait un chiffre d’affaires prévu de 61,5 Md$ pour le trimestre, une marge brute d’environ 86 % et un bénéfice de 37,84 $ par action ; source unique, à prendre avec prudence. " + conf("spéculatif"))
tech1 += qa("4. Quel lien avec les taux ?",
            "Des taux plus hauts renchérissent le financement des centres de données ; la BCE montant et les rendements restant élevés, le secteur dépend autant du crédit que de la demande. Lecture de HUGINN, non sourcée.")
tech1 += qa("5. Et la Chine ?",
            "Aucun fait nouveau daté du 17/12 ; le cadre reste celui de la décision américaine de 2025 sur les H200. " + ref(12) + " " + conf("probable"))
tech1 += qa("6. Pourquoi cela compte-t-il ?",
            "Une bonne publication qui fait baisser un titre montre que le prix intègre déjà le meilleur scénario. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Micron : quand la bonne nouvelle est déjà dans le prix", "title"), Spacer(0, 2),
              P("Un secteur racheté avant la publication, puis testé par un résultat que le marché juge insuffisant.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le rebond de jeudi et la déception du soir racontent la même histoire : <b>le marché ne paie plus la croissance de l’IA, il paie sa surprise.</b> "
                       "Objection : les détails de la publication n’ont pas été lus, et le jugement du marché peut s’inverser dès l’ouverture. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour la lecture.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Les sujets du jour ne concernent ni Anthropic ni un autre éditeur d’outils utilisés par HUGINN. HUGINN n’a aucun conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("Jeudi, le rebond des valeurs d’IA a coïncidé avec la hausse de la BCE, et la publication de Micron a refroidi les contrats à terme après la clôture. " + ref(1, 13, 14)),
    P("Le mécanisme", "sub"),
    P("Quand un titre a beaucoup monté avant ses résultats, le prix reflète déjà un résultat supérieur au consensus : une publication seulement bonne laisse alors place à des prises de bénéfices. <i>Raisonnement général de HUGINN, non chiffré faute de données du jour.</i>"),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Une entreprise présente ses prévisions comme supérieures aux attentes ; les commentateurs lient le mouvement du titre à ce qui est visible, résultats ou taux ; les banques centrales ne commentent pas les valeurs. Les causes des mouvements restent donc des hypothèses. " + ref(13, 14) + " " + conf("spéculatif")),
]
deep_tbl = table([
    ["Indicateur", "Valeur", "Source"],
    ["Contrats Nasdaq 100", "≈ +1,5 % (jeudi, avant ouverture)", ref(4)],
    ["Micron, séance prolongée", "≈ −5 % (source unique)", ref(14)],
    ["Guidance trimestrielle (avant)", "61,5 Md$ (source unique)", ref(14)],
    ["Euro / dollar", "1,0697 $ (+0,27 %)", ref(1)],
], [88, (FULLW - 16) / 2 - 138, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Digestion</b> : Micron se stabilise, le secteur consolide sans casser. " + conf("spéculatif")),
         P("<b>B. Rotation</b> : les prises de bénéfices s’étendent aux autres valeurs d’IA. " + conf("spéculatif")),
         P("<b>C. Relance</b> : un signal conciliant sur les exportations vers la Chine ravive la hausse. " + conf("spéculatif")),
         P("<i>À surveiller : l’ouverture américaine de vendredi, les rendements, le message de la BCE sur 2027.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("L’IA à l’épreuve de ses propres attentes", "title"),
              Spacer(0, 2),
              P("Entre taux plus hauts et cours déjà élevés, la marge d’erreur des fabricants de puces se réduit.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un secteur qui a besoin de bonnes nouvelles pour simplement rester où il est <b>n’est plus en phase de découverte mais de démonstration : les prochains trimestres devront prouver que les revenus suivent les investissements.</b> "
                       "Objection : cette lecture repose sur une seule séance prolongée et sur des commentaires de presse. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Une piste B2B à tester : un service d’achat groupé et de suivi de l’énergie pour les PME européennes. Besoin plausible, marge à démontrer."),
    opp("Signal", "La BCE relève ses prévisions d’inflation à cause des carburants et ses taux à 2,75 % : coûts d’énergie et de crédit montent ensemble pour les petites entreprises. " + ref(2, 8, 9)),
    opp("Idée", "Une plateforme qui lit les factures d’énergie d’une PME, compare ses contrats à indexation variable ou fixe, et regroupe les achats de plusieurs entreprises d’une même zone pour négocier de meilleurs prix."),
    opp("Client", "PME industrielles et commerces de 10 à 200 salariés avec une consommation d’énergie significative ; décideur : dirigeant ou responsable des achats."),
    opp("Concurrence", "Courtiers en énergie, fournisseurs et fédérations professionnelles proposent déjà des offres groupées ; la valeur de la niche serait la comparaison continue et l’alerte au moment de renouveler. <i>Appréciation HUGINN, non sourcée.</i>"),
    opp("Risque", "Les marges des courtiers sont faibles ; un fournisseur peut refuser de segmenter ses offres ; une baisse du baril réduit l’urgence, une hausse des taux grève les clients."),
    opp("Prochain test", "Interroger vingt dirigeants de PME : connaissent-ils la date de renouvellement de leur contrat d’énergie, et paieraient-ils un pourcentage des économies obtenues ? Moins de cinq réponses positives : abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Acheter l’énergie ensemble : un besoin plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Quand l’énergie et le crédit renchérissent à la fois, les petites entreprises ont intérêt à négocier en groupe.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Les capitaux continuent d’affluer vers l’IA ; <b>l’opportunité du jour est plus modeste : aider des entreprises ordinaires à absorber le coût de l’énergie.</b> "
                       "Le test à retenir est la volonté de payer, non l’intérêt du sujet. "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Les <b>effets de second tour</b> désignent la transmission d’un choc initial de prix, par exemple celui de l’énergie, vers les salaires et les prix des autres biens, qui entretient ensuite l’inflation au-delà du choc. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Les hausses de la BCE en 2026 sont présentées comme une réponse à une inflation nourrie par le coût de l’énergie ; relever les taux vise à empêcher qu’un choc ponctuel ne s’installe. " + ref(2, 8, 9) +
      " Londres, qui a déjà monté en novembre, a pu juger le risque moindre jeudi. " + ref(2, 10)),
    P("Un exemple chiffré", "sub"),
    P("Exemple d’école, hors données du jour : si l’énergie renchérit les prix de 2 points, la BCE peut l’accepter comme un choc unique ; si les salariés obtiennent alors 2 points de hausse salariale et que les entreprises les répercutent dans leurs prix, l’inflation reste 2 points au-dessus de sa cible l’année suivante, ce qui est un effet de second tour."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas si le choc est réellement temporaire. Une guerre longue ou un détroit fermé peuvent prolonger le premier tour sans aucun second tour."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est ni l’inflation sous-jacente, ni l’inflation importée, ni la spirale prix-salaires complète : c’est le mécanisme qui peut y conduire."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les négociations salariales de début 2027 en zone euro.", "bodyl"),
    P("– Les anticipations d’inflation des ménages et des entreprises.", "bodyl"),
    P("– Le message de la BCE sur l’année 2027.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Les effets de second tour : quand un choc d’énergie s’installe", "title"),
              Spacer(0, 2),
              P("Ce que la BCE cherche à empêcher en relevant ses taux alors que l’énergie coûte plus cher.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Les effets de second tour sont la peur qui justifie le resserrement : <b>on monte les taux non pour le prix du baril d’hier, mais pour les salaires de demain.</b> "
                       "Reste qu’on ne les observe qu’après coup, ce qui expose à resserrer trop ou trop tard.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Le choc énergétique ne produit pas une réponse commune des banques centrales. " + ref(2, 10), "bodyl"),
    P("– Un secteur déjà racheté sanctionne une publication seulement correcte. " + ref(13, 14), "bodyl"),
    P("– La clôture du jeudi reste à confirmer avant toute conclusion. " + ref(15, 16), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Vendredi 18 : ouverture européenne puis américaine, réaction à Micron et aux décisions de jeudi."),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Réunions de la BCE début 2027 (deux hausses évoquées par les marchés d’ici mars), départ de Christine Lagarde en février selon un article d’octobre, prochain vote de la Banque d’Angleterre. " + ref(7, 11)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une inflation plus tenace en zone euro après les hausses. " + ref(2, 8) + " " + conf("spéculatif"), "bodyl"),
    P("– Une correction des valeurs d’IA si Micron fait école. " + ref(13, 14) + " " + conf("spéculatif"), "bodyl"),
    P("– Une divergence BCE-Banque d’Angleterre qui pèse sur la livre. " + ref(2) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Achat groupé d’énergie pour les PME (page 8). " + ref(2, 8) + " " + conf("spéculatif"), "bodyl"),
    P("– Distinguer, dans l’IA, la demande réelle de la valorisation. " + ref(13, 14), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le coût du crédit et de l’énergie pour les PME. " + ref(2, 9), "bodyl"),
    P("– La politique d’export de puces comme variable de cours. " + ref(12), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Énergie stable, inflation qui refluit, ton mesuré en 2027",
     "BCE en pause dès le printemps ; marchés sereins"],
    ["B. Surplace", "Hausses digérées, inflation tenace, Londres divisée",
     "Taux élevés durablement, volatilité des actions"],
    ["C. Aggravation", "Nouveau choc énergétique, effets de second tour, déception des résultats d’IA",
     "Nouvelles hausses ; baisse des valeurs de croissance"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des taux qui divergent, une IA exigeante envers ses résultats, une énergie qui dicte la politique monétaire.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la BCE a choisi la prudence contre l’inflation, Londres celle contre la récession, et le marché des actions réclame plus que de bons chiffres. "
               "<b>Il est trop tôt pour dire qui a raison ; la donnée à attendre est celle des salaires et des anticipations début 2027.</b> "
               "Objection : une partie des sources est indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Stocks rally with AI-linked shares, euro up after ECB hike", "Euronext Live (dépêche)", "décembre 2026 (date non lue)",
        "https://live.euronext.com/en/financial-news/stocks-rally-ai-linked-shares-euro-after-ecb-hike", "secondaire"),
    src(3, "Stock Market Today, 17 December 2026: Chips Rebound, Rate Day", "forex.com", "17/12/2026",
        "https://www.forex.com/ie/news-and-analysis/stock-market-today-17-december-2026-chips-rebound-rate-day/", "secondaire"),
    src(4, "Tech bounce lifts stocks ahead of ECB, BoE rate decisions", "Yahoo Finance / WHBL", "17/12/2026",
        "https://whbl.com/2026/12/17/tech-bounce-lifts-stocks-ahead-of-ecb-boe-rate-decisions/", "secondaire"),
    src(5, "Europe close: stocks higher on flurry of rate decisions", "Hargreaves Lansdown", "décembre 2026 (date non lue)",
        "https://www.hl.co.uk/shares/stock-market-news/market-reports/europe-close-stocks-higher-on-flurry-of-rate-decisions", "secondaire"),
    src(17, "How major US stock indexes fared Wednesday 12/16/2026", "AP via Stamford Advocate", "16/12/2026 (édition précédente)",
        "https://www.stamfordadvocate.com/business/article/how-major-us-stock-indexes-fared-wednesday-22584712.php", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(2, "ECB Raises Rates, Bank of England Holds; Chip Stocks Rally", "HNGN", "17/12/2026 (d’après l’adresse)",
        "https://www.hngn.com/articles/274154/20261217/ecb-raises-rates-bank-england-holds-chip-stocks-rally.htm", "secondaire", reconstructed=True),
    src(6, "Décision de la BCE sur les taux d’intérêt : à quoi devez-vous vous attendre le 17 décembre ?", "Morningstar", "décembre 2026 (date non lue)",
        "https://global.morningstar.com/fr/economie/dcision-de-la-bce-sur-les-taux-dintrt-quoi-devez-vous-vous-attendre-le-17-dcembre", "secondaire"),
    src(7, "BCE : vers une hausse des taux en décembre, pendant que Lagarde prépare sa sortie", "DHnet", "29/10/2026 (d’après l’adresse)",
        "https://www.dhnet.be/dernieres-depeches/2026/10/29/bce-statu-quo-attendu-sur-les-taux-la-france-au-coeur-des-inquietudes-Q2F7XTXIQ5A3TANBF4NAE4U6DI", "secondaire", reconstructed=True),
    src(8, "ECB raises rates for first time since 2023 as Iran war stokes inflation", "The Irish Times", "11/06/2026 (d’après l’adresse)",
        "https://www.irishtimes.com/business/2026/06/11/ecb-raises-rates-for-first-time-since-2023-as-iran-war-stokes-inflation/", "secondaire"),
    src(9, "ECB raises rates as Middle East conflict fuels inflation pressures", "Cyprus Mail", "10/09/2026 (d’après l’adresse)",
        "https://cyprus-mail.com/2026/09/10/ecb-raises-rates-as-middle-east-conflict-fuels-inflation-pressures", "secondaire", reconstructed=True),
    src(10, "Bank Rate increased to 4% — November 2026 Monetary Policy Summary and Minutes", "Bank of England", "04/11/2026",
        "https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/november-2026", "primaire"),
    src(11, "Markets price in two ECB hikes by March, easing after summer", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/economy/policy/articles/markets-price-two-ecb-hikes-081928813.html", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(12, "Trump clears way for sale of powerful Nvidia H200 chips to China", "Al Jazeera", "09/12/2025 (contexte, d’après l’adresse)",
        "https://www.aljazeera.com/economy/2025/12/9/trump-clears-way-for-sale-of-powerful-nvidia-h200-chips-to-china", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(13, "Nasdaq Futures Ease After Micron Earnings Fail To Impress Following Strong AI Bounce — NVDA, MU, MRNA, GOOG In Focus", "Yahoo Finance", "17-18/12/2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/nasdaq-futures-ease-micron-earnings-002922815.html", "secondaire"),
    src(14, "Chips Run Again Into Micron Night, Moderna Soars 27% and Lennar Cracks", "Options Oracle (Substack)", "décembre 2026 (date non lue)",
        "https://optionsoracle.substack.com/p/chips-run-again-into-micron-night", "secondaire"),
    src(15, "Dow pops 1,000 points, Nasdaq gains 4% as tech sector leads market rebound", "CNBC", "16/12/2026 (d’après l’adresse ; date contestée)",
        "https://www.cnbc.com/2026/12/16/stock-market-today-live-updates.html", "secondaire", reconstructed=True),
    src(16, "U.S. Stocks Close: short covering sparks a rebound", "Futu News", "décembre 2026 (date non lue)",
        "https://news.futunn.com/en/post/1007713281/us-stocks-close-short-covering-sparks-a-rebound-in-us", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 18 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; le communiqué de la BCE, le procès-verbal de la Banque d’Angleterre du 17/12, "
             "les clôtures américaines du 17/12 (sources contradictoires), le Brent, l’or, le bitcoin et le rendement du 10 ans n’ont pas été retrouvés ; "
             "la probabilité de 81 % d’une hausse, le vote 5-4 et la baisse de Micron en séance prolongée reposent chacun sur un seul article ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
