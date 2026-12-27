"""HUGINN Daily Brief — édition n° 035, dimanche 27 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-27.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Dimanche 27 décembre 2026"
ED = "Édition n° 035"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "035")

HEADLINE = ("Loi sur les puces : Trump a promis de signer, aucune signature rapportée ; la trêve de Noël en Ukraine a expiré sans prolongation")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Dimanche 27/12, marchés fermés : dernières clôtures du jeudi 24/12/2026 ; Wall Street rouvre lundi 28/12 ; bitcoin : cotation continue",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le président américain a dit jeudi qu’il signerait la loi sur les exportations de puces, adoptée par 331 voix contre 0 à la Chambre ; "
         "nous n’avons trouvé aucune trace d’une signature. Pékin promet des « contre-mesures résolues », l’Union européenne et le Japon critiquent le texte. "
         "En Ukraine, la trêve de 48 heures a expiré ; Moscou a refusé de la prolonger."),
    chart=dict(
        title="Bilan 2026 à date : pétrole, or, bitcoin (variation depuis le 1er janvier, %)",
        note=("Chiffres d’un récapitulatif de Kalkine couvrant environ le 18 au 22/12/2026 (pétrole ≈ +48 %, or ≈ −16 %, bitcoin : « presque la moitié » perdue, arrondi à −50 %) ; "
              "Benzinga donne un or à plus de −17 % au 23/12. Pages non ouvertes. Pas de photographie."),
        bars=[("Pétrole brut", 48, INK), ("Or", -16, INK), ("Bitcoin (≈)", -50, INK)],
        xmin=-60, xmax=60, step=20, decimals=0, signed=True),
    big=dict(value="331–0",
             label="Vote de la Chambre des représentants sur la loi de modernisation des contrôles à l’exportation (après adoption au Sénat par consentement unanime)",
             note="Au 27/12 matin, aucune signature rapportée dans les sources consultées."),
    stories=[
        ("Signature attendue",
         "Promise jeudi 24/12 ; rien de confirmé depuis."),
        ("Trêve expirée",
         "Ukraine : Moscou refuse la prolongation ; deux autres pauses prévues."),
        ("Bitcoin à 50 000 $",
         "Franchi à Noël ; reste ≈ 60 % sous son record."),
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
items += item(1, "Loi sur les puces : promesse de signature, pas de signature rapportée", "Géopolitique", "probable",
              "Jeudi 24/12, Donald Trump a dit : « C’est un texte qui peut causer beaucoup de problèmes, mais je vais le signer ». Les récits des 24 et 25/12 parlent d’une signature à venir ; nous n’avons trouvé aucun compte rendu de promulgation. Le texte (Export Controls Modernization Act of 2026) a passé le Sénat par consentement unanime puis la Chambre par 331 voix contre 0. " + ref(9, 10, 11))
items += item(2, "Pékin menace, Bruxelles et Tokyo critiquent", "Géopolitique", "probable",
              "Le ministère chinois du Commerce annonce qu’il prendra « assurément des contre-mesures résolues » si la loi est promulguée ; Reuters écrit que Pékin étudie des contrôles élargis sur les terres rares, jusqu’à une interdiction. L’Union européenne et le Japon, dont des entreprises perdraient des ventes, critiquent le texte. " + ref(9, 11, 14))
items += item(3, "La trêve commerciale ne couvre pas les contrôles", "Géopolitique", "probable",
              "Washington et Pékin ont convenu de prolonger de six mois leur trêve commerciale, mais l’accord ne couvre pas les contrôles à l’exportation, selon les récits fondés sur Reuters. Le calendrier précis n’a pas été recoupé. " + ref(11, 13))
items += item(4, "Ukraine : la trêve de 48 heures a expiré", "Géopolitique", "probable",
              "Selon Anadolu, la pause de Noël a pris fin vendredi, chaque camp accusant l’autre de violations. Volodymyr Zelensky a demandé une prolongation ; Moscou l’a rejetée. C’est la première de trois pauses annoncées (Nouvel An, Noël orthodoxe). Certains titres du 26/12 disent qu’elle « tient » : les récits divergent. " + ref(15, 16, 17, 18))
items += item(5, "Marchés fermés : dernières clôtures du jeudi 24/12", "Marchés", "probable",
              "Séance écourtée : Dow Jones 50 539,15 (+0,86 %), S&amp;P 500 7 430,93 (+0,71 %), Nasdaq Composite 25 187,15 (+0,63 %), soit +1,95 %, +1,78 % et +1,2 % sur la semaine. Wall Street rouvre lundi 28/12. Données reprises de notre édition du 26/12, non relues aujourd’hui. " + ref(1, 2))
items += item(6, "Taux à 5 %, hausse de la Fed jugée probable", "Économie", "probable",
              "Rendement à dix ans : 5,02 % le 24/12 ; inflation sous-jacente PCE de novembre : 3,4 %, plus haut depuis fin 2023 ; environ 85 % de chances d’une hausse de taux à la réunion des 26-27 janvier selon un récit de marché. " + ref(3, 6, 7))
items += item(7, "Bitcoin au-dessus de 50 000 $ à Noël, bilan 2026 sévère", "Marchés", "probable",
              "Bitcoin : 50 084 $ à 9 h 35 GMT le 25/12 (+4 à 5 % en 24 h), mais encore ≈ 60 % sous son record de 126 000 $. Sur l’année, le pétrole gagne environ 48 %, l’or perd 16 à 17 % et le bitcoin près de la moitié de sa valeur (données arrêtées entre le 18 et le 23/12). " + ref(4, 5, 8))
items += item(8, "Anthropic : record de 157,05 $ le 24/12", "Technologie", "probable",
              "Le titre a gagné 2,71 % jeudi, pour une valeur d’environ 2 000 Md$ ; déblocages d’actions à partir du 5/01/2027 (donnée de l’édition du 26/12). <b>Conflit d’intérêts : page 7.</b> " + ref(19, 20))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Édition arrêtée le dimanche 27/12 à 7 h (Paris) : week-end, peu d’informations nouvelles ; les valeurs sont les dernières clôtures disponibles, datées. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations, un dimanche sans cotation", "title"),
              Spacer(0, 2),
              P("Dimanche 27 décembre : la signature de la loi sur les puces se fait attendre, la trêve ukrainienne s’est éteinte, et les marchés rouvrent lundi.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 430,93", "+0,71 % (sem. +1,78 %)", "Clôture jeudi 24/12 (séance écourtée) " + ref(1, 2)],
    ["Dow Jones", "50 539,15", "+0,86 % (sem. +1,95 %)", "Clôture jeudi 24/12 " + ref(1)],
    ["Nasdaq Composite", "25 187,15", "+0,63 % (sem. +1,2 %)", "Clôture jeudi 24/12 " + ref(1)],
    ["Rendement 10 ans (É.-U.)", "5,02 %", "+6 pb sur la semaine", "Clôture jeudi 24/12 " + ref(3)],
    ["Bitcoin", "50 084 $", "+4 à 5 % sur 24 h", "Cotation 25/12, 9 h 35 GMT " + ref(4)],
    ["Pétrole · or (an 2026)", "n. d.", "≈ +48 % · ≈ −16 %", "Récapitulatif arrêté vers le 18-22/12 " + ref(8)],
    ["Anthropic (ANT)", "157,05 $", "+2,71 %", "Clôture jeudi 24/12 " + ref(19, 20)],
], [96, 70, 100, FULLW - 266])

mk_cols = [
    P("Un week-end sans prix", "sub"),
    P("Les Bourses américaines et européennes sont fermées jusqu’à lundi ; seules les cryptomonnaies cotent. Aucun cours d’actions, de pétrole ou d’or postérieur au 24/12 n’a été trouvé : ce tableau ne comporte donc aucune donnée de samedi ou de dimanche. " + conf("confirmé")),
    P("Le bitcoin, seul indicateur du week-end", "sub"),
    P("Le bitcoin a franchi 50 000 $ à Noël pour la première fois depuis le 10/12 selon FinanceFeeds ; il reste en baisse d’environ 16 % sur un mois et de près de moitié sur l’année. Les prix du 26 et du 27/12 n’ont pas été trouvés. " + ref(4, 5, 8) + " " + conf("probable")),
    P("Ce que lundi devra digérer", "sub"),
    P("Les opérateurs rouvrent avec un dix ans à 5,02 %, une promesse de signature non suivie d’une promulgation, et une menace chinoise conditionnelle. Le S&amp;P 500 reste à environ 5 % de son record d’octobre (7 818,93, calcul HUGINN). " + ref(1, 3) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Un dimanche sans cotation : ce que l’on sait, ce que l’on ignore", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 24 décembre ; marchés américains fermés vendredi, rouverts lundi 28.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. « n. d. » : donnée non trouvée.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("L’enseignement de l’année est dans le bilan, pas dans la semaine : <b>le pétrole en hausse de près de moitié, l’or et le bitcoin en baisse sensible, c’est l’image d’un marché qui a payé l’énergie et la hausse des taux, pas la peur.</b> "
                       "Objection : les chiffres annuels sont arrêtés à des dates différentes et arrondis. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["28/12", "Réouverture des marchés américains", "Calendrier " + ref(1)],
    ["05/01/2027", "Premiers déblocages d’actions Anthropic", "Récit " + ref(19)],
    ["26-27/01/2027", "Réunion de la Fed", "Récit " + ref(7)],
    ["28/01/2027", "Prochain PCE (données de décembre)", "À confirmer"],
], [60, 150, (FULLW - 16) / 2 - 210])

eco_cols = [
    P("Un noyau à 3,4 % et des taux à 5 %", "sub"),
    P("Le PCE sous-jacent a atteint 3,4 % sur un an en novembre, plus haut depuis fin 2023, au-dessus des attentes ; les marchés voient environ 85 % de chances d’une hausse de la Fed le 26-27 janvier. Aucune nouvelle publication n’est tombée depuis. " + ref(6, 7) + " " + conf("probable")),
    P("Le rendement réel redevient positif", "sub"),
    P("Avec un dix ans à 5,02 % et un noyau à 3,4 %, l’écart est d’environ 1,6 point (calcul HUGINN, qui rapproche un taux de marché d’une inflation passée, non d’un rendement indexé lu). Le concept est expliqué page 9. " + ref(3, 6) + " " + conf("spéculatif")),
    P("Le pétrole, moteur caché de l’année", "sub"),
    P("Un récapitulatif place le pétrole à environ +48 % depuis janvier ; Economies.com note que les prix ont reculé le 24/12 à mesure que les craintes d’une confrontation entre les États-Unis et l’Iran s’éloignaient. Cette hausse nourrit l’inflation d’énergie évoquée les jours précédents. " + ref(8) + " " + conf("probable")),
    cal,
    P("Aucune publication macroéconomique majeure ce week-end. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une inflation qui ne cède pas, une année payée par l’énergie", "title"),
              Spacer(0, 2),
              P("Fin d’année calme en données, mais la hausse de janvier reste le scénario central des marchés.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un marché qui chiffre à 85 % une hausse de taux <b>n’a plus de marge d’erreur : l’inflation de décembre, publiée fin janvier, pèsera plus que la réunion elle-même.</b> "
                       "Objection : ces probabilités sont des relevés de récits, non des données de CME lues directement. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["23/12/2026", "Reuters : Pékin étudie des restrictions élargies sur les terres rares", ref(14)],
    ["24/12/2026", "Trump : « je vais le signer » ; début de la trêve de Noël en Ukraine", ref(9, 16)],
    ["25/12/2026", "Pékin promet des contre-mesures ; la trêve ukrainienne expire", ref(9, 13, 15)],
    ["26/12/2026", "Récits divergents : trêve qui « tient » ou accusations croisées", ref(17, 18)],
    ["À venir", "Signature ; mesures chinoises ; deux autres pauses en Ukraine", ref(11, 15)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Une loi plus précise qu’annoncé", "sub"),
    P("Selon les récits, le texte crée un préavis de 15 jours au Congrès pour certaines exportations de rang inférieur vers des entités soumises à restrictions, des dispositifs de suivi des puces contre la contrebande et des amendes accrues. Trump préférerait ne restreindre que les puces de pointe et continuer de vendre des variantes inférieures. " + ref(9, 10, 11) + " " + conf("probable")),
    P("Une riposte conditionnelle, des alliés mécontents", "sub"),
    P("Pékin lie ses contre-mesures à la promulgation. L’Union européenne et le Japon critiquent le texte parce que des entreprises de ces pays risquent des pertes de ventes. La trêve commerciale prolongée n’empêche pas l’épisode : elle exclut les contrôles à l’exportation. " + ref(11, 12, 14) + " " + conf("probable")),
    P("Ukraine : une pause qui s’arrête", "sub"),
    P("La pause de 48 heures, négociée sous l’égide des États-Unis, a pris fin à l’échéance prévue ; chaque camp la dit violée par l’autre, et Moscou a rejeté la demande de prolongation de Kyiv. Deux autres pauses sont annoncées pour le Nouvel An et le Noël orthodoxe. Les récits ne concordent pas sur le degré de respect. " + ref(15, 16, 17, 18) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces : la promesse est faite, la riposte est suspendue", "title"),
              Spacer(0, 2),
              P("Tant que la loi n’est pas promulguée, Pékin garde la menace ; Moscou a laissé s’éteindre la pause de Noël.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Où en est la signature ?",
            "Trump a dit jeudi qu’il signerait ; nous n’avons trouvé aucun récit de promulgation au 27/12. L’absence de preuve n’est pas une preuve d’absence : la signature a pu intervenir sans que nous l’ayons lue. " + ref(9, 10) + " " + conf("probable"))
tech1 += qa("2. Que change le texte pour les entreprises ?",
            "Un préavis de 15 jours au Congrès pour certaines exportations, un suivi technique des puces et des sanctions plus lourdes. Les modalités d’application relèvent, selon The Hill rapporté hier, du président. " + ref(9, 11) + " " + conf("probable"))
tech1 += qa("3. Quels pays sont touchés ?",
            "La Chine d’abord ; mais l’Union européenne et le Japon, dont des entreprises vendent des équipements ou des composants, ont critiqué la loi. " + ref(11, 12) + " " + conf("probable"))
tech1 += qa("4. Quel lien avec Anthropic ?",
            "Aucun fait d’entreprise lié à la loi n’est annoncé. L’action a clos à un record de 157,05 $ le 24/12 ; les déblocages d’actions commencent le 5/01/2027. " + ref(19, 20) + " " + conf("probable"))
tech1 += qa("5. Que surveiller ?",
            "La promulgation, le texte d’application, la liste des puces et destinataires visés, et la réaction chinoise, notamment sur les terres rares.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("La loi sur les puces : promise, pas encore constatée", "title"), Spacer(0, 2),
              P("Un texte voté sans opposition dont les effets dépendent de sa promulgation et de ses modalités.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un texte voté 331 à 0 puis jugé « risqué » par celui qui doit le signer <b>laisse à l’exécutif toute la marge d’application, et c’est cette marge, plus que le texte, que Pékin cherche à anticiper.</b> "
                       "Objection : le contenu n’a été lu que par résumés. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action est citée dans cette édition, et dont les fournisseurs de calcul pourraient être concernés par la loi examinée. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation et s’est limité à rapporter des faits sourcés. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Texte adopté par 331 voix contre 0 ; engagement de signature jeudi ; menace chinoise de contre-mesures ; critiques de l’Union européenne et du Japon ; trêve commerciale prolongée hors contrôles à l’exportation. " + ref(9, 11, 12)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La Maison-Blanche gagne à signer tout en gardant la main sur l’application ; Pékin gagne à rendre la menace crédible avant la promulgation ; les alliés gagnent à plaider pour des exemptions. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Mécanisme", "Ce qu’il vise", "Incertitude"],
    ["Préavis de 15 jours", "Contrôle du Congrès", "Périmètre exact"],
    ["Suivi des puces", "Contrebande", "Techniques non lues"],
    ["Amendes accrues", "Dissuasion", "Montants non lus"],
], [78, (FULLW - 16) / 2 - 136, 58])
deep2 = [deep_tbl,
         P("Sources : " + ref(9, 11), "note"),
         P("Analyse : le texte déplace le pouvoir vers le Congrès, pas vers la Chine", "sub"),
         P("<i>Calcul HUGINN : le préavis de 15 jours donne au Congrès un droit de regard sur des ventes que l’exécutif peut aujourd’hui autoriser seul. Si Trump veut vendre des puces inférieures, il devra le faire à découvert devant les élus. Le texte réduit donc moins l’offre que la discrétion du président ; c’est ce qui explique à la fois son vote unanime et les réserves de celui qui doit le signer.</i>"),
         P("Trois scénarios pour janvier", "sub"),
         P("<b>A. Signature discrète</b> : promulgation, application lente, riposte chinoise symbolique. " + conf("spéculatif")),
         P("<b>B. Escalade</b> : promulgation, restrictions chinoises sur les terres rares. " + conf("spéculatif")),
         P("<b>C. Marchandage</b> : exemptions pour les alliés contre licences chinoises. " + conf("spéculatif")),
         P("<i>À surveiller : date de promulgation, texte d’application, annonces du ministère chinois du Commerce.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Ce que la loi change vraiment : le pouvoir de dire oui", "title"),
              Spacer(0, 2),
              P("Trois mécanismes rapportés, et une lecture sur qui en sort renforcé.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Une loi sur les puces <b>se juge moins à ce qu’elle interdit qu’à qui détient désormais le droit d’autoriser.</b> "
                       "Objection : les mécanismes décrits viennent de résumés, pas du texte. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Deux pistes examinées, écartées."),
    opp("Piste 1", "Un outil de suivi des préavis de 15 jours pour exportateurs. Dépend d’un texte qui n’est pas confirmé promulgué et dont l’application est discrétionnaire ; HUGINN a déjà écarté des pistes de conformité sur les puces les jours précédents. " + ref(9, 11)),
    opp("Piste 2", "Un outil de pilotage de trésorerie pour entreprises exposées à des taux à 5 %. Besoin réel, mais marché dense et déjà servi par les banques et les éditeurs de gestion ; aucun prix, client ni lacune précise trouvés dans les extraits. " + ref(3, 7)),
    opp("Pourquoi n’en retenir aucune", "Aucun acheteur identifié, aucun prix, aucune donnée de demande ; un week-end sans cotation ni annonce ne suffit pas à étayer une thèse."),
    opp("Prochain test", "Après la promulgation et la publication des règles d’application, vérifier si des entreprises annoncent des dépenses de conformité chiffrées. Sans cela, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : deux pistes écartées", "title"),
              Spacer(0, 2),
              P("Un dimanche de fin d’année n’apporte ni donnée de demande ni annonce suffisantes.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Dire qu’une opportunité n’existe pas est aussi une information : <b>mieux vaut constater un vide que bâtir une thèse sur un besoin supposé.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>rendement réel</b> est le rendement d’un placement une fois l’inflation retirée : approximativement, le taux nominal moins l’inflation (constatée ou attendue). Un dix ans à 5 % avec une inflation de 3,4 % rapporte, en pouvoir d’achat, environ 1,6 point. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Le dix ans américain est à 5,02 % et l’inflation sous-jacente PCE à 3,4 % : le rendement réel est positif et sensiblement plus élevé qu’en période de taux bas. Il mesure ce que coûte réellement l’argent, donc la pression sur les valeurs de croissance et sur les entreprises endettées. " + ref(3, 6)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un rendement réel élevé rend l’obligation concurrente de l’action. Mais le calcul dépend de l’inflation retenue : passée (3,4 %) ou attendue, et de l’indice choisi ; il peut donc différer de plusieurs dixièmes de point selon la méthode."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : un taux à 5 % avec 5 % d’inflation donne un rendement réel nul ; avec 2 % d’inflation, 3 %. Le même taux nominal n’a pas le même sens."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les rendements des obligations indexées sur l’inflation.", "bodyl"),
    P("– Les anticipations d’inflation à cinq ans.", "bodyl"),
    P("– Le PCE de décembre, publié fin janvier.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le rendement réel : le taux, une fois l’inflation retirée", "title"),
              Spacer(0, 2),
              P("Pourquoi un taux de 5 % ne dit rien sans l’inflation.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le rendement réel rappelle que <b>le prix de l’argent ne se lit jamais en chiffre nu : il se lit contre le prix de tout le reste.</b> "
                       "Le calcul de HUGINN rapproche un taux de marché d’une inflation passée ; ce n’est pas un rendement indexé observé.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une promesse de signature n’est pas une signature : attendre la promulgation. " + ref(9, 10), "bodyl"),
    P("– Une trêve limitée dans le temps rend la reprise des tirs prévisible. " + ref(15, 16), "bodyl"),
    P("– Un dix ans à 5 % et un noyau à 3,4 % fixent le prix du risque. " + ref(3, 6), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 28/12 : réouverture des marchés américains et première réaction ; promulgation éventuelle de la loi ; seconde pause en Ukraine pour le Nouvel An. " + ref(1, 9, 15)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("5/01 : déblocages d’actions Anthropic ; 26-27/01 : Fed ; 28/01 : PCE de décembre. " + ref(7, 19)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une restriction chinoise sur les terres rares après la promulgation. " + ref(9, 14) + " " + conf("spéculatif"), "bodyl"),
    P("– Une hausse de la Fed en janvier face à un marché d’actions à 5 % de son record. " + ref(7) + " " + conf("probable"), "bodyl"),
    P("– Une reprise des frappes en Ukraine après l’expiration de la pause. " + ref(15, 17) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les contrôles à l’exportation comme instrument de politique industrielle. " + ref(9, 11), "bodyl"),
    P("– Le retour de l’obligation comme actif concurrent de l’action. " + ref(3), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Signature discrète", "Promulgation, règles lentes",
     "Riposte chinoise limitée, marchés stables"],
    ["B. Escalade", "Restrictions chinoises sur les terres rares",
     "Tension sur les aimants, les puces et les équipements"],
    ["C. Choc de taux", "Noyau PCE supérieur à 3,4 %, hausse de la Fed",
     "Pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une loi promise, une riposte suspendue, une Fed qui peut resserrer.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : tant que la signature n’est pas constatée, <b>la menace chinoise est un levier de négociation sur l’application, pas encore une mesure.</b> "
               "La donnée à attendre est la promulgation, puis le texte d’application. "
               "Objection : l’absence de récit de signature peut tenir à nos sources. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall Street ends higher on Christmas Eve on trade optimism, megacap gains", "Yahoo Finance (dépêche)", "24/12/2026 (consultée le 26/12, non relue le 27)",
        "https://finance.yahoo.com/markets/stocks/articles/us-stock-futures-edge-higher-104241217.html", "secondaire"),
    src(2, "S&P 500 hits highest close since Nov. 13 as Dow gains 0.9% on Christmas Eve", "MLQ.ai", "24/12/2026 (idem)",
        "https://mlq.ai/news/sp-500-hits-highest-close-since-nov-13-as-dow-gains-09-on-christmas-eve/", "secondaire"),
    src(3, "The Weekly Spread: What Shaped US Treasury Yields And The Dollar This Week", "Stocktwits via Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/markets/currencies/articles/weekly-spread-shaped-us-treasury-004116555.html", "secondaire"),
    src(4, "Bitcoin Price Breaks Above $50,000 on Christmas Day for First Time Since December 10", "FinanceFeeds", "25/12/2026 (d’après le résumé)",
        "https://financefeeds.com/bitcoin-price-50000-christmas-day/", "secondaire"),
    src(5, "Bitcoin Price Today: BTC Reclaims $50,000 on Christmas Day as ETF Inflows Return and Short Sellers Retreat", "BBN Times", "25/12/2026 (d’après le titre)",
        "https://www.bbntimes.com/financial/financial-bitcoin-price-today-btc-50000-christmas-day", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "The Fed’s Preferred Core Inflation Metric Just Hit a Three-Year High, Increasing the Odds of a Rate Hike in January", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/investing/2026/12/23/the-fed-s-preferred-core-inflation-metric-just-hit-a-three-year-high-increasing-the-odds-of-a-rate-hike-in-january/", "secondaire"),
    src(7, "Fed Rate Hike Odds Hit 85% as 10-Year Yield Tops 5%", "Pomegra", "décembre 2026 (date non lue)",
        "https://pomegra.io/news/fed-rate-hike-odds-hit-85-as-10-year-yield-tops-5", "secondaire"),
    src(8, "2026 cross-asset scorecard: oil wins, stocks modest, gold and crypto lose", "Kalkine", "vers le 18-22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://kalkine.com/news/premium/2026-cross-asset-scorecard-oil-wins-stocks-modest-gold-and-crypto-lose", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(9, "Trump set to sign bill seeking AI chip curbs on China: What we know", "Al Jazeera", "25/12/2026",
        "https://www.aljazeera.com/news/2026/12/25/trump-set-to-sign-bill-seeking-ai-chip-curbs-on-china-what-we-know", "secondaire"),
    src(10, "Trump to sign bill restricting China’s access to AI chips; Beijing threatens retaliation", "Dawn (dépêche)", "25/12/2026 (date d’après la recherche)",
        "https://www.dawn.com/news/2053698/trump-to-sign-bill-restricting-chinas-access-to-ai-chips-beijing-threatens-retaliation", "secondaire"),
    src(11, "Trump to sign bill restricting China’s access to AI chips; Beijing threatens retaliation", "Khaleej Times", "25/12/2026 (date d’après la recherche)",
        "https://www.khaleejtimes.com/world/americas/trump-to-sign-bill-restricting-china-access-advanced-ai-chips", "secondaire"),
    src(12, "Trump to tighten China’s access to American AI chips; Beijing threatens retaliation", "The Times of Israel", "25/12/2026 (date d’après la recherche)",
        "https://www.timesofisrael.com/trump-to-tighten-chinas-access-to-american-ai-chips-beijing-threatens-retaliation/amp/", "secondaire"),
    src(13, "China warns of “chaos” if Trump signs chip exports bill", "Axios", "25/12/2026 (consulté le 26/12)",
        "https://www.axios.com/2026/12/25/china-us-chips-rare-earths", "secondaire"),
    src(14, "China weighs broader rare earth export curbs in showdown over US chip bill, sources say", "Taipei Times (Reuters)", "24/12/2026 (consulté le 26/12)",
        "https://www.taipeitimes.com/News/biz/archives/2026/12/24/2003869994", "secondaire"),
    src(15, "Russia-Ukraine Christmas ceasefire expires", "Anadolu Agency", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://aa.com.tr/en/world/russia-ukraine-christmas-ceasefire-expires/4171438", "secondaire"),
    src(16, "Russia, Ukraine begin Christmas ceasefire after a day of deadly strikes", "Al Jazeera", "24/12/2026",
        "https://www.aljazeera.com/news/2026/12/24/russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes", "secondaire"),
    src(17, "As Christmas truce begins, Russia and Ukraine trade blame over ceasefire", "The Moscow Times", "24/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://themoscowtimes.com/2026/12/24/as-christmas-truce-begins-russia-and-ukraine-trade-blame-over-ceasefire-a812609", "secondaire"),
    src(18, "Ukraine truce holds (édition du 26/12 du Tribune)", "The Express Tribune", "26/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://tribune.com.pk/story/2647473/ukraine-truce-holds", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(19, "Anthropic closes at a record $157.05 in Christmas Eve half day", "MLQ.ai", "24/12/2026 (consulté le 26/12)",
        "https://mlq.ai/news/anthropic-closes-at-a-record-15705-in-christmas-eve-half-day/", "secondaire"),
    src(20, "Stock Market Today, Dec. 24: Anthropic Stock Hits Record High, Putting Its $2 Trillion Valuation in Focus", "The Motley Fool", "24/12/2026 (consulté le 26/12)",
        "https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-anthropic-stock-hits-record-high-putting-its-usd2-trillion-valuation-in-focus/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme d’extraits de recherche les 26 et 27 décembre 2026. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; week-end : aucun prix d’actions postérieur au 24/12, aucun cours du bitcoin du 26 ou 27/12 trouvé ; les clôtures du 24/12 viennent de l’édition du 26/12 ; "
             "l’absence de signature de la loi est une absence de récit, non un fait établi ; le bilan annuel (pétrole, or, bitcoin) vient d’un récapitulatif arrêté vers le 18-22/12 ; les récits sur le respect de la trêve ukrainienne divergent ; les définitions de la page 9 sont générales. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
