"""HUGINN Daily Brief — édition n° 033, vendredi 25 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-25.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Vendredi 25 décembre 2026"
ED = "Édition n° 033"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "033")

HEADLINE = ("Wall Street finit la veille de Noël en hausse (S&amp;P 500 +0,74 %), mais Trump a jusqu’au 1er janvier pour trancher sur la loi des puces")


cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Vendredi 25/12, Bourses américaines fermées : clôtures du jeudi 24/12/2026 (séance écourtée, 13 h à New York)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Jeudi, le S&amp;P 500 a gagné 0,74 % à 7 433 et le Dow Jones 0,86 % à 50 539, dans des volumes d’à peine 10,42 milliards de titres contre 18,6 de moyenne. "
         "Donald Trump, qui a jugé la loi sur les exportations de puces susceptible de provoquer « une guerre commerciale à grande échelle », doit signer ou opposer son veto d’ici le 1er janvier. "
         "Pékin menace de contre-mesures ; la prolongation de la trêve commerciale reste rapportée par un seul récit."),
    chart=dict(
        title="Variation, séance du jeudi 24/12/2026 (%)",
        note=("Clôtures du jeudi 24/12 : services de communication +1,2 %, Dow Jones 50 539 (+0,86 %), S&amp;P 500 7 433 (+0,74 %). "
              "Chiffres d’un récit de dépêche repris par des extraits de recherche ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Services de communication", 1.2, INK), ("Dow Jones", 0.86, INK), ("S&P 500", 0.74, INK)],
        xmin=0, xmax=1.5, step=0.5, decimals=2, signed=True),
    big=dict(value="10,42 Md",
             label="Titres échangés jeudi 24/12 sur les places américaines, contre 18,6 Md en moyenne sur 20 séances",
             note="Soit 56 % de la moyenne (calcul HUGINN) : une séance de faible profondeur."),
    stories=[
        ("Hausse de Noël",
         "S&amp;P 500 +0,74 % à 7 433, Dow +0,86 % à 50 539, séance de 13 h seulement ; les Bourses américaines rouvrent lundi 28/12."),
        ("Puces : veto en vue ?",
         "Trump évoque une « guerre commerciale » ; il a jusqu’au 1er janvier, et le Congrès est parti en congé."),
        ("Trêve avec la Chine",
         "Prolongation de six mois rapportée, non confirmée ; Pékin menace de contre-mesures contre la loi."),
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
items += item(1, "Veille de Noël : Wall Street monte dans un marché vide", "Marchés", "probable",
              "Selon un récit de dépêche, le S&amp;P 500 a gagné 0,74 % à 7 433 et le Dow Jones 0,86 % à 50 539 jeudi 24/12, séance close à 13 h à New York ; les services de communication (+1,2 %, Meta et Alphabet en tête) dominent les onze secteurs. Volume : 10,42 Md de titres contre 18,6 Md en moyenne. La clôture du Nasdaq Composite n’a pas été retrouvée. " + ref(1, 2, 3))
items += item(2, "Loi sur les puces : Trump parle de « guerre commerciale »", "Géopolitique", "probable",
              "Le président n’a pas dit s’il signerait le texte adopté à l’unanimité (331 voix contre 0 à la Chambre). Il a estimé qu’il pourrait provoquer « une guerre commerciale à grande échelle », et son délai constitutionnel court jusqu’au 1er janvier ; selon Bloomberg cité par un récit, ses propos penchent vers un veto. " + ref(11, 12, 13))
items += item(3, "Pékin promet des contre-mesures", "Géopolitique", "probable",
              "Le ministère chinois du Commerce dit qu’il prendra « résolument des mesures » si Washington va au bout, sans les détailler ; des analystes évoquent un durcissement sur les terres rares. " + ref(10, 14, 15))
items += item(4, "Trêve commerciale : sources divergentes", "Géopolitique", "spéculatif",
              "Un récit du 24/12 parle d’un accord de prolongation de six mois ; un titre évoque « jusqu’en juillet » ; mais d’autres extraits n’y voient qu’une intention des deux camps, et la trêve expire le 10/01/2027. Aucun texte officiel lu. " + ref(1, 15, 16))
items += item(5, "Taux à dix ans au-dessus de 5 %", "Marchés", "probable",
              "Le rendement à dix ans est resté autour de 5,02 % les 22 et 23/12 ; les obligations s’achemineraient vers leur première année perdante depuis 2022. Aucune valeur du 24/12 n’a été retrouvée. " + ref(5, 6))
items += item(6, "Anthropic : dernière clôture lue 152,90 $ (23/12)", "Technologie", "probable",
              "Le titre a regagné 10,9 % mercredi après un recul de 11 % sur deux séances ; la clôture du 24/12 n’a pas été trouvée. Un déblocage d’environ 303 M d’actions est annoncé le 5/01/2027. <b>Conflit d’intérêts : page 7.</b> " + ref(17, 18, 19))
items += item(7, "Bitcoin et or : relevés du 21/12 seulement", "Marchés", "spéculatif",
              "Dernières valeurs lues : or 3 622,69 $, bitcoin 44 803 $ (21/12). Aucune clôture du 24/12 pour le pétrole, l’or ni les cryptomonnaies. " + ref(8))
items += item(8, "Jour férié : marchés américains fermés", "Marchés", "probable",
              "Les Bourses américaines sont fermées ce vendredi 25/12 et rouvrent lundi 28/12 ; les prix publiés aujourd’hui sont ceux de la veille. " + ref(1, 3))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le vendredi 25/12 à 7 h (Paris) : les indices sont les clôtures du jeudi 24/12, les autres valeurs portent leur date. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations un matin de Noël", "title"),
              Spacer(0, 2),
              P("Vendredi 25 décembre : Wall Street a monté la veille de Noël, mais la loi sur les puces et la réplique de Pékin restent suspendues à la décision d’un seul homme.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 433", "+0,74 %", "Clôture jeudi 24/12 (séance écourtée) " + ref(1, 3)],
    ["Dow Jones", "50 539", "+0,86 %", "Clôture jeudi 24/12 (séance écourtée) " + ref(1, 3)],
    ["Nasdaq Composite", "25 028,96", "+1,14 %", "Clôture mercredi 23/12, dernière lue " + ref(4)],
    ["Russell 2000", "2 688,78", "+0,5 %", "Clôture mercredi 23/12, dernière lue " + ref(4)],
    ["Anthropic (ANT)", "152,90 $", "+10,92 %", "Clôture mercredi 23/12, dernière lue " + ref(17, 18)],
    ["Rendement 10 ans (É.-U.)", "≈ 5,02 %", "stable", "22–23/12, dernière valeur trouvée " + ref(6)],
    ["Or · bitcoin", "3 622,69 $ · 44 803 $", "−0,95 % · −3,45 %", "Lundi 21/12, dernière valeur trouvée " + ref(8)],
], [96, 84, 70, FULLW - 250])

mk_cols = [
    P("Une hausse dans un marché vide", "sub"),
    P("Jeudi, l’indice S&amp;P 500 progresse de 0,74 % à 7 433 et le Dow de 0,86 % à 50 539, avec 1,2 % de hausse pour les services de communication ; les Bourses ont fermé à 13 h. Mais 10,42 milliards de titres seulement ont changé de mains contre 18,6 en moyenne : la hausse s’est faite avec 56 % du volume habituel (calcul HUGINN). " + ref(1, 2, 3) + " " + conf("probable")),
    P("Encore loin du record d’octobre", "sub"),
    P("Un extrait daté du 23/12 situe le S&amp;P 500 (7 378) 5,6 % sous son record du 6 octobre ; avec 7 433, l’écart serait d’environ 4,9 % (calcul HUGINN). Des récits de « records de Noël » circulent, mais ils datent de 2025 : HUGINN ne parle donc pas de record. " + ref(5) + " " + conf("spéculatif")),
    P("Ce que l’on ne sait pas", "sub"),
    P("Pas de clôture du 24/12 pour le Nasdaq, Nvidia, Anthropic, le pétrole ni les taux : ces cases restent à leur dernière date lue plutôt qu’alimentées par des relevés incertains. " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Une hausse de Noël portée par peu d’ordres", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 24 décembre, séance écourtée ; marchés américains fermés aujourd’hui.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. Les lignes du 21 au 23/12 sont les dernières valeurs retrouvées.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une hausse de 0,74 % avec <b>56 % du volume habituel dit surtout que peu de vendeurs étaient présents, non que les acheteurs aient changé d’avis.</b> "
                       "Objection : les séances écourtées du 24/12 ont souvent été positives. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["25/12", "Bourses américaines fermées", "Calendrier " + ref(3)],
    ["28/12", "Réouverture des marchés américains", "Source " + ref(1)],
    ["01/01/2027", "Fin du délai de Trump sur la loi des puces", "Récit " + ref(11)],
    ["03/01/2027", "Nouveau Congrès", "Récit " + ref(11)],
    ["10/01/2027", "Expiration de la trêve sino-américaine", "Récit " + ref(15)],
    ["28/01/2027", "Prochain PCE (données de décembre)", "BEA " + ref(9)],
], [52, 150, (FULLW - 16) / 2 - 202])

eco_cols = [
    P("Un rendement à 5 % face à un noyau à 3,4 %", "sub"),
    P("Le rendement à dix ans stationne autour de 5,02 % ; le noyau du PCE de novembre est à 3,4 % sur un an. L’écart, d’environ 1,6 point, est un rendement réel approximatif (calcul HUGINN, qui rapproche un taux de marché d’une inflation passée). Un tel niveau rend l’obligation concurrente de tout actif qui ne verse rien. " + ref(6, 9) + " " + conf("probable")),
    P("Obligations, or, bitcoin : les refuges qui n’ont pas protégé", "sub"),
    P("Un récit annonce que les obligations s’orientent vers leur première année perdante depuis 2022 ; l’or (3 622,69 $ le 21/12) et le bitcoin (44 803 $) sont loin de leurs niveaux d’il y a quelques mois, un des extraits parlant d’une baisse de l’or de 14 % en 2026 (source non identifiée). La hausse des taux réels est le dénominateur commun plausible, non démontré. " + ref(5, 8) + " " + conf("spéculatif")),
    cal,
    P("Aucune publication macroéconomique majeure aujourd’hui : jour férié aux États-Unis. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Des taux à 5 % qui rendent le reste du marché plus fragile", "title"),
              Spacer(0, 2),
              P("Pas de chiffre nouveau aujourd’hui ; ce qui compte est le prix de l’argent face à une inflation de fond de 3,4 %.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Avec un rendement réel d’environ 1,6 point, <b>l’obligation redevient un concurrent sérieux de l’action, de l’or et du bitcoin : la fin d’année a plus rémunéré la prudence que le risque.</b> "
                       "Objection : un rendement réel calculé avec une inflation passée est un ordre de grandeur, non une mesure. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["10/12/2026", "Trump annonce vouloir prolonger la trêve commerciale avec la Chine", ref(15)],
    ["22/12/2026", "La Chine promet de riposter aux nouvelles restrictions américaines sur les puces", ref(10)],
    ["23/12/2026", "Trump : la loi pourrait causer « une guerre commerciale à grande échelle » ; délai au 1er janvier", ref(11, 12)],
    ["24/12/2026", "Prolongation de six mois rapportée par un récit de marché, sans texte officiel", ref(1, 16)],
    ["À venir", "Signature ou veto ; contre-mesures chinoises ; 10/01/2027, fin de la trêve", ref(11, 15)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Un texte que personne n’a combattu et que son destinataire redoute", "sub"),
    P("Le texte, adopté sans opposition par les deux chambres (331 voix contre 0 à la Chambre), vise à resserrer l’accès chinois aux puces d’IA avancées. Le président n’a pas dit s’il le signerait ; il a évoqué un risque de « guerre commerciale à grande échelle », ce qui, selon Bloomberg repris par un récit, penche vers le veto. Son délai expire le 1er janvier. " + ref(11, 12, 13) + " " + conf("probable")),
    P("Une correction : le veto serait plus difficile à surmonter qu’annoncé", "sub"),
    P("Notre édition du 24/12 jugeait un dépassement du veto « à portée » après un vote de 331 contre 0. Les extraits d’aujourd’hui nuancent : les parlementaires sont partis en congé, la législature se termine le 3 janvier et les démocrates, qui contrôlent le prochain Congrès, repasseraient le texte plutôt que d’annuler un veto. Un vote de 331 à 0 ne vaut pas deux tiers présents à Washington un 31 décembre. " + ref(11) + " " + conf("probable")),
    P("Trêve : deux lectures", "sub"),
    P("Pékin dit vouloir prolonger la trêve mais menace des « contre-mesures » si la loi est signée ; un récit de marché parle déjà d’une prolongation de six mois. Les deux ne se lisent pas ensemble : l’une des deux versions est prématurée. " + ref(1, 14, 15, 16) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces : le compte à rebours du 1er janvier", "title"),
              Spacer(0, 2),
              P("Une loi unanime, un président réticent, une Chine qui menace : l’issue se jouera en sept jours.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Le jugement sur l’annulation d’un veto est un raisonnement de procédure, non une information.", "note")]),
])

tech1 = []
tech1 += qa("1. Que contient la loi ?",
            "Selon des récits, elle comprend notamment le CHIP Security Act, qui créerait un mécanisme de vérification de l’emplacement des puces exportées, et le MATCH Act, qui chercherait à aligner des partenaires comme les Pays-Bas et le Japon sur le régime américain d’exportation. Le détail du texte n’a pas été lu. " + ref(10, 14, 15) + " " + conf("probable"))
tech1 += qa("2. Qui s’y oppose, et pourquoi ?",
            "Le président y voit un risque de guerre commerciale et a dit à la presse que le texte pourrait faire baisser « très substantiellement » certains titres ; la Chine promet des contre-mesures. Les fabricants de puces et leurs clients n’ont pas été cités nommément. " + ref(11, 12, 15) + " " + conf("probable"))
tech1 += qa("3. Et pour les valeurs d’IA ?",
            "Anthropic a rebondi de 10,92 % mercredi malgré cette incertitude, et le marché a progressé jeudi : l’hypothèse d’un veto semble déjà en partie dans les cours, ou ignorée dans des volumes de Noël. La clôture d’Anthropic du 24/12 n’a pas été trouvée. " + ref(17, 18, 1) + " " + conf("spéculatif"))
tech1 += qa("4. Quel lien avec Anthropic ?",
            "Aucun fait d’entreprise n’est annoncé : la loi toucherait les fournisseurs de calcul de l’ensemble du secteur, non une société en particulier. Les déblocages d’actions d’Anthropic (303 M le 5/01/2027) restent un autre facteur de prix. " + ref(19) + " " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "La décision avant le 1er janvier, la réaction du 28/12 à la réouverture, les actes chinois sur les terres rares, et la lecture du texte pour savoir qui devrait vérifier l’emplacement des puces.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("La loi sur les puces : de quoi parle-t-on exactement ?", "title"), Spacer(0, 2),
              P("Un paquet de contrôle des exportations adopté sans opposition et dont le contenu précis reste peu connu.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un texte voté 331 à 0 et pourtant <b>redouté par celui qui doit le signer : l’unanimité du Congrès dit que le sujet est consensuel à Washington, non qu’il soit sans coût pour les entreprises et les alliés.</b> "
                       "Objection : le contenu n’a pas été lu, seulement résumé. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action est citée dans cette édition, et dont les fournisseurs de calcul seraient concernés par la loi examinée. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Texte adopté sans opposition ; réserves publiques du président ; délai jusqu’au 1er janvier ; Congrès en congé et nouveau Congrès le 3 janvier ; Pékin menace de contre-mesures ; trêve jusqu’au 10/01/2027. " + ref(10, 11, 12, 15)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La Maison-Blanche gagne à laisser planer le doute : un veto menacé pèse sur Pékin comme sur les parlementaires. Les élus gagnent à un texte unanime que le président porte seul. Pékin gagne à menacer avant d’avoir à agir. Personne n’a été interrogé. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Issue", "Conséquence immédiate", "Condition"],
    ["Signature", "La loi s’applique ; riposte chinoise probable", "Décision avant le 1er/01"],
    ["Veto", "Texte à repasser au nouveau Congrès après le 3/01", "Deux tiers pour l’annuler"],
    ["Silence", "Selon la procédure : loi sans signature ou veto de poche", "Voir page 9"],
], [70, (FULLW - 16) / 2 - 128, 58])
deep2 = [deep_tbl,
         P("Procédure de principe ; sources : " + ref(11, 12), "note"),
         P("Analyse : un veto ne tue pas le texte", "sub"),
         P("<i>Calcul HUGINN : un veto efface le 3 janvier le calendrier du Congrès sortant et relance le texte à zéro devant le nouveau, où l’unanimité de départ suggère une adoption rapide. Il gagne donc surtout du temps, pour négocier avec Pékin avant l’expiration de la trêve du 10 janvier. Le président peut y trouver son intérêt même sans aimer le texte.</i>"),
         P("Trois scénarios pour la semaine", "sub"),
         P("<b>A. Signature</b> : Pékin riposte, tension sur les terres rares et sur les valeurs de puces. " + conf("spéculatif")),
         P("<b>B. Veto</b> : texte repoussé après le 3/01, soulagement de court terme. " + conf("spéculatif")),
         P("<b>C. Silence</b> : issue procédurale incertaine, voir le concept du jour. " + conf("spéculatif")),
         P("<i>À surveiller : 28/12, réouverture ; 1er/01, échéance ; 10/01, trêve.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Veto, signature ou silence : l’arithmétique de la semaine", "title"),
              Spacer(0, 2),
              P("Qui gagne quoi à chaque issue, avant l’échéance du 1er janvier.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un veto sur un texte unanime <b>ne vaut pas rejet : il vaut délai, et le délai est la vraie monnaie de cette négociation avec Pékin.</b> "
                       "Objection : les motivations du président sont déduites de ses propos, non connues. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Idée examinée, pas assez solide aujourd’hui.</b> Une piste née de la loi, subordonnée à une signature incertaine."),
    opp("Piste : vérifier l’emplacement des puces", "Si le CHIP Security Act est signé, des fabricants et des exportateurs devront prouver où se trouvent leurs puces. Un service de vérification (attestation matérielle, audit, outils de conformité) répondrait à un besoin réglementaire créé par la loi. " + ref(10, 14)),
    opp("Pourquoi elle est fragile", "Aucune loi signée, aucun texte lu, aucun acheteur identifié ; les fabricants eux-mêmes sont les mieux placés pour bâtir cette vérification, et un veto repousse la demande. Un besoin qui dépend d’un décret n’est pas un marché."),
    opp("Pourquoi ne pas forcer", "Le 25/12 offre peu de faits : un récit de loi, un récit de menace. HUGINN préfère signaler une piste conditionnelle plutôt que présenter un modèle d’affaires qui n’a pas de client."),
    opp("Prochain test", "Lire le texte adopté pour savoir qui doit vérifier, avec quelle technique, et sous quelle sanction ; chercher qui achète déjà de la conformité à l’export. Sans acheteur nommé après le 1er/01, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("La vérification des puces : un besoin possible, pas encore un marché", "title"),
              Spacer(0, 2),
              P("Une loi non signée crée peut-être une demande de conformité, mais personne ne l’a encore payée.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un marché né d’une loi <b>n’existe qu’une fois la loi signée, appliquée et contrôlée : avant, c’est une hypothèse, non une demande.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Aux États-Unis, le président dispose de dix jours (dimanches exclus) pour signer une loi adoptée ou la renvoyer au Congrès avec ses objections. S’il ne fait rien alors que le Congrès siège, la loi entre en vigueur sans signature. Si le Congrès s’est ajourné de sorte qu’il ne peut pas recevoir le renvoi, la loi ne devient pas loi : c’est le <b>veto de poche</b>. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Le texte sur les puces est sur le bureau du président, dont le délai court jusqu’au 1er janvier, et les parlementaires sont partis en congé avant la fin de la législature le 3 janvier. Le président peut donc signer, opposer un veto, ou ne rien faire. " + ref(11, 12)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Le veto de poche prive le Congrès d’un vote d’annulation, mais ne tue pas le texte : un nouveau Congrès peut le repasser. Son application aux courts ajournements est contestée, et les assemblées maintiennent souvent des séances de pure forme pour l’écarter ; HUGINN ne tranche pas ici si cette voie serait praticable, ce que les extraits ne disent pas."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : un projet adopté en décembre, que le président ne signe pas avant la fin de la législature, peut être considéré comme mort par le président et comme loi par le Congrès : la bataille se joue alors devant les tribunaux, non au vote."),
    P("Ce qu’il faut observer", "sub"),
    P("– Une signature ou un message de veto avant le 1er janvier.", "bodyl"),
    P("– Le maintien de séances de pure forme au Congrès.", "bodyl"),
    P("– La réaction de Pékin avant le 10 janvier.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le veto de poche : quand l’inaction du président devient une décision", "title"),
              Spacer(0, 2),
              P("Pourquoi l’absence de signature peut suffire à bloquer une loi.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("La procédure rappelle que <b>le temps est une arme institutionnelle : un président qui ne dit rien peut décider, si le calendrier du Congrès le lui permet.</b> "
                       "La jurisprudence sur ces cas est faible et les extraits d’aujourd’hui n’en parlent pas.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une hausse dans un marché vide dit peu : 56 % du volume habituel. " + ref(1), "bodyl"),
    P("– Une loi unanime n’est pas une loi acquise : la signature compte plus que le vote. " + ref(11, 12), "bodyl"),
    P("– Le rendement réel d’environ 1,6 point change le prix du risque. " + ref(6, 9), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Vendredi 25 : marchés fermés ; lundi 28 : réouverture et première réaction à la loi ; jeudi 31/12 – vendredi 1er/01 : échéance du délai présidentiel. " + ref(1, 11)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("3/01 : nouveau Congrès ; 5/01 : déblocage d’environ 303 M d’actions d’Anthropic ; 10/01 : expiration de la trêve ; 28/01 : PCE de décembre. " + ref(9, 11, 15, 19)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une riposte chinoise sur les terres rares si la loi est signée. " + ref(10, 15) + " " + conf("spéculatif"), "bodyl"),
    P("– Des taux à 5 % qui pèsent sur les valeurs de croissance. " + ref(6) + " " + conf("spéculatif"), "bodyl"),
    P("– Un rebond de Noël pris pour une tendance. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide ; conformité de l’emplacement des puces à surveiller (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le contrôle des exportations de puces comme objet du Congrès. " + ref(11, 13), "bodyl"),
    P("– Le retour de l’obligation comme actif concurrent de l’action. " + ref(5, 6), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Signature", "Le président promulgue avant le 1er/01",
     "Contre-mesures chinoises, tension sur les puces et les terres rares"],
    ["B. Veto", "Renvoi motivé ou veto de poche",
     "Texte repoussé, soulagement de court terme, relance en janvier"],
    ["C. Choc de taux", "Rendement à dix ans durablement au-dessus de 5 %",
     "Pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un marché apaisé par la fête, une loi suspendue à une signature et un rendement qui reste à 5 %.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la décision du président est le seul événement de la semaine qui puisse changer la lecture des marchés, et <b>un veto, plus probable que le reste selon un récit, ne règlerait rien : il déplacerait la bataille au 3 janvier, quelques jours avant la fin de la trêve.</b> "
               "La donnée à attendre est le comportement du 28/12 dans des volumes redevenus normaux. "
               "Objection : la propension au veto repose sur des propos rapportés. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall Street ends higher on Christmas Eve on trade optimism, megacap gains", "The Spokesman-Review", "24/12/2026",
        "https://www.spokesman.com/stories/2026/dec/24/wall-street-ends-higher-on-christmas-eve-on-trade-/", "secondaire"),
    src(2, "Stock Market Today, Dec. 24: Stocks Keep Climbing as Easing Trade Tensions Fuel a Santa Claus Rally", "The Motley Fool", "24/12/2026",
        "https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-stocks-keep-climbing-as-easing-trade-tensions-fuel-a-santa-claus-rally/", "secondaire"),
    src(3, "Wall Street advances in abbreviated Christmas Eve trading as Santa Claus rally period opens", "The Intelligent", "24/12/2026 (d’après l’adresse)",
        "https://theintelligent.us/economy/2026/wall-street-advances-abbreviated-christmas-eve-trading-santa-claus-rally-period-opens", "secondaire"),
    src(4, "How major US stock indexes fared Wednesday 12/23/2026", "ABC News (dépêche)", "23/12/2026",
        "https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-wednesday-12232026-139154854", "secondaire"),
    src(5, "Bonds are headed for their first losing year since 2022 as the 10-year tops 5 %", "TheStreet", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://pro.thestreet.com/stock-market-today/bonds-are-headed-for-their-first-losing-year-since-2022-as-the-10-year-tops-5", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "Daily Financial Forex Market Recap, 22 December 2026", "BabyPips", "22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://babypips.com/news/daily-financial-forex-market-recap-2026-12-22", "secondaire"),
    src(7, "investingLive Americas FX news wrap 22 Dec: It’s a Wrap: AI stocks slide as Bitcoin and oil surge", "investingLive", "22/12/2026",
        "https://investinglive.com/news/investinglive-americas-fx-news-wrap-22-dec-it-s-a-wrap-ai-stocks-slide-as-bitcoin-and-oil-surge/", "secondaire"),
    src(8, "Daily Financial Forex Market Recap, 21 December 2026", "BabyPips", "21/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-21", "secondaire"),
    src(9, "Personal Income and Outlays, November 2026", "Bureau of Economic Analysis", "23/12/2026 (titre lu dans les résultats, page non ouverte)",
        "https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026", "primaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(10, "China vows retaliation over new US curbs on exports of advanced computer chips", "The Washington Times", "22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.washingtontimes.com/news/2026/dec/22/china-vows-retaliation-new-us-curbs-exports-advanced-computer-chips/", "secondaire"),
    src(11, "Trump calls unanimous chip export bill a trade war risk, with veto decision due by January 1", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/trump-chip-export-bill-trade-war-veto/", "secondaire"),
    src(12, "‘We’ll see’: Trump noncommittal on signing chip export control bill that Congress passed unanimously", "ABC7 (dépêche)", "décembre 2026 (date non lue)",
        "https://abc7.com/story/see-trump-noncommittal-signing-chip-export-control-bill-congress-passed-unanimously/20189097/", "secondaire"),
    src(13, "Chip export control bill goes to Trump’s desk after 331 to zero vote in House", "Gizmodo", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://gizmodo.com/chip-export-control-bill-goes-to-trumps-desk-after-331-to-zero-vote-in-house-2000855095", "secondaire"),
    src(14, "US chip curbs undercut trade truce, daring China to hit back", "The Star (Malaisie)", "23/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.thestar.com.my/business/business-news/2026/12/23/us-chip-curbs-undercut-trade-truce-daring-china-to-hit-back", "secondaire"),
    src(15, "China threatens countermeasures over US chip export bill as trade truce nears January 10 expiry", "StockAnalysis", "décembre 2026 (date non lue)",
        "https://stockanalysis.com/news/china-countermeasures-us-chip-export-bill/", "secondaire"),
    src(16, "U.S. and China extend trade truce until July", "The Daily Wire", "décembre 2026 (titre reconstitué d’après l’adresse ; contenu non lu)",
        "https://www.dailywire.com/news/u-s-and-china-extend-trade-truce-until-july", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(17, "Why Anthropic Stock Surged Today", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/investing/2026/12/23/why-anthropic-stock-surged-today/", "secondaire"),
    src(18, "Anthropic rebounds 10% to retake $2T market cap after worst two-day drop since IPO", "StockAnalysis", "23/12/2026 (date non lue)",
        "https://stockanalysis.com/news/anthropic-jumps-10-percent-back-above-2-trillion/", "secondaire"),
    src(19, "Anthropic Hits a New High, Up 11% in a Week. Is Its Lockup Just “A Notable but Temporary Overhang”?", "TIKR", "décembre 2026 (date non lue)",
        "https://www.tikr.com/blog/anthropic-hits-a-new-high-up-11-in-a-week-is-its-lockup-just-a-notable-but-temporary-overhang", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 25 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue : la page du BEA est citée d’après son titre et son extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les clôtures du 24/12 (S&amp;P 500, Dow) proviennent d’un seul récit de dépêche ; la clôture du Nasdaq, de Nvidia, d’Anthropic, du pétrole et des taux du 24/12 n’a pas été trouvée ; "
             "le texte de la loi, la trêve prolongée et le calendrier exact du Congrès n’ont pas été lus ; l’or et le bitcoin datent du 21/12 ; l’écart au record d’octobre est un calcul ; les définitions de la page 9 sont générales. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
