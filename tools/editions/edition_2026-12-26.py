"""HUGINN Daily Brief — édition n° 034, samedi 26 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-26.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 26 décembre 2026"
ED = "Édition n° 034"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "034")

HEADLINE = ("Trump assure qu’il signera la loi sur les puces ; Pékin parle de « chaos » et, selon Reuters, étudie un durcissement sur les terres rares")


cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Samedi 26/12, marchés fermés : dernières clôtures du jeudi 24/12/2026 (séance écourtée) ; vendredi 25/12 fermé aux États-Unis",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Interrogé par NBC, Donald Trump a dit qu’il signerait la loi sur les exportations de puces, adoptée sans opposition, tout en la jugeant susceptible de « causer beaucoup de problèmes ». "
         "Le ministère chinois du Commerce annonce un « chaos » pour les chaînes d’approvisionnement et des contre-mesures ; la trêve commerciale a été prolongée de six mois. "
         "À Wall Street, le S&amp;P 500 a gagné 1,78 % sur la semaine de Noël."),
    chart=dict(
        title="Variation hebdomadaire, semaine close le jeudi 24/12/2026 (%)",
        note=("Gains de la semaine écourtée : Dow Jones +1,95 %, S&amp;P 500 +1,78 %, Nasdaq Composite +1,2 %. "
              "Chiffres d’un résumé de recherche attribué à Reuters via Yahoo Finance ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Dow Jones", 1.95, INK), ("S&P 500", 1.78, INK), ("Nasdaq Composite", 1.2, INK)],
        xmin=0, xmax=2.5, step=0.5, decimals=2, signed=True),
    big=dict(value="≈ 85 %",
             label="Probabilité de hausse de taux de la Fed à la réunion des 26-27 janvier 2027, selon les marchés (CME FedWatch, via des récits)",
             note="Après un PCE sous-jacent de 3,4 % en novembre, plus haut depuis fin 2023."),
    stories=[
        ("Trump signera",
         "Il l’a dit à NBC jeudi 24/12 ; au soir de Noël, le texte n’était pas encore signé."),
        ("Pékin menace",
         "« Chaos » dans les chaînes mondiales ; Reuters : interdiction élargie des terres rares à l’étude."),
        ("Taux à 5 %",
         "Dix ans américain à 5,02 % ; hausse de la Fed en janvier jugée probable."),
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
items += item(1, "Trump dit qu’il signera la loi sur les puces", "Géopolitique", "probable",
              "Jeudi 24/12, le président a déclaré à NBC qu’il signerait le texte « dès qu’il me sera envoyé », tout en estimant qu’il « peut causer beaucoup de problèmes ». La loi, adoptée sans opposition (331 voix contre 0 à la Chambre), n’était pas signée au soir de Noël selon Axios. HUGINN corrige donc son édition d’hier, qui laissait le veto ouvert. " + ref(11, 12, 13))
items += item(2, "Pékin : « chaos » et contre-mesures", "Géopolitique", "probable",
              "Le ministère chinois du Commerce dit que la loi provoquerait « inévitablement » désordre et rupture des chaînes de production ; le ministère des Affaires étrangères y voit un « grave écart » par rapport à l’entente des deux présidents. Reuters écrit que Pékin étudie des restrictions élargies sur les terres rares, y compris une interdiction, qui ne s’appliqueraient que si la loi est promulguée. " + ref(13, 14, 16))
items += item(3, "Trêve commerciale prolongée de six mois", "Géopolitique", "probable",
              "NBC et Axios rapportent une prolongation de six mois de la trêve ; un récit la situe jusqu’au 10 juillet 2027, date que HUGINN n’a pu recouper. Aucun texte officiel lu. Hier, cette prolongation n’était rapportée que par un seul récit : elle est désormais mieux étayée. " + ref(11, 13, 18))
items += item(4, "Wall Street : semaine de Noël en hausse", "Marchés", "probable",
              "Clôtures du jeudi 24/12 (séance écourtée) : Dow Jones 50 539,15 (+0,86 %), S&amp;P 500 7 430,93 (+0,71 %), Nasdaq Composite 25 187,15 (+0,63 %). Sur la semaine : +1,95 %, +1,78 % et +1,2 %. Le S&amp;P 500 reste près de 5 % sous son record d’octobre (7 818,93). Les sources divergent légèrement sur les décimales. " + ref(1, 2, 3))
items += item(5, "Taux à dix ans à 5,02 %, Fed sous tension", "Économie", "probable",
              "Le rendement à dix ans a clos jeudi autour de 5,02 % (Stocktwits ; 5,03–5,04 % selon d’autres sources). L’inflation sous-jacente PCE a atteint 3,4 % en novembre et les marchés voient environ 85 % de chances d’une hausse de la Fed le 26-27 janvier. " + ref(4, 8, 10))
items += item(6, "Anthropic : clôture record à 157,05 $ (24/12)", "Technologie", "probable",
              "Le titre a gagné 2,71 % à 157,05 $, sa meilleure clôture, pour une valeur d’environ 2 000 Md$ ; des déblocages d’actions commencent le 5/01/2027. <b>Conflit d’intérêts : page 7.</b> " + ref(19, 20))
items += item(7, "Pétrole, or, bitcoin", "Marchés", "probable",
              "Jeudi 24/12 : Brent 90,80 $, WTI 80,93 $, or au comptant 3 635,80 $. Bitcoin : clôture du 25/12 autour de 49 400-49 900 $ selon les sources, après un passage au-dessus de 50 000 $ dans la journée. " + ref(6, 7))
items += item(8, "Ukraine : trêve de Noël contestée", "Géopolitique", "probable",
              "La trêve de deux jours négociée par les États-Unis est entachée d’accusations mutuelles ; Kyiv déplore deux morts, le Kremlin juge qu’elle tient et dit n’avoir reçu aucune proposition concrète de prolongation. Les marchés sont fermés ce week-end. " + ref(17))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le samedi 26/12 à 7 h (Paris) : les valeurs sont les dernières clôtures disponibles, datées. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations un samedi de fin d’année", "title"),
              Spacer(0, 2),
              P("Samedi 26 décembre : le président américain dit qu’il signera la loi sur les puces, la Chine promet des représailles, et la semaine boursière s’achève sur un gain.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 430,93", "+0,71 % (sem. +1,78 %)", "Clôture jeudi 24/12 (séance écourtée) " + ref(1, 2)],
    ["Dow Jones", "50 539,15", "+0,86 % (sem. +1,95 %)", "Clôture jeudi 24/12 " + ref(1, 3)],
    ["Nasdaq Composite", "25 187,15", "+0,63 % (sem. +1,2 %)", "Clôture jeudi 24/12 " + ref(1)],
    ["CAC 40 · Stoxx 600", "8 382,20 · 658,61", "sem. +2,79 % · +2,31 %", "Clôture jeudi 24/12 " + ref(5)],
    ["Rendement 10 ans (É.-U.)", "5,02 %", "+6 pb sur la semaine", "Clôture jeudi 24/12 " + ref(4)],
    ["Brent · WTI", "90,80 $ · 80,93 $", "n. d.", "Règlement jeudi 24/12 " + ref(6)],
    ["Or · bitcoin", "3 635,80 $ · ≈ 49 850 $", "n. d.", "Or 24/12 ; bitcoin clôture 25/12 " + ref(6, 7)],
    ["Anthropic (ANT)", "157,05 $", "+2,71 %", "Clôture jeudi 24/12 " + ref(19, 20)],
], [96, 84, 90, FULLW - 270])

mk_cols = [
    P("Une semaine de Noël au vert", "sub"),
    P("Les trois grands indices américains gagnent entre 1,2 % et 1,95 % sur la semaine écourtée, avec onze secteurs sur onze en hausse jeudi selon un récit ; les investisseurs ont salué la prolongation de la trêve avec la Chine. Le Dow franchit 50 500 points. " + ref(1, 2, 3) + " " + conf("probable")),
    P("L’Europe devant l’Amérique", "sub"),
    P("Selon un récapitulatif, le CAC 40 gagne 2,79 % sur la semaine (8 382,20) et le Stoxx 600 2,31 % ; le DAX, clos le 23/12, avance de 3,30 % en trois séances. Les données hebdomadaires de cette source ne sont pas homogènes (dates de clôture différentes selon les places). " + ref(5) + " " + conf("spéculatif")),
    P("Ce que les prix ne disent pas", "sub"),
    P("Les volumes d’une séance écourtée sont faibles, et le rendement à dix ans, à 5 %, reste le principal contrepoids à l’appétit pour l’action. Le S&amp;P 500 est encore à 4,96 % de son record du 6 octobre (calcul HUGINN sur 7 818,93). " + ref(1, 4) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Une semaine de Noël positive, adossée à la trêve", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 24 décembre ; marchés américains fermés vendredi, rouverts lundi 28.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. « n. d. » : variation non trouvée.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("La hausse de la semaine est attribuée à la trêve, <b>mais la trêve était déjà largement attendue : ce que le marché a surtout payé, c’est la disparition d’un risque de rupture, pas l’arrivée d’une bonne nouvelle.</b> "
                       "Objection : les séances de fin d’année sont peu profondes et saisonnièrement favorables. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["28/12", "Réouverture des marchés américains", "Calendrier " + ref(2)],
    ["05/01/2027", "Premiers déblocages d’actions Anthropic", "Récit " + ref(19)],
    ["10/01/2027", "Ancienne échéance de la trêve ; nouvelle date à confirmer", "Récit " + ref(18)],
    ["26-27/01/2027", "Réunion de la Fed", "Récit " + ref(10)],
    ["28/01/2027", "Prochain PCE (données de décembre)", "À confirmer"],
], [60, 150, (FULLW - 16) / 2 - 210])

eco_cols = [
    P("Un noyau à 3,4 % et des taux à 5 %", "sub"),
    P("Le PCE sous-jacent a atteint 3,4 % sur un an en novembre, plus haut depuis fin 2023, un dixième au-dessus des attentes ; le PCE total est donné à 3,8 %. La Fed a relevé sa cible le 9/12 (4,00-4,25 % selon une source) et les marchés voient environ 85 % de chances d’une hausse supplémentaire le 26-27 janvier. " + ref(8, 9, 10) + " " + conf("probable")),
    P("Rendement réel : l’obligation redevient concurrente", "sub"),
    P("Avec un dix ans à 5,02 % et un noyau à 3,4 %, l’écart est d’environ 1,6 point (calcul HUGINN, rapprochant un taux de marché d’une inflation passée). Un analyste cité estime que novembre marque le pic du noyau, ce qui suffirait à retarder, non à annuler, une hausse. " + ref(4, 8, 9) + " " + conf("spéculatif")),
    cal,
    P("Aucune publication macroéconomique majeure ce week-end. Dates tirées d’extraits ; les sources sur le PCE divergent légèrement (3,75 % ou 3,8 % pour le total).", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Une inflation qui ne cède pas, une Fed qui peut resserrer", "title"),
              Spacer(0, 2),
              P("L’année se termine sur un message de politique monétaire : la hausse de janvier est le scénario central des marchés.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un marché qui chiffre à 85 % une hausse de taux <b>n’a plus de marge d’erreur : tout noyau d’inflation inférieur aux attentes sera lu comme une bonne nouvelle, tout noyau supérieur comme un choc.</b> "
                       "Objection : ces probabilités sont des relevés de récits, non des données de CME lues directement. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["23/12/2026", "Reuters : Pékin étudie des restrictions élargies sur les terres rares", ref(16)],
    ["24/12/2026", "Trump à NBC : il signera la loi ; annonce de la prolongation de la trêve", ref(11, 13)],
    ["25/12/2026", "Pékin parle de « chaos » et promet des contre-mesures ; loi non encore signée", ref(12, 13, 14)],
    ["26/12/2026", "Trêve de Noël en Ukraine : accusations mutuelles de violation", ref(17)],
    ["À venir", "Signature ; mesures chinoises ; confirmation du calendrier de la trêve", ref(13, 16)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Le président renonce à l’arme du veto", "sub"),
    P("Les deux chambres ont adopté l’« Export Controls Modernization Act » sans opposition. Trump a dit à NBC qu’il le signerait « dès qu’il [lui] sera envoyé », en précisant, selon The Hill, que les modalités d’application restent à sa discrétion. La loi, selon un récit, laisse la possibilité de protéger les puces les plus avancées tout en vendant des modèles plus standards à l’étranger. " + ref(11, 15, 18) + " " + conf("probable")),
    P("Une riposte chinoise conditionnelle", "sub"),
    P("Reuters écrit que les mesures chinoises n’entreraient en vigueur qu’en cas de promulgation. La Chine produit environ 91 % des aimants à base de terres rares raffinés (AIE, 2024, cité par Reuters) et exige déjà des licences pour sept des dix-sept éléments. Le Premier ministre néerlandais, Rob Jetten, a qualifié la loi de « bad, bad bill ». " + ref(14, 16) + " " + conf("probable")),
    P("Ukraine : une trêve qui n’en est pas une", "sub"),
    P("La trêve de deux jours, première de trois prévues pendant les fêtes, est accompagnée d’accusations croisées : deux morts et six blessés côté ukrainien selon Kyiv, 346 violations ukrainiennes selon Moscou (déclaration russe, non vérifiée). " + ref(17) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces : la signature est acquise, la riposte ne l’est pas", "title"),
              Spacer(0, 2),
              P("La question n’est plus de savoir si Trump signera, mais jusqu’où ira Pékin.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que contient la loi ?",
            "Elle durcit les contrôles à l’exportation des puces nécessaires au développement de l’IA, après un vote unanime. Le détail article par article n’a pas été lu ; selon des récits antérieurs, elle inclurait un mécanisme de vérification de l’emplacement des puces. " + ref(12, 18) + " " + conf("probable"))
tech1 += qa("2. Qui est concerné ?",
            "Les fabricants de puces d’IA, leurs clients étrangers et les pays qui hébergent les équipements de fabrication, dont les Pays-Bas, dont le Premier ministre s’est opposé au texte. Les entreprises n’ont pas été citées nommément dans les extraits. " + ref(15, 16) + " " + conf("probable"))
tech1 += qa("3. Les marchés l’ont-ils intégré ?",
            "Jeudi, avant ou pendant les déclarations de Trump à NBC, les valeurs d’IA ont monté : Anthropic a clos à un record de 157,05 $ (+2,71 %). L’horaire exact de l’entretien avec NBC n’est pas établi, donc la séquence reste à vérifier. " + ref(11, 19, 20) + " " + conf("spéculatif"))
tech1 += qa("4. Quel lien avec Anthropic ?",
            "Aucun fait d’entreprise lié à la loi n’est annoncé. Le titre garde un autre facteur de prix : environ 13 % du capital seulement est librement négociable et de nouveaux déblocages commencent le 5/01/2027. " + ref(19, 20) + " " + conf("probable"))
tech1 += qa("5. Que surveiller ?",
            "La promulgation, le texte d’application, et la réaction chinoise, en particulier le périmètre d’une éventuelle restriction sur les terres rares.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("La loi sur les puces, de la signature à l’application", "title"), Spacer(0, 2),
              P("Un texte voté sans opposition, désormais promis à la signature, dont les effets dépendent surtout de ses modalités.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un président qui signe un texte en le jugeant risqué <b>transforme la loi en instrument de négociation : l’application est l’endroit où se jouera le rapport de force avec Pékin.</b> "
                       "Objection : le contenu n’a pas été lu, seulement résumé. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action est citée dans cette édition, et dont les fournisseurs de calcul pourraient être concernés par la loi examinée. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation et s’est limité à rapporter des faits sourcés. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Texte adopté sans opposition ; engagement de signature du président ; menace chinoise de contre-mesures ; Reuters : mesures sur les terres rares à l’étude, conditionnelles à la promulgation ; trêve prolongée. " + ref(11, 13, 16)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La Maison-Blanche gagne à signer en gardant la main sur l’application ; Pékin gagne à rendre la menace crédible avant que la loi s’applique ; les élus, qui ont voté à l’unanimité, gagnent à ne pas être associés aux coûts. Personne n’a été interrogé. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Étape", "Ce qui se passe", "Incertitude"],
    ["Signature", "La loi entre en vigueur ; règles à écrire", "Date non connue"],
    ["Application", "Choix des puces et des pays visés", "Discrétion présidentielle"],
    ["Riposte", "Terres rares, aimants, équipements", "Conditionnelle"],
], [70, (FULLW - 16) / 2 - 128, 58])
deep2 = [deep_tbl,
         P("Sources : " + ref(15, 16), "note"),
         P("Analyse : le levier chinois est l’aimant, pas la puce", "sub"),
         P("<i>Calcul HUGINN : si Pékin étend les contrôles aux équipements contenant des terres rares chinoises, il touche la fabrication de puces, donc précisément la chaîne que la loi veut verrouiller. La puissance américaine porte sur la conception et les outils ; la puissance chinoise sur les matières et les aimants. Chacun contrôle un goulet d’étranglement que l’autre ne peut remplacer à court terme.</i>"),
         P("Trois scénarios pour janvier", "sub"),
         P("<b>A. Application modérée</b> : signature, règles souples, riposte chinoise symbolique. " + conf("spéculatif")),
         P("<b>B. Escalade</b> : signature, restrictions chinoises sur les terres rares. " + conf("spéculatif")),
         P("<b>C. Marchandage</b> : application différée en échange de licences chinoises. " + conf("spéculatif")),
         P("<i>À surveiller : date de signature, texte d’application, annonces du ministère chinois du Commerce.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Puces contre aimants : deux goulets d’étranglement face à face", "title"),
              Spacer(0, 2),
              P("Ce que chaque camp peut bloquer, et ce que cela coûte à l’autre.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Une loi sur les puces <b>ne se mesure pas à ce qu’elle interdit à la Chine, mais à ce que la Chine peut interdire en retour.</b> "
                       "Objection : les mesures chinoises restent des hypothèses rapportées par des sources anonymes. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Besoin plausible, demande à prouver.</b> Une piste née de la menace chinoise sur les terres rares."),
    opp("L’idée", "Recycler les aimants permanents en fin de vie (moteurs, éoliennes, disques) pour récupérer néodyme et dysprosium hors de Chine. Si Pékin restreint ses exportations, tout approvisionnement alternatif gagne en valeur. " + ref(16)),
    opp("Pourquoi elle est fragile", "La menace est conditionnelle et rapportée par des sources anonymes ; le volume d’aimants récupérables est limité et dispersé ; des acteurs industriels financés existent déjà. HUGINN n’a trouvé ni prix, ni client, ni capacité installée dans les extraits du jour."),
    opp("Pourquoi la suivre", "La concentration est connue (environ 91 % des aimants raffinés) ; un acheteur contraint par une pénurie paie une prime de sécurité. Le seul risque est de construire pour une pénurie qui ne vient pas."),
    opp("Prochain test", "Mesurer le prix du néodyme et du dysprosium hors de Chine après toute annonce de Pékin ; identifier trois acheteurs prêts à signer un contrat d’approvisionnement long. Sans acheteur nommé, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Recycler les aimants : une prime de sécurité possible, pas un marché", "title"),
              Spacer(0, 2),
              P("Une menace sur les terres rares crée peut-être une demande de matière récupérée, mais aucun acheteur n’est identifié.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Une pénurie annoncée <b>ne devient un marché que lorsqu’un acheteur signe pour se couvrir : avant, c’est une hypothèse de stratège, non une demande.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Un <b>point d’étranglement</b> est une étape d’une chaîne de production que très peu d’acteurs, parfois un seul pays, maîtrisent, et que l’on ne peut contourner à court terme. Qui le contrôle peut ralentir toute la chaîne, et donc négocier. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Washington détient des points d’étranglement dans la conception des puces et les outils ; Pékin dans les terres rares et les aimants (environ 91 % du raffinage des aimants en 2024). La loi sur les puces et la riposte envisagée sont deux manières d’en faire un levier. " + ref(14, 16)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un levier utilisé trop tôt ou trop fort pousse l’autre à bâtir une alternative : les contrôles d’aujourd’hui fabriquent les concurrents de demain. Mais construire une alternative prend des années ; entre-temps, le levier garde sa valeur."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : un pays qui fournit presque tout un composant critique restreint ses ventes ; ses clients accélèrent le recyclage et la recherche de nouvelles mines, ce qui érode son avantage en une décennie, sans le supprimer."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le périmètre exact des restrictions chinoises annoncées.", "bodyl"),
    P("– Les prix des terres rares hors de Chine.", "bodyl"),
    P("– Les licences d’exportation effectivement accordées.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le point d’étranglement : le pouvoir de celui qu’on ne peut pas contourner", "title"),
              Spacer(0, 2),
              P("Pourquoi une chaîne mondiale a plus de valeur à son maillon le plus étroit.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le point d’étranglement rappelle que <b>la puissance économique se mesure moins à la taille d’un secteur qu’à la difficulté de le remplacer.</b> "
                       "Les parts de marché citées viennent d’un récit de Reuters, non d’un rapport de l’AIE lu directement.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Le revirement de Trump en 24 heures : une position rapportée comme « penchant vers le veto » a été démentie. " + ref(11, 18), "bodyl"),
    P("– Une loi unanime n’est pas une loi sans coût : l’application décidera. " + ref(12, 15), "bodyl"),
    P("– Un dix ans à 5 % et un noyau à 3,4 % fixent le prix du risque. " + ref(4, 8), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 28/12 : réouverture des marchés américains et première réaction aux déclarations de Trump et de Pékin ; promulgation de la loi. " + ref(2, 13)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("5/01 : déblocages d’actions Anthropic ; 26-27/01 : Fed ; 28/01 : PCE de décembre ; confirmation de la nouvelle date de la trêve. " + ref(10, 18, 19)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une restriction chinoise sur les terres rares après la signature. " + ref(14, 16) + " " + conf("spéculatif"), "bodyl"),
    P("– Une hausse de la Fed en janvier face à un marché d’actions à 5 % de son record. " + ref(10) + " " + conf("probable"), "bodyl"),
    P("– La fragilité de la trêve de Noël en Ukraine. " + ref(17) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide ; recyclage des aimants à surveiller (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les contrôles à l’exportation comme instrument de politique industrielle. " + ref(12, 15), "bodyl"),
    P("– Le retour de l’obligation comme actif concurrent de l’action. " + ref(4), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Application modérée", "Règles souples, signature rapide",
     "Riposte chinoise limitée, marchés stables"],
    ["B. Escalade", "Restrictions chinoises sur les terres rares",
     "Tension sur les aimants, les puces et les équipements"],
    ["C. Choc de taux", "Noyau PCE supérieur à 3,4 %, hausse de la Fed",
     "Pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une loi promise à la signature, une riposte annoncée, une Fed qui peut resserrer.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la question de la semaine n’est plus la signature mais <b>l’application, parce que c’est là que le président peut vendre à Pékin un adoucissement contre des licences.</b> "
               "La donnée à attendre est le texte d’application et la première mesure chinoise. "
               "Objection : les motivations du président sont déduites de ses propos. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall Street ends higher on Christmas Eve on trade optimism, megacap gains", "Yahoo Finance (dépêche)", "24/12/2026",
        "https://finance.yahoo.com/markets/stocks/articles/us-stock-futures-edge-higher-104241217.html", "secondaire"),
    src(2, "S&P 500 hits highest close since Nov. 13 as Dow gains 0.9% on Christmas Eve", "MLQ.ai", "24/12/2026",
        "https://mlq.ai/news/sp-500-hits-highest-close-since-nov-13-as-dow-gains-09-on-christmas-eve/", "secondaire"),
    src(3, "US stocks close early on Christmas Eve but not without a few gifts for the bulls", "investingLive", "24/12/2026",
        "https://investinglive.com/stocks/us-stocks-close-early-on-christmas-eve-but-not-without-a-few-gifts-for-the-bulls/", "secondaire"),
    src(4, "The Weekly Spread: What Shaped US Treasury Yields And The Dollar This Week", "Stocktwits via Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/markets/currencies/articles/weekly-spread-shaped-us-treasury-004116555.html", "secondaire"),
    src(5, "Weekly Markets Summary: Germany’s DAX Rises 3.30% While Shenzhen Loses 3.85%", "The Edge", "26/12/2026 (d’après l’adresse)",
        "https://edgeconsultancykw.com/weekly-markets-summary-26-december-2026/", "secondaire"),
    src(6, "Christmas Week Rally Lifts Stocks as the Dollar Pauses", "Global-View", "décembre 2026 (date non lue)",
        "https://global-view.com/week-in-review-christmas-week-rally/", "secondaire"),
    src(7, "Bitcoin Rises 1.36% to US$49,856", "The Rio Times", "25/12/2026 (d’après l’adresse)",
        "https://www.riotimesonline.com/crypto-markets-bitcoin-majors-friday-december-25-2026/", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(8, "The Fed’s Preferred Core Inflation Metric Just Hit a Three-Year High, Increasing the Odds of a Rate Hike in January", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/investing/2026/12/23/the-fed-s-preferred-core-inflation-metric-just-hit-a-three-year-high-increasing-the-odds-of-a-rate-hike-in-january/", "secondaire"),
    src(9, "US PCE Inflation: Core Surprises at 3.4%, 23 December 2026", "Admiral Markets", "23/12/2026",
        "https://admiralmarkets.com/analytics/traders-blog/us-pce-inflation-november-2026-result", "secondaire"),
    src(10, "Fed Rate Hike Odds Hit 85% as 10-Year Yield Tops 5%", "Pomegra", "décembre 2026 (date non lue)",
        "https://pomegra.io/news/fed-rate-hike-odds-hit-85-as-10-year-yield-tops-5", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(11, "Trump will sign sweeping export controls bill despite reservations", "NBC News", "24-25/12/2026 (titre lu dans les résultats, page non ouverte)",
        "https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312", "secondaire"),
    src(12, "Trump set to sign bill seeking AI chip curbs on China: What we know", "Al Jazeera", "25/12/2026",
        "https://www.aljazeera.com/news/2026/12/25/trump-set-to-sign-bill-seeking-ai-chip-curbs-on-china-what-we-know", "secondaire"),
    src(13, "China warns of “chaos” if Trump signs chip exports bill", "Axios", "25/12/2026",
        "https://www.axios.com/2026/12/25/china-us-chips-rare-earths", "secondaire"),
    src(14, "China again threatens retaliation if Trump signs chip export bill", "UPI", "25/12/2026",
        "https://www.upi.com/Top_News/World-News/2026/12/25/threatens-retaliation-Trump-signs-chip-export-bill/4261798231243", "secondaire"),
    src(15, "Trump says he’ll sign chip export bill, but ‘details’ are up to him", "The Hill", "décembre 2026 (date non lue)",
        "https://thehill.com/homenews/administration/6301918-trump-chip-export-controls-signature-details/", "secondaire"),
    src(16, "China weighs broader rare earth export curbs in showdown over US chip bill, sources say", "Taipei Times (Reuters)", "24/12/2026",
        "https://www.taipeitimes.com/News/biz/archives/2026/12/24/2003869994", "secondaire"),
    src(17, "Russian attack kills two in Ukraine as both countries trade accusations of Christmas truce violations", "ABC News (Australie)", "26/12/2026",
        "https://abc.net.au/news/2026-12-26/moscow-and-kyiv-trade-accusations-of-christmas-truce-violations/107537200", "secondaire"),
    src(18, "Trump rules out veto of chip export bill with billions in chipmakers’ China sales at stake", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/trump-will-sign-chip-export-bill/", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(19, "Anthropic closes at a record $157.05 in Christmas Eve half day", "MLQ.ai", "24/12/2026",
        "https://mlq.ai/news/anthropic-closes-at-a-record-15705-in-christmas-eve-half-day/", "secondaire"),
    src(20, "Stock Market Today, Dec. 24: Anthropic Stock Hits Record High, Putting Its $2 Trillion Valuation in Focus", "The Motley Fool", "24/12/2026",
        "https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-anthropic-stock-hits-record-high-putting-its-usd2-trillion-valuation-in-focus/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 26 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les clôtures du 24/12 diffèrent légèrement d’une source à l’autre (décimales) ; "
             "les probabilités de la Fed, le calendrier de la trêve (10/07/2027) et les mesures chinoises sur les terres rares n’ont pas été recoupés avec un document officiel ; l’horaire de l’entretien de Trump avec NBC est inconnu ; les définitions de la page 9 sont générales. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
