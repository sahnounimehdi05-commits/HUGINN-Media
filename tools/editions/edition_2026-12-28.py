"""HUGINN Daily Brief — édition n° 036, lundi 28 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-28.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Lundi 28 décembre 2026"
ED = "Édition n° 036"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "036")


HEADLINE = ("Pétrole en hausse d’environ 49 % sur l’année, Fed attendue en janvier, loi sur les puces sans signature rapportée : les marchés rouvrent sous tension")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Lundi 28/12, tôt le matin à Paris : dernières clôtures américaines du jeudi 24/12/2026 ; Wall Street rouvre lundi ; bitcoin : cotation continue",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("À une semaine de 2027, le Brent gagne environ 49 % depuis janvier, la Fed a relevé deux fois ses taux en 2026 et les marchés en anticipent au moins deux autres. "
         "La loi sur les puces, promise par Donald Trump jeudi, n’a pas de signature rapportée dans nos sources. "
         "En Ukraine, la trêve de Noël a laissé place à deux autres pauses annoncées, du 31/12 au 2/01 puis autour du 6 au 8/01."),
    chart=dict(
        title="Bilan 2026 à date : Brent, S&P 500, or, bitcoin (variation depuis le 1er janvier, %)",
        note=("Dates d’arrêt différentes : Brent ≈ +49 % (récit du 23/12), S&P 500 ≈ +5 % (Reuters, jeudi 24/12), or ≈ −16 % (Kalkine, vers le 18-22/12), "
              "bitcoin −43,4 % (cryptobriefing, 25/12 à midi ET). Extraits de recherche, pages non ouvertes. Pas de photographie."),
        bars=[("Brent", 49, INK), ("S&P 500", 5, INK), ("Or", -16, INK), ("Bitcoin", -43, INK)],
        xmin=-60, xmax=60, step=20, decimals=0, signed=True),
    big=dict(value="+49 %",
             label="Hausse du Brent depuis le 1er janvier 2026, au-dessus de 93 $ le baril le 22/12 (clôture)",
             note="Un récit du 23/12 ; le pétrole a reculé ce jour-là, sans tendance confirmée."),
    stories=[
        ("Fed en janvier",
         "Deux hausses en 2026, au moins deux de plus attendues en 2027."),
        ("Trêves en Ukraine",
         "31/12-2/01 puis vers le 6-8/01 ; Poutine parle de violations « mineures »."),
        ("Puces : pas de signature",
         "Promise jeudi 24/12 ; aucune promulgation rapportée."),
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
items += item(1, "Fed : deux hausses en 2026, au moins deux autres attendues en 2027", "Économie", "probable",
              "Selon Reuters, la Fed a relevé ses taux de 0,25 point à deux reprises en 2026 et laissé entendre d’autres hausses en 2027 ; les marchés en pricent au moins deux, dont une fin janvier (données LSEG). Les minutes de la dernière réunion sont attendues mercredi, d’après ce récit (date non recoupée avec le calendrier de la Fed). " + ref(1, 7))
items += item(2, "Pétrole : +49 % depuis janvier, mais une volatilité de fin d’année", "Marchés", "probable",
              "Le Brent a clos au-dessus de 93 $ le 22/12 (+3,6 %) après des attaques de pétroliers dans le Golfe, puis reculé le 23/12 quand Donald Trump a dit n’avoir aucun plan immédiat de frappe contre l’Iran. Un récit chiffre la hausse annuelle à environ 49 %. " + ref(8, 9, 10))
items += item(3, "Loi sur les puces : promesse, pas de signature rapportée", "Géopolitique", "probable",
              "Jeudi 24/12, Donald Trump a dit à NBC : « C’est un texte qui peut causer beaucoup de problèmes, mais je vais le signer ». Adoptée 331–0 à la Chambre et à l’unanimité au Sénat, la loi n’a, dans nos sources, ni date de promulgation ni date d’entrée en vigueur. " + ref(11, 12, 13))
items += item(4, "Ukraine : deux trêves annoncées, une troisième proposée", "Géopolitique", "probable",
              "Moscou et Kyiv ont accepté mi-décembre deux pauses : du 31/12 au 2/01 et du 6 au 8/01 (une source donne le 5 au 7). Vladimir Poutine juge la trêve de Noël « largement respectée » et ses violations mineures ; Volodymyr Zelensky a demandé de les prolonger. " + ref(15, 16, 17, 18))
items += item(5, "Dernières clôtures américaines : jeudi 24/12", "Marchés", "probable",
              "Séance écourtée : Dow Jones 50 539,15 (+0,86 %), S&amp;P 500 7 430,93 (+0,71 %), Nasdaq Composite 25 187,15 (+0,63 %). Wall Street rouvre ce lundi. Données reprises de nos éditions précédentes, non relues aujourd’hui. " + ref(2, 3))
items += item(6, "Taux à 5 %, noyau d’inflation à 3,4 %", "Économie", "probable",
              "Rendement à dix ans : 5,02 % le 24/12 ; inflation sous-jacente PCE de novembre : 3,4 %, plus haut depuis fin 2023 ; environ 85 % de chances de hausse en janvier selon un récit de marché. " + ref(6, 7))
items += item(7, "Bitcoin : deuxième Noël de baisse d’affilée, à ≈ 50 000 $", "Marchés", "probable",
              "Bitcoin entre 46 800 et 50 500 $ le jour de Noël, 49 559 $ à midi ET (−43,4 % sur 2026, ≈ 60,7 % sous son record de 126 080 $). Aucun cours du 26 ou du 27/12 trouvé. " + ref(4, 5))
items += item(8, "Anthropic : record de 157,05 $ le 24/12", "Technologie", "probable",
              "Le titre a gagné 2,71 % jeudi, pour une valeur d’environ 2 000 Md$ ; déblocages d’actions à partir du 5/01/2027. <b>Conflit d’intérêts : page 7.</b> " + ref(20, 21))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Édition arrêtée le lundi 28/12 à 7 h (Paris), avant l’ouverture des marchés : les valeurs sont les dernières clôtures disponibles, datées. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant la réouverture des marchés", "title"),
              Spacer(0, 2),
              P("Lundi 28 décembre : un pétrole à +49 % sur l’année, une Fed qui prépare janvier, une loi sur les puces en attente de signature.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 430,93", "+0,71 % (≈ +5 % sur 2026)", "Clôture jeudi 24/12 (séance écourtée) " + ref(1, 2, 3)],
    ["Dow Jones", "50 539,15", "+0,86 %", "Clôture jeudi 24/12 " + ref(2)],
    ["Nasdaq Composite", "25 187,15", "+0,63 %", "Clôture jeudi 24/12 " + ref(2)],
    ["Rendement 10 ans (É.-U.)", "5,02 %", "n. d.", "Clôture jeudi 24/12 " + ref(7)],
    ["Brent", "> 93 $", "+3,6 % ce jour-là", "Clôture mardi 22/12 " + ref(9)],
    ["Bitcoin", "49 559 $", "−43,4 % sur 2026", "Cotation 25/12, midi ET " + ref(5)],
    ["Or (an 2026)", "n. d.", "≈ −16 %", "Récapitulatif arrêté vers le 18-22/12 " + ref(10)],
    ["Anthropic (ANT)", "157,05 $", "+2,71 %", "Clôture jeudi 24/12 " + ref(20, 21)],
], [96, 70, 100, FULLW - 266])

mk_cols = [
    P("Une réouverture sans prix frais", "sub"),
    P("Les marchés américains rouvrent ce lundi ; aucun cours d’actions, d’or ou de taux postérieur au 24/12 n’a été trouvé, et le dernier Brent lu est celui du 22/12. Le tableau ne comporte donc aucune donnée de la séance du lundi. " + conf("confirmé")),
    P("Le pétrole, de nouveau moteur", "sub"),
    P("Le Brent a gagné 13 % en cinq séances avant de reculer le 23/12 : un marché qui réagit aux déclarations sur l’Iran autant qu’aux barils. Les attaques de pétroliers dans le Golfe et la revendication houthie de frappes sur des sites saoudiens sont les causes citées, sans que nous les ayons vérifiées. " + ref(8, 9) + " " + conf("probable")),
    P("Un S&amp;P 500 à 5 % de son record", "sub"),
    P("Le S&amp;P 500 gagne environ 5 % sur l’année, mais reste à environ 5 % de son record d’octobre (7 818,93, calcul HUGINN) ; la Fed et le noyau d’inflation fixent la suite. " + ref(1, 2) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Avant la cloche : ce que l’on sait, ce que l’on ignore", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 24 décembre ; marchés américains fermés vendredi, rouverts lundi 28.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. « n. d. » : donnée non trouvée.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le pétrole à +49 % <b>fait de l’énergie la variable que les banques centrales ne contrôlent pas : une Fed qui resserre face à une inflation importée risque de payer deux fois.</b> "
                       "Objection : le chiffre annuel vient d’un seul récit et les dates d’arrêt diffèrent. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["28/12", "Réouverture des marchés américains", "Calendrier"],
    ["Mer. 30/12", "Minutes de la Fed (Reuters)", "Récit " + ref(1)],
    ["31/12-2/01", "Première trêve, Ukraine", "Récit " + ref(15)],
    ["05/01/2027", "Déblocages d’actions Anthropic", "Récit " + ref(20)],
    ["Fin janvier", "Réunion de la Fed (26-27/01)", "Récit " + ref(7)],
], [56, 112, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Deux hausses faites, deux autres pricées", "sub"),
    P("Selon Reuters, la Fed a relevé ses taux à deux reprises de 25 points de base en 2026 ; les marchés en prévoient au moins deux autres en 2027, dont une à la réunion de fin janvier. Le PCE sous-jacent de novembre, à 3,4 %, est au plus haut depuis fin 2023. " + ref(1, 6, 7) + " " + conf("probable")),
    P("Un dix ans à 5 %, un coût du capital qui monte", "sub"),
    P("Avec un rendement à 5,02 % le 24/12, l’État américain emprunte à un coût que les entreprises les plus endettées ne peuvent plus ignorer. Le lien avec le pétrole est indirect : une énergie plus chère nourrit l’inflation qui justifie les hausses (lecture HUGINN). " + ref(6, 7) + " " + conf("spéculatif")),
    P("L’Agence internationale de l’énergie voit un excédent", "sub"),
    P("Le rapport de décembre de l’AIE, cité par un récit, projette en 2027 une production mondiale de 106,9 Mb/j, environ 2,5 Mb/j au-dessus de la demande. C’est un scénario de prix à la baisse, que l’escalade dans le Golfe peut démentir. Le rapport n’a pas été lu. " + ref(9) + " " + conf("probable")),
    cal,
    P("Aucune publication macroéconomique majeure identifiée ce lundi. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une banque centrale qui resserre, un pétrole qui s’emballe", "title"),
              Spacer(0, 2),
              P("Fin d’année calme en données, mais la politique monétaire de janvier se joue maintenant.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Le contraste entre un excédent pétrolier projeté pour 2027 et des prix à +49 % en 2026 <b>dit que le marché paie aujourd’hui le risque, non la rareté.</b> "
                       "Objection : les chiffres de l’AIE et du Brent viennent de récits, non des sources. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["11-12/12/2026", "Moscou et Kyiv acceptent deux pauses de fin d’année", ref(15)],
    ["22/12/2026", "Brent au-dessus de 93 $ après des attaques de pétroliers", ref(9)],
    ["24/12/2026", "Trump : « je vais le signer » ; début de la trêve de Noël", ref(11, 16)],
    ["25/12/2026", "Pékin promet des contre-mesures ; Poutine juge la trêve « largement respectée » (date non lue)", ref(11, 17)],
    ["À venir", "Signature ; mesures chinoises ; trêves des 31/12 et 6-8/01", ref(15, 18)],
], [76, FULLW - 116, 40])

geo_cols = [
    P("Une loi qui vise aussi les alliés", "sub"),
    P("Selon les récits, le texte renforce le droit de regard du Congrès sur les exportations de puces avancées, exige un suivi des puces contre la contrebande et durcit les restrictions que les alliés appliquent à l’exportation d’équipements vers la Chine ; les H200 pourraient rester vendables avec un préavis de 15 jours au Congrès. " + ref(11, 12, 14) + " " + conf("probable")),
    P("Pékin : contre-mesures conditionnelles", "sub"),
    P("La Chine promet de protéger ses entreprises « résolument » si la loi est promulguée, et envisage, selon Reuters, des restrictions plus larges sur les terres rares. L’accord de Busan, prolongé, ne couvre pas les contrôles à l’exportation. " + ref(11, 19) + " " + conf("probable")),
    P("Ukraine : trois pauses, des récits qui divergent", "sub"),
    P("Les parties ont accepté deux pauses (31/12-2/01 et 6-8/01) ; Poutine juge celle de Noël largement respectée et dit n’avoir reçu aucune demande de prolongation, alors que des récits du 25/12 faisaient état d’un refus de Moscou. Kyiv et l’Europe proposent de réunir les trois pauses. Les violations sont contestées. " + ref(15, 16, 17, 18) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces et trêves : tout dépend de ce qui sera réellement appliqué", "title"),
              Spacer(0, 2),
              P("La loi n’est pas encore promulguée ; les pauses ukrainiennes sont courtes et contestées.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Où en est la signature ?",
            "Trump a dit jeudi qu’il signerait ; nous n’avons trouvé aucun récit de promulgation au 28/12, ni date d’entrée en vigueur. L’absence de preuve n’est pas une preuve d’absence. " + ref(11, 12) + " " + conf("probable"))
tech1 += qa("2. Que change le texte pour les entreprises ?",
            "Suivi des puces, vérification qu’elles restent là où elles sont exportées, préavis de 15 jours au Congrès pour des licences visant des puces moins avancées comme les H200. " + ref(11, 14) + " " + conf("probable"))
tech1 += qa("3. Qui d’autre est concerné ?",
            "Les alliés qui exportent des équipements de fabrication de puces vers la Chine : le texte les pousse à durcir leurs règles. Reste à connaître le mécanisme. " + ref(11) + " " + conf("probable"))
tech1 += qa("4. Quel lien avec Anthropic ?",
            "Aucun fait d’entreprise lié à la loi n’est annoncé. L’action a clos à un record de 157,05 $ le 24/12 ; les déblocages commencent le 5/01/2027. " + ref(20, 21) + " " + conf("probable"))
tech1 += qa("5. Que surveiller ?",
            "La promulgation, les textes d’application, la liste des puces et destinataires visés, la réaction chinoise sur les terres rares.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("La loi sur les puces : une signature attendue, un mécanisme à lire", "title"), Spacer(0, 2),
              P("Voté sans opposition, le texte déplace le contrôle des exportations vers le Congrès et vers les alliés.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un texte voté 331 à 0 puis jugé « risqué » par celui qui doit le signer <b>révèle moins un désaccord sur la Chine qu’une lutte sur qui décide des licences : le Congrès ou l’exécutif.</b> "
                       "Objection : le contenu n’a été lu que par résumés. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action est citée dans cette édition, et dont les fournisseurs de calcul pourraient être concernés par la loi examinée. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation et s’est limité à rapporter des faits sourcés. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Texte adopté par 331 voix contre 0 ; engagement de signature jeudi ; préavis de 15 jours pour certaines licences ; suivi des puces ; pression sur les équipements exportés par les alliés ; menace chinoise. " + ref(11, 12, 14)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La Maison-Blanche gagne à signer tout en gardant la main sur l’application ; Pékin gagne à rendre la menace crédible avant la promulgation ; les fabricants d’équipements des pays alliés gagnent à plaider pour des exemptions. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Mécanisme", "Ce qu’il vise", "Incertitude"],
    ["Préavis de 15 jours", "Contrôle du Congrès", "Périmètre exact"],
    ["Suivi des puces", "Contrebande", "Techniques non lues"],
    ["Équipements des alliés", "Chaîne de fabrication", "Mécanisme non lu"],
], [88, (FULLW - 16) / 2 - 156, 68])
deep2 = [deep_tbl,
         P("Sources : " + ref(11, 14), "note"),
         P("Analyse : l’équipement, plus que la puce, est la variable décisive", "sub"),
         P("<i>Calcul HUGINN : une puce vendue peut être remplacée ; une machine de fabrication qui ne l’est pas bloque une filière. Si le texte oblige effectivement les alliés à restreindre leurs ventes d’équipements, la pression se déplace de Nvidia vers les fabricants européens et japonais ; cela explique leurs critiques et la riposte chinoise ciblée sur les terres rares, qui touche les mêmes chaînes. Rien de cela n’est lu dans le texte lui-même.</i>"),
         P("Trois scénarios pour janvier", "sub"),
         P("<b>A. Signature discrète</b> : promulgation, application lente, riposte chinoise symbolique. " + conf("spéculatif")),
         P("<b>B. Escalade</b> : promulgation, restrictions chinoises sur les terres rares. " + conf("spéculatif")),
         P("<b>C. Marchandage</b> : exemptions pour les alliés contre licences chinoises. " + conf("spéculatif")),
         P("<i>À surveiller : date de promulgation, textes d’application, annonces du ministère chinois du Commerce.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Ce que la loi change vraiment : les machines, pas seulement les puces", "title"),
              Spacer(0, 2),
              P("Trois mécanismes rapportés, et une lecture sur qui en sort exposé.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Une loi sur les puces <b>se juge moins à ce qu’elle interdit qu’à qui, dans la chaîne, doit changer de comportement.</b> "
                       "Objection : les mécanismes décrits viennent de résumés, pas du texte. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Deux pistes examinées, écartées."),
    opp("Piste 1", "Un service de cartographie des fournisseurs d’équipements et des licences pour les industriels exposés au texte sur les puces. Besoin plausible, mais le texte n’est pas confirmé promulgué ni lu, et l’application est incertaine ; les éditions précédentes avaient déjà écarté des pistes de conformité voisines. " + ref(11, 14)),
    opp("Piste 2", "Un suivi de transport pétrolier et d’assurance du risque de guerre pour négociants d’énergie, à partir des attaques de pétroliers dans le Golfe. Besoin réel mais marché occupé par des acteurs établis du courtage et du renseignement maritime ; aucun prix, client ni lacune précise trouvés dans les extraits. " + ref(8, 9)),
    opp("Pourquoi n’en retenir aucune", "Aucun acheteur identifié, aucun prix, aucune donnée de demande ; une semaine de fin d’année ne suffit pas à étayer une thèse."),
    opp("Prochain test", "Après la promulgation et les règles d’application, vérifier si des entreprises annoncent des dépenses de conformité chiffrées. Sans cela, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : deux pistes écartées", "title"),
              Spacer(0, 2),
              P("Aucune donnée de demande ni annonce suffisante pour fonder une thèse.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Dire qu’une opportunité n’existe pas est aussi une information : <b>mieux vaut constater un vide que bâtir une thèse sur un besoin supposé.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("La <b>prime de risque géopolitique</b> d’un prix est la part de ce prix qui ne reflète ni l’offre ni la demande observées, mais la probabilité d’une rupture d’approvisionnement : détroit fermé, installation attaquée, sanctions. Elle monte dans les titres et disparaît quand la menace s’éloigne. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Le Brent a gagné 13 % en cinq séances puis cédé quand Donald Trump a écarté un plan de frappe immédiat, alors que l’AIE projette un excédent d’offre en 2027. Quand le prix bouge plus avec les déclarations qu’avec les stocks, la prime domine. " + ref(8, 9)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Une prime n’est pas observable : on l’infère par différence avec un prix « de fondamentaux » lui-même incertain. Elle peut aussi être payée sans événement, simplement par prudence des acheteurs."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : si un baril vaut 80 $ sans menace et 92 $ avec, la prime est de 12 $, soit 15 %. Si la menace disparaît, le prix revient vers 80 $, toutes choses égales par ailleurs."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les primes d’assurance du transport maritime dans le Golfe.", "bodyl"),
    P("– L’écart entre contrats proches et lointains du Brent.", "bodyl"),
    P("– Les déclarations sur l’Iran et les stocks publiés par l’AIE.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La prime de risque géopolitique : payer l’incertitude", "title"),
              Spacer(0, 2),
              P("Pourquoi un prix peut monter sans que les barils manquent.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La prime de risque rappelle que <b>le prix d’un bien rare est aussi le prix de la peur de le perdre ; et la peur s’évapore plus vite que les barils.</b> "
                       "Le calcul de HUGINN est un exemple d’école, non une mesure de la prime actuelle.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une promesse de signature n’est pas une signature : attendre la promulgation. " + ref(11, 12), "bodyl"),
    P("– Une trêve limitée dans le temps rend la reprise des tirs prévisible. " + ref(15, 18), "bodyl"),
    P("– Un pétrole à +49 % et un noyau PCE à 3,4 % laissent peu de marge à la Fed. " + ref(6, 9), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("28/12 : réouverture de Wall Street ; 30/12 : minutes de la Fed (selon Reuters) ; 31/12-2/01 : première trêve ; promulgation éventuelle de la loi. " + ref(1, 11, 15)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("5/01 : déblocages d’actions Anthropic ; 6-8/01 : seconde trêve ; 26-27/01 : Fed. " + ref(7, 15, 20)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une restriction chinoise sur les terres rares après la promulgation. " + ref(11, 19) + " " + conf("spéculatif"), "bodyl"),
    P("– Un resserrement de la Fed face à un pétrole plus cher. " + ref(1, 9) + " " + conf("probable"), "bodyl"),
    P("– Une reprise des frappes en Ukraine à l’issue des pauses. " + ref(15, 18) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les contrôles à l’exportation visant aussi les alliés. " + ref(11, 14), "bodyl"),
    P("– Le pétrole comme variable d’inflation importée. " + ref(9, 10), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Signature discrète", "Promulgation, règles lentes",
     "Riposte chinoise limitée, marchés stables"],
    ["B. Escalade", "Restrictions chinoises sur les terres rares",
     "Tension sur les aimants, les puces et les équipements"],
    ["C. Choc d’énergie", "Nouvelles attaques de pétroliers, Brent plus haut",
     "Inflation plus forte, Fed plus ferme"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une Fed qui resserre, un pétrole nerveux, une loi qui attend sa signature.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>la politique de la Fed en janvier dépendra moins de la loi sur les puces que du pétrole</b> ; la promulgation est un risque de Chine, l’énergie est un risque d’inflation. "
               "La donnée à attendre est le prochain noyau PCE. "
               "Objection : le Brent peut refluer si la trêve avec l’Iran tient. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall St Week Ahead-Investors eye Fed minutes to close out volatile US stocks year", "Devdiscourse (dépêche Reuters)", "décembre 2026 (date non lue ; consultée le 28/12)",
        "https://www.devdiscourse.com/article/international/4025613-wall-st-week-ahead-investors-eye-fed-minutes-to-close-out-volatile-us-stocks-year", "secondaire"),
    src(2, "Wall Street ends higher on Christmas Eve on trade optimism, megacap gains", "Yahoo Finance (dépêche)", "24/12/2026 (consultée le 26/12, non relue le 28)",
        "https://finance.yahoo.com/markets/stocks/articles/us-stock-futures-edge-higher-104241217.html", "secondaire"),
    src(3, "S&P 500 hits highest close since Nov. 13 as Dow gains 0.9% on Christmas Eve", "MLQ.ai", "24/12/2026 (idem)",
        "https://mlq.ai/news/sp-500-hits-highest-close-since-nov-13-as-dow-gains-09-on-christmas-eve/", "secondaire"),
    src(4, "Bitcoin Price Breaks Above $50,000 on Christmas Day for First Time Since December 10", "FinanceFeeds", "25/12/2026 (d’après le résumé)",
        "https://financefeeds.com/bitcoin-price-50000-christmas-day/", "secondaire"),
    src(5, "Bitcoin posts back-to-back Christmas declines for first time since 2013", "Crypto Briefing", "25/12/2026 (titre lu dans la recherche)",
        "https://cryptobriefing.com/bitcoin-back-to-back-christmas-declines-2013/", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(6, "The Fed’s Preferred Core Inflation Metric Just Hit a Three-Year High, Increasing the Odds of a Rate Hike in January", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/investing/2026/12/23/the-fed-s-preferred-core-inflation-metric-just-hit-a-three-year-high-increasing-the-odds-of-a-rate-hike-in-january/", "secondaire"),
    src(7, "Fed Rate Hike Odds Hit 85% as 10-Year Yield Tops 5%", "Pomegra", "décembre 2026 (date non lue)",
        "https://pomegra.io/news/fed-rate-hike-odds-hit-85-as-10-year-yield-tops-5", "secondaire"),
    src(8, "Oil declines after Trump says no immediate plan to strike Iran", "Energy Connects", "23/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://energyconnects.com/news/oil/2026/december/oil-declines-after-trump-says-no-immediate-plan-to-strike-iran", "secondaire"),
    src(9, "Brent crude jumps 3.6% to close above $93 a barrel, its highest in nearly three weeks, as attacks on tankers in the Gulf…", "War History (chronologie)", "22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://warhistory.org/maps/iran/2026-12-22/brent-crude-jumps-3-6-to-close-above-93-a-barrel-its-highest-in-nearly-three-weeks-as-attacks-on-tankers-in-the-gulf-and-houthi-claims-of-strikes-on-saudi-energy-sites-threaten-supplies", "secondaire"),
    src(10, "2026 cross-asset scorecard: oil wins, stocks modest, gold and crypto lose", "Kalkine", "vers le 18-22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://kalkine.com/news/premium/2026-cross-asset-scorecard-oil-wins-stocks-modest-gold-and-crypto-lose", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(11, "Trump set to sign bill seeking AI chip curbs on China: What we know", "Al Jazeera", "25/12/2026",
        "https://www.aljazeera.com/news/2026/12/25/trump-set-to-sign-bill-seeking-ai-chip-curbs-on-china-what-we-know", "secondaire"),
    src(12, "Trump sign AI chip export ban despite fears of renewed trade war with China", "The Washington Times", "24/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.washingtontimes.com/news/2026/dec/24/trump-sign-ai-chip-export-ban-despite-fears-renewed-trade-war-china/", "secondaire"),
    src(13, "Trump chip export control veto Nvidia", "Axios", "24/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.axios.com/2026/12/24/trump-chip-export-control-veto-nvidia", "secondaire"),
    src(14, "Trump says he will sign chip-focused Export Controls Modernization Act", "SiliconANGLE", "24/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://siliconangle.com/2026/12/24/trump-says-he-will-sign-chip-focused-export-controls-modernization-act/", "secondaire"),
    src(15, "Russia, Ukraine agree holiday ceasefire: Will it hold?", "Al Jazeera", "12/12/2026",
        "https://aljazeera.com/news/2026/12/12/russia-ukraine-agree-holiday-ceasefire-will-it-hold", "secondaire"),
    src(16, "Ukraine’s Zelenskyy calls for truce extension as Russia reports violations", "Al Jazeera", "24/12/2026",
        "https://www.aljazeera.com/amp/news/2026/12/24/russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes", "secondaire"),
    src(17, "Putin says Russia-Ukraine ceasefire being broadly observed", "Otago Daily Times", "décembre 2026 (date non lue)",
        "https://www.odt.co.nz/news/world/putin-says-russia-ukraine-ceasefire-being-broadly-observed-ku4cqoxc", "secondaire"),
    src(18, "Trump-Putin Ukraine Ceasefire: Russia Confirms New Year Truce as 25 December Pause Remains Unclear", "IBTimes UK", "décembre 2026 (date non lue)",
        "https://www.ibtimes.co.uk/kremlin-putin-proposed-ukraine-ceasefires-new-year-christmas-1838306", "secondaire"),
    src(19, "China weighs broader rare earth export curbs in showdown over US chip bill, sources say", "Taipei Times (Reuters)", "24/12/2026 (consulté le 26/12)",
        "https://www.taipeitimes.com/News/biz/archives/2026/12/24/2003869994", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(20, "Anthropic closes at a record $157.05 in Christmas Eve half day", "MLQ.ai", "24/12/2026 (consulté le 26/12)",
        "https://mlq.ai/news/anthropic-closes-at-a-record-15705-in-christmas-eve-half-day/", "secondaire"),
    src(21, "Stock Market Today, Dec. 24: Anthropic Stock Hits Record High, Putting Its $2 Trillion Valuation in Focus", "The Motley Fool", "24/12/2026 (consulté le 26/12)",
        "https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-anthropic-stock-hits-record-high-putting-its-usd2-trillion-valuation-in-focus/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme d’extraits de recherche le 28 décembre 2026 (certaines le 26). Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; aucun prix d’actions, d’or ou de taux postérieur au 24/12 n’a été trouvé, ni cours du bitcoin du 26 ou 27/12 ; les clôtures du 24/12 viennent d’éditions précédentes ; "
             "le Brent est arrêté au 22/12 ; la hausse de 49 % repose sur un récit unique ; les minutes de la Fed « mercredi » viennent d’un récit non recoupé ; l’absence de signature de la loi est une absence de récit, non un fait établi ; les récits sur la prolongation ukrainienne divergent ; les dates de la seconde trêve varient (6-8 ou 5-7/01) ; les définitions de la page 9 sont générales. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
