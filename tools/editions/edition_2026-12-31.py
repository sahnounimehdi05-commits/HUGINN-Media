"""HUGINN Daily Brief — édition n° 039, jeudi 31 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-31.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Jeudi 31 décembre 2026"
ED = "Édition n° 039"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "039")

HEADLINE = ("Dernier jour de 2026 : l’ONU saisie de la frappe sur Cuba, la loi sur les puces d’IA en vigueur demain, et des marchés dont la dernière clôture reste introuvable")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Jeudi 31/12, tôt le matin à Paris : dernières clôtures américaines lues = mardi 29/12/2026 ; aucune clôture du 30/12 trouvée",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Les marchés américains avaient reculé deux séances de suite jusqu’au 29/12, le dix ans clôturant à 5,06 % ; la séance du 30/12 et les minutes de la Fed n’ont pu être lues. "
         "À New York, une réunion du Conseil de sécurité sur la frappe américaine à La Havane était attendue mardi 29/12, sans que son déroulement soit confirmé. "
         "Demain, la loi sur la sécurité des puces d’IA doit devenir effective sans la signature de Donald Trump."),
    chart=dict(
        title="Dernière séance lue, mardi 29/12/2026 : variation des indices américains (%)",
        note=("Variations calculées par HUGINN à partir des clôtures du 28/12 et du 29/12 (AP, Reuters, d’après des extraits repris de l’édition n° 038). "
              "Pas de photographie."),
        bars=[("Dow Jones", -0.05, INK), ("S&P 500", -0.34, INK), ("Nasdaq Comp.", -0.61, INK)],
        xmin=-1.0, xmax=0.0, step=1.0, decimals=2, signed=True),
    big=dict(value="−16 %",
             label="Variation de l’once d’or sur 2026, du 31/12/2025 (4 341,10 $) au 24/12/2026 (3 646,70 $)",
             note="Calcul HUGINN d’après FourWeekMBA ; plus bas annuel de clôture : 3 515,40 $ le 20/11 (Libertex)."),
    stories=[
        ("Cuba devant l’ONU",
         "Réunion du Conseil attendue le 29/12 ; Moscou et Pékin la réclament."),
        ("Puces d’IA : loi demain",
         "Sans signature présidentielle, le texte s’applique au 1er janvier."),
        ("Or : année en repli",
         "Environ −16 % en 2026 malgré la tension géopolitique."),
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
items += item(1, "Marchés : dernière clôture lue, le 29/12", "Marchés", "probable",
              "S&amp;P 500 7 393,40 (−0,3 %), Nasdaq Composite 24 936,33 (−0,6 %), Dow Jones 50 455,94 (environ −0,1 %) le mardi 29/12. Aucun compte rendu de la séance du 30/12 n’a été trouvé. " + ref(1, 2, 3))
items += item(2, "Taux : le dix ans à 5,06 % le 29/12", "Économie", "probable",
              "Rendement des bons du Trésor à dix ans : 5,06 % à la clôture du 29/12. Les minutes de la Fed étaient attendues le 30/12 ; leur contenu n’a pas été lu. " + ref(2, 4))
items += item(3, "Cuba : le Conseil de sécurité sollicité", "Géopolitique", "probable",
              "Cuba, la Russie, la Chine et l’Afrique du Sud ont demandé une réunion d’urgence ; quatre diplomates cités par Reuters la jugeaient probable mardi 29/12. Aucun compte rendu de la réunion n’a été trouvé. " + ref(10, 11, 12, 13))
items += item(4, "Cuba : thèses opposées", "Géopolitique", "probable",
              "Washington dit avoir détruit des drones et des armes menaçant sa sécurité ; l’ambassadeur cubain Ernesto Soberón Guzmán nie tout équipement offensif. Le secrétaire général de l’ONU, António Guterres, parle d’une violation du droit international. " + ref(8, 11, 13))
items += item(5, "Puces d’IA : la loi s’applique demain", "Technologie", "probable",
              "Donald Trump a refusé de signer le texte sur la sécurité des puces face aux adversaires étrangers ; il peut devenir loi sans sa signature le 1er janvier. Le contenu précis n’a pas été lu. " + ref(18, 19))
items += item(6, "Nvidia : Vera Rubin et enquête Groq", "Technologie", "probable",
              "Nvidia a annoncé en 2026 sa plateforme Vera Rubin, dite en pleine production ; le ministère de la Justice examinerait par ailleurs l’accord de 20 Md$ avec Groq (compte rendu de presse). " + ref(15, 16, 20, 21))
items += item(7, "Or : une année en repli", "Marchés", "probable",
              "L’once valait 3 646,70 $ le 24/12, soit environ 16 % de moins qu’à la fin 2025 ; plus bas de clôture annuel : 3 515,40 $ le 20/11. " + ref(5, 6))
items += item(8, "Pétrole et bitcoin : données anciennes", "Marchés", "probable",
              "Brent : 90,80 $ le 24/12 ; bitcoin : environ 48 000 $ le 28/12, sources divergentes selon la recherche. Aucune donnée du 30/12 fiable. " + ref(7, 9))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des titres et extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Édition arrêtée le jeudi 31/12 à 7 h (Paris) : <b>les chiffres de marché sont ceux du 29/12 ou antérieurs, faute de clôture du 30/12 trouvée.</b> Aucun conflit d’intérêts identifié sur les sujets traités. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour le dernier jour de 2026", "title"),
              Spacer(0, 2),
              P("Jeudi 31 décembre : un Conseil de sécurité saisi, une loi sur les puces, des marchés à données retardées.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "50 455,94", "≈ −0,05 %", "Clôture mardi 29/12 " + ref(3)],
    ["S&amp;P 500", "7 393,40", "−0,34 %", "Clôture mardi 29/12 " + ref(1, 3)],
    ["Nasdaq Composite", "24 936,33", "−0,61 %", "Clôture mardi 29/12 " + ref(1, 3)],
    ["Rendement 10 ans (É.-U.)", "5,06 %", "+2,8 pb", "Clôture mardi 29/12 " + ref(2)],
    ["Brent", "90,80 $", "n. d.", "Dernier niveau lu : 24/12 " + ref(7)],
    ["Or (spot)", "3 646,70 $", "−16 % sur 2026", "Niveau du 24/12 " + ref(5)],
    ["Bitcoin", "≈ 48 000 $", "n. d.", "Autour du 28/12, sources divergentes " + ref(9)],
], [96, 70, 100, FULLW - 266])

mk_cols = [
    P("Une année qui se referme sur un trou de données", "sub"),
    P("Les recherches du jour n’ont fourni aucune clôture du mercredi 30/12 ni aucun compte rendu des minutes de la Fed. HUGINN préfère afficher les dernières données vérifiables, datées, plutôt qu’un chiffre reconstitué. Le 29/12, les trois indices américains avaient reculé pour la deuxième séance de suite, avec un dix ans à 5,06 %. " + ref(1, 2, 3) + " " + conf("probable")),
    P("L’or, l’autre grande surprise de 2026", "sub"),
    P("Selon FourWeekMBA, l’once a perdu environ 16 % entre la fin 2025 (4 341,10 $) et le 24/12/2026 (3 646,70 $). Libertex situe le plus bas de clôture annuel à 3 515,40 $ le 20/11 et attribue la faiblesse du métal à la bataille des rendements réels. Un or qui baisse malgré une frappe sur Cuba montre que le prix de l’argent a primé sur la peur. " + ref(5, 6) + " " + conf("probable")),
    P("Bitcoin : un chiffre fragile", "sub"),
    P("Les extraits trouvés donnent environ 48 000 $, mais d’autres notes mêlent des niveaux incohérents ; HUGINN ne retient qu’un ordre de grandeur. " + ref(9) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Année close sur des données retardées : l’or et les taux racontent 2026", "title"),
              Spacer(0, 2),
              P("Dernières clôtures lues : mardi 29 décembre. « n. d. » : donnée non trouvée ou non fiable.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. pb : points de base.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un or en recul de 16 % sur l’année et un dix ans à 5 % <b>disent la même chose : en 2026, le marché a payé le prix de l’argent plus cher que la protection contre la peur.</b> "
                       "Objection : les chiffres d’or sont ceux du 24/12 et reposent sur un seul agrégateur. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["Mer. 30/12", "Minutes de la Fed (réunion de décembre)", "Contenu non lu"],
    ["Jeu. 31/12", "Dernier jour de 2026", "Calendrier"],
    ["01/01/2027", "Loi sur les puces effective ; Bourse américaine fermée", "Récit " + ref(18)],
    ["26-27/01", "Réunion de la Fed (dates de l’édition précédente)", "Non relu"],
], [56, 112, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Le coût de l’argent d’État", "sub"),
    P("Le dix ans américain a clos à 5,06 % le 29/12. Un tel niveau renchérit le crédit hypothécaire et les emprunts d’entreprises et réduit la valeur présente des profits lointains. " + ref(2, 4) + " " + conf("probable")),
    P("Fed : ce que l’on attendait", "sub"),
    P("Les minutes de la réunion de décembre devaient détailler le débat sur de nouvelles hausses ; Business Recorder (Reuters) les présentait comme l’événement de clôture de l’année boursière américaine. Nous n’avons pu lire ni le document ni la réaction du marché. " + ref(8) + " " + conf("probable")),
    P("Énergie : une prime qui s’effrite", "sub"),
    P("Le Brent s’est établi à 90,80 $ le 24/12 ; Khaleej Times évoque un marché pétrolier qui pourrait défier l’excédent d’offre, tandis que l’or et l’argent subissent la pression de la Fed. Aucune donnée plus récente n’a été lue. " + ref(7, 6) + " " + conf("probable")),
    cal,
    P("Aucune publication macroéconomique majeure identifiée hors minutes. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Cinq pour cent : l’année se termine sur le seuil qui a défini 2026", "title"),
              Spacer(0, 2),
              P("La Fed attend janvier ; le marché obligataire n’a pas attendu.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un dix ans à 5 % et un or en baisse <b>montrent que 2027 s’ouvre sur des conditions financières plus strictes que ne le dit le seul taux directeur.</b> "
                       "Objection : nous n’avons pas lu les minutes, qui peuvent infléchir ce récit. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["28/12/2026", "Frappe américaine sur La Havane ; Cuba nie tout armement offensif", ref(8, 11)],
    ["28/12/2026", "Cuba demande une réunion d’urgence du Conseil de sécurité et de l’Assemblée générale", ref(10, 12)],
    ["28/12/2026", "Russie et Chine appuient la demande ; l’Afrique du Sud réclame une action urgente", ref(13, 14)],
    ["29/12/2026", "Réunion du Conseil attendue (10 h, New York) ; issue non trouvée", ref(10, 14)],
    ["À venir", "01/01 : loi sur les puces effective", ref(18)],
], [76, FULLW - 116, 40])

geo_cols = [
    P("Cuba : le terrain se déplace à l’ONU", "sub"),
    P("Après la frappe du 28/12, la discussion passe du militaire au juridique. Cuba demande des réunions du Conseil de sécurité et de l’Assemblée générale ; la Russie et la Chine appuient la demande, de même que l’Afrique du Sud. Quatre diplomates cités par Reuters jugeaient une réunion probable mardi 29/12. " + ref(10, 12, 13, 14) + " " + conf("probable")),
    P("Des récits incompatibles", "sub"),
    P("Donald Trump justifie l’opération par la destruction de drones et d’autres armes, évoquant même des torpilles ; l’ambassadeur cubain Ernesto Soberón Guzmán dément. Guterres, secrétaire général sortant, juge la frappe contraire au droit international. Trump dit ne pas connaître ces accusations. Aucun élément indépendant ne tranche. " + ref(8, 11, 13, 15) + " " + conf("probable")),
    P("Pas de sanction possible", "sub"),
    P("Les États-Unis disposent d’un droit de veto : un texte contraignant contre eux est improbable. Des responsables disent que la frappe était limitée et qu’aucune autre n’était prévue ; nous n’avons pas pu le vérifier. Le Conseil sert donc de tribune plus que de tribunal. " + ref(10, 11) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Cuba : le Conseil de sécurité, une tribune sans sanction", "title"),
              Spacer(0, 2),
              P("La bataille des légitimités se joue devant l’ONU ; le veto américain en borne l’effet.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que change la loi du 1er janvier ?",
            "Donald Trump a déclaré qu’il ne signerait pas le texte bipartisan sur la sécurité des puces face aux adversaires étrangers, mais celui-ci peut devenir loi sans sa signature. Nous n’avons pas lu le texte : ses obligations exactes restent à vérifier. " + ref(18, 19) + " " + conf("probable"))
tech1 += qa("2. Où en est Nvidia ?",
            "Nvidia présente Vera Rubin comme une plateforme de six nouvelles puces, annoncée au CES de janvier 2026 puis confirmée en pleine production en mars. Les délais de livraison réels ne sont pas lus. " + ref(15, 16, 17) + " " + conf("probable"))
tech1 += qa("3. Et l’enquête sur Groq ?",
            "Le ministère de la Justice examinerait l’accord de 20 Md$ entre Nvidia et Groq, d’après la presse ; les sénateurs Warren et Blumenthal avaient posé la question en mars. Aucune issue connue. " + ref(20, 21, 22) + " " + conf("probable"))
tech1 += qa("4. Qui profite d’un texte sans signature ?",
            "Un président qui refuse de signer sans mettre de veto garde la distance avec le texte tout en laissant le Congrès l’emporter. C’est une lecture de HUGINN, non un fait établi. " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "Les textes d’application au département du Commerce, les décisions d’exportation vers la Chine et la suite donnée par le ministère de la Justice.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Puces d’IA : la politique rattrape l’industrie", "title"), Spacer(0, 2),
              P("Nvidia livre sa nouvelle génération pendant que Washington encadre les exportations et examine ses accords.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("La puce d’IA est devenue un objet de politique publique <b>avant d’être un produit : exportations, antitrust et sécurité s’y croisent, et les entreprises doivent désormais gérer trois régulateurs en même temps.</b> "
                       "Objection : sans le texte de la loi, la portée réelle reste incertaine. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Ce que l’on sait", "sub"),
    P("Le texte porte sur la sécurité des puces à destination d’adversaires étrangers. Donald Trump a annoncé le 27/12 qu’il ne le signerait pas, mais la procédure permet qu’il entre en vigueur sans sa signature le 1er janvier. Les extraits cités évoquent le secrétaire au Commerce, Howard Lutnick, dans l’adresse de la page ; la place exacte du département dans l’application n’est pas lue. " + ref(18, 19)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Le Congrès veut afficher une fermeté vis-à-vis de la Chine ; l’exécutif préfère garder la main sur les licences d’exportation, outil de négociation ; Nvidia plaide pour le maintien de marchés ouverts. <i>Lecture HUGINN, non vérifiée.</i> " + conf("spéculatif")),
    P("Contradiction à signaler", "sub"),
    P("Un texte voté par les deux partis et rejeté en parole par le président coexistent : la loi s’impose sans que l’exécutif en revendique la paternité. Les sources disponibles décrivent le refus sans en expliquer les motifs. " + ref(18, 19) + " " + conf("probable")),
]
deep_tbl = table([
    ["Élément", "Ce que disent les sources", "Incertitude"],
    ["Signature", "Refusée par Trump le 27/12", "Motifs non lus"],
    ["Entrée en vigueur", "1er janvier 2027, sans signature", "Texte non lu"],
    ["Application", "Département du Commerce (cité)", "Règles non publiées"],
], [88, (FULLW - 16) / 2 - 156, 68])
deep2 = [deep_tbl,
         P("Sources : " + ref(18, 19), "note"),
         P("Analyse : une loi sans parrain, une application sans règles", "sub"),
         P("<i>Calcul HUGINN : tant que les textes d’application ne sont pas publiés, les entreprises de semi-conducteurs doivent arbitrer entre prudence de conformité et pression commerciale. Le risque porte moins sur l’entrée en vigueur que sur l’interprétation : un texte appliqué avec lenteur laisse un flou profitable aux acteurs établis.</i>"),
         P("Trois scénarios pour le premier trimestre 2027", "sub"),
         P("<b>A. Application stricte</b> : le Commerce publie vite des règles contraignantes. " + conf("spéculatif")),
         P("<b>B. Application lente</b> : les règles tardent, le flou persiste. " + conf("spéculatif")),
         P("<b>C. Contournement</b> : l’exécutif négocie des dérogations de fait. " + conf("spéculatif")),
         P("<i>À surveiller : tout avis du département du Commerce, les licences accordées pour la Chine.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Une loi sur les puces que le président ne signe pas", "title"),
              Spacer(0, 2),
              P("Une entrée en vigueur demain, des règles d’application encore inconnues, et un exécutif qui garde ses distances.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Une loi qui s’applique sans parrain <b>déplace le pouvoir réel vers ceux qui écrivent les règles d’application, pas vers ceux qui l’ont votée.</b> "
                       "Objection : le texte n’a pas été lu ; cette analyse repose sur des titres d’articles. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Une piste examinée, écartée."),
    opp("Piste", "Un service de vérification de la provenance et de l’usage final des puces d’IA pour des revendeurs et des opérateurs de centres de données, si la loi du 1er janvier impose des contrôles. Le besoin serait réel, mais le contenu du texte n’a pas été lu et les règles d’application n’existent pas encore. " + ref(18, 19)),
    opp("Pourquoi l’écarter", "Aucun acheteur identifié, aucun cahier des charges publié : un produit de conformité ne se construit pas avant la règle."),
    opp("Prochain test", "Lire le texte de la loi et les premiers avis du département du Commerce ; si des obligations de traçabilité chiffrées apparaissent, interroger quelques revendeurs sur leur budget de conformité. Sans cela, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : une piste écartée", "title"),
              Spacer(0, 2),
              P("Un texte de loi encore illisible ne crée pas un marché.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Écarter une piste est une information : <b>un produit de conformité sans règle publiée est un pari sur un texte que personne n’a encore lu.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>taux neutre</b> (souvent noté r*) est le taux d’intérêt réel de court terme qui ne stimule ni ne freine l’économie lorsque l’emploi est plein et l’inflation à sa cible. Il ne s’observe pas : il s’estime par des modèles, et ces estimations varient et se révisent. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Si le taux directeur dépasse le taux neutre, la politique monétaire est restrictive ; s’il lui est inférieur, elle est accommodante. Quand la Fed envisage de nouvelles hausses et que le dix ans dépasse 5 %, le débat porte en réalité sur le niveau du taux neutre : s’il est plus haut qu’on ne le croyait, les taux actuels sont moins restrictifs qu’il n’y paraît. " + ref(2, 8)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un taux neutre relevé justifie des taux durablement élevés sans que la banque centrale soit « dure ». Mais comme il n’est pas mesurable, il sert souvent de justification après coup : il faut regarder l’inflation et le crédit réels, pas seulement le modèle."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : avec une inflation cible de 2 % et un taux neutre réel de 1 %, le taux neutre nominal vaut 3 %. Un taux directeur de 4 % serait alors restrictif d’un point ; si le taux neutre réel est en fait de 2 %, le taux neutre nominal passe à 4 % et la politique devient neutre."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les projections de taux à long terme publiées par la Fed.", "bodyl"),
    P("– L’écart entre le taux à dix ans et le taux directeur.", "bodyl"),
    P("– L’évolution du crédit et de l’inflation sous-jacente.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le taux neutre : le repère que personne ne voit", "title"),
              Spacer(0, 2),
              P("Comment juger si une politique monétaire est dure ou souple.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le taux neutre rappelle que <b>juger une banque centrale suppose un repère inobservable : toute polémique sur sa dureté est aussi une polémique sur ce chiffre.</b> "
                       "L’exemple est un calcul d’école, non une mesure du marché du jour.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un or en baisse de 16 % malgré les tensions montre que le prix de l’argent a dominé 2026. " + ref(5, 6), "bodyl"),
    P("– Une frappe contestée se règle d’abord à l’ONU, mais le veto en borne l’effet. " + ref(10, 11), "bodyl"),
    P("– La puce d’IA est désormais un objet de loi avant d’être un produit. " + ref(18, 19), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("31/12 : dernier jour de 2026 ; 01/01 : loi sur les puces et marchés américains fermés. " + ref(18)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("Textes d’application du Commerce ; réunion de la Fed fin janvier ; suite de l’enquête Nvidia–Groq. " + ref(21, 22)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un dix ans durablement au-dessus de 5 %. " + ref(2) + " " + conf("probable"), "bodyl"),
    P("– Une escalade autour de Cuba malgré la tribune de l’ONU. " + ref(8, 10) + " " + conf("spéculatif"), "bodyl"),
    P("– Une application confuse de la loi sur les puces. " + ref(18, 19) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le rapport entre rendements réels et or. " + ref(5, 6), "bodyl"),
    P("– La régulation croisée des puces d’IA. " + ref(18, 20), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Détente des taux", "Minutes ou données moins fermes que prévu",
     "Dix ans sous 5 %, actions soutenues"],
    ["B. Statu quo tendu", "Pas de nouvelle information en début d’année",
     "Marchés étroits, or sans direction"],
    ["C. Choc de taux", "Hausse de la Fed confirmée en janvier",
     "Rendements plus hauts, actions sous pression"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un or en repli, un dix ans à 5 %, une loi sans signature : 2026 se termine sur des incertitudes de règles.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>2027 s’ouvre sur des incertitudes de règles plus que de technologie</b> : niveau du taux neutre, application de la loi sur les puces, issue des différends diplomatiques. "
               "La donnée à attendre est la première décision de la Fed en janvier. "
               "Objection : un choc imprévu, politique ou financier, ferait passer ces sujets au second plan. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "S&P 500, Nasdaq end lower as AI worries, rising yields stir caution", "The Standard (Hong Kong)", "29/12/2026 (titre lu dans la recherche ; reprise de l’édition n° 038)",
        "https://thestandard.com.hk/finance/article/352645/SP-500-Nasdaq-end-lower-as-AI-worries-rising-yields-stir-caution", "secondaire"),
    src(2, "US stocks retreat as bond yields rise ahead of Fed minutes", "France 24 (AFP)", "29/12/2026 (titre lu dans la recherche ; reprise de l’édition n° 038)",
        "https://www.france24.com/en/live-news/20261229-asian-markets-bounce-after-selloff-as-cuba-fears-subside-for-now", "secondaire"),
    src(3, "Stocks close lower on Wall Street as another pullback in big tech shares weighs on market", "Fox 16 (dépêche AP)", "29/12/2026 (titre lu dans la recherche ; reprise de l’édition n° 038)",
        "https://www.fox16.com/news/business/ap-asian-shares-advance-despite-losses-in-u-s-technology-stocks-after-strikes-on-cuba/", "secondaire"),
    src(4, "US Treasury yields near 5%: will crypto face more pain in 2027?", "The Coin Republic", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.thecoinrepublic.com/2026/12/28/us-treasury-yields-near-5-will-crypto-face-more-pain-in-2027/", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(5, "71 drawn barrels for the end of 2025 and 40 for December 24, 2026: how much Brent oil one ounce of gold could buy", "FourWeekMBA", "24/12/2026 (titre lu dans la recherche)",
        "https://fourweekmba.com/gold-silver-copper-oil-prices-2026-compared/", "secondaire"),
    src(6, "2026 commodities: why oil swung on geopolitics while gold fought real yields", "Libertex", "décembre 2026 (titre reconstitué d’après l’adresse de la page, date non lue)",
        "https://libertex.com/news/2026-commodities-why-oil-swung-geopolitics-while-gold-fought-real-yields", "secondaire"),
    src(7, "Brent steadies at US$90.80 a barrel on Christmas Eve", "Nation Thailand", "24/12/2026 (reprise de l’édition n° 038)",
        "https://www.nationthailand.com/news/world/40075037", "secondaire"),
    src(8, "Wall Street week ahead: Investors eye Fed minutes to close out volatile US stocks year", "Business Recorder (Reuters)", "décembre 2026 (date non lue ; reprise de l’édition n° 038)",
        "https://www.brecorder.com/news/40455582/wall-street-week-ahead-investors-eye-fed-minutes-to-close-out-volatile-us-stocks-year", "secondaire"),
    src(9, "Oil prices may defy supply glut as gold, silver face Fed rate pressure", "Khaleej Times", "fin décembre 2026 (titre lu dans la recherche, date non lue)",
        "https://www.khaleejtimes.com/oil-prices-may-defy-supply-glut-as-gold-silver-face-fed-rate-pressure", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(10, "Cuba calls for emergency meeting of UN Security Council after US strikes", "Devdiscourse (dépêche)", "28/12/2026 (titre lu dans la recherche)",
        "https://www.devdiscourse.com/article/international/4026364-cuba-calls-for-emergency-meeting-of-un-security-council-after-us-strikes", "secondaire"),
    src(11, "Cuba denies developing drone weapons to attack US, calls for emergency UN meeting", "Fox News", "28/12/2026 (titre lu dans la recherche)",
        "https://www.foxnews.com/politics/cuba-denies-developing-drone-weapons-attack-us-calls-emergency-un-meeting", "secondaire"),
    src(12, "South Africa condemns US strikes on Cuba, urges emergency UN action", "Political.org", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://political.org/2026/12/28/south-africa-condemns-us-strikes-on-cuba-urges-emergency-un-action/", "secondaire"),
    src(13, "Russia and China urge the Security Council to hold an urgent meeting over the US attack on Cuba", "Democrata", "28/12/2026 (titre lu dans la recherche)",
        "https://www.democrata.es/en/international/russia-and-china-urge-the-security-council-to-hold-an-urgent-meeting-over-the-us-attack-on-cuba/", "secondaire"),
    src(14, "Cuba’s ambassador to UN calls US military attack ‘unacceptable assault on Cuba’s sovereignty’", "ITV News", "28/12/2026 (titre lu dans la recherche)",
        "https://www.itv.com/news/2026-12-28/cubas-ambassador-to-un-calls-us-military-attack-unacceptable-assault-on-cubas-sovereignty", "secondaire"),
    src(15, "United Nations calls for maximum restraint after US military strikes against Cuba and warns against further escalation", "DEFCON Level", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.defconlevel.com/alert/2026-12-28-united-nations-calls-for-maximum-restraint-after-us-military-strikes-against-cuba-and-warns-against-further-escalation", "secondaire"),
]))
G.append(("Technologie et IA", [
    src(16, "NVIDIA Kicks Off the Next Generation of AI With Rubin — Six New Chips, One Incredible AI Supercomputer", "Nvidia (salle de presse)", "janvier 2026 (titre lu dans la recherche, date exacte non lue)",
        "https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer", "primaire"),
    src(17, "NVIDIA Vera Rubin Opens Agentic AI Frontier", "Nvidia (relations investisseurs)", "16/03/2026 (titre lu dans la recherche)",
        "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Vera-Rubin-Opens-Agentic-AI-Frontier/", "primaire"),
    src(18, "Trump says he won’t sign chips export control bill but it can become law without him", "CTV News (dépêche AP)", "27/12/2026 (titre lu dans la recherche ; reprise de l’édition n° 038)",
        "https://www.ctvnews.ca/business/article/trump-says-he-wont-sign-chips-export-control-bill-but-it-can-become-law-without-him/", "secondaire"),
    src(19, "Trump rejects bipartisan bill on chip security for foreign adversaries", "The Philadelphia Inquirer", "27/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.inquirer.com/news/nation-world/trump-reject-bipartisan-bill-chip-security-foreign-adversaries-lutnick-20261227.html", "secondaire"),
    src(20, "Nvidia is reportedly being investigated by the DOJ over its biggest ever deal, a $20 billion non-exclusive agreement with Groq", "PC Gamer", "2026 (date non lue)",
        "https://www.pcgamer.com/uk/hardware/nvidia-is-reportedly-being-investigated-by-the-doj-over-its-biggest-ever-deal-a-usd20-billion-non-exclusive-agreement-with-groq/", "secondaire"),
    src(21, "DOJ reportedly probes Nvidia-Groq deal for antitrust concerns", "TechTarget", "2026 (titre lu dans la recherche, date non lue)",
        "https://www.techtarget.com/it-infrastructure/news/366650378/DOJ-reportedly-probes-Nvidia-Groq-deal-for-antitrust-concerns", "secondaire"),
    src(22, "Warren, Blumenthal question whether Nvidia’s $20 billion Groq deal is attempt to avoid antitrust laws", "Sénat américain, bureau d’Elizabeth Warren", "23/03/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.warren.senate.gov/newsroom/press-releases/warren-blumenthal-question-whether-nvidias-20-billion-groq-deal-is-attempt-to-avoid-antitrust-laws", "primaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme de titres et d’extraits de recherche le 31 décembre 2026. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Les sources 16, 17 et 22 sont primaires mais n’ont été lues que sous forme d’extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés de titres et d’extraits ; aucune clôture du 30/12, aucun contenu des minutes de la Fed ni compte rendu de la réunion du Conseil de sécurité n’ont été trouvés ; les cours du Brent, de l’or et du bitcoin datent du 24 au 28/12 et le bitcoin est incertain ; le recul du Dow est calculé par HUGINN ; le contenu de la loi sur les puces n’a pas été lu ; l’enquête Nvidia–Groq vient de comptes rendus de presse ; la définition de la page 9 est générale. Aucun conflit d’intérêts identifié.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
