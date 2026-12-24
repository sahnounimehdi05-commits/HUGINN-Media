"""HUGINN Daily Brief — édition n° 032, jeudi 24 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-24.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Jeudi 24 décembre 2026"
ED = "Édition n° 032"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "032")

HEADLINE = ("Wall Street rebondit (S&amp;P 500 +0,82 %), Anthropic bondit de 10,9 % et l’inflation sous-jacente américaine monte à 3,4 %")


cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Jeudi, avant l’ouverture européenne : clôtures de Wall Street du mercredi 23/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 a gagné 0,82 % mercredi, à 7 378,44, le Nasdaq Composite 1,14 % et le Dow Jones 0,65 %, les onze secteurs terminant en hausse. "
         "Anthropic a clôturé à 152,90 $ (+10,92 %), au-dessus de 2 000 Md$ de capitalisation. "
         "Le PCE de novembre ressort à 3,8 % sur un an, et 3,4 % hors alimentation et énergie, un plus haut depuis novembre 2023."),
    chart=dict(
        title="Variation, séance du mercredi 23/12/2026 (%)",
        note=("Clôtures du mercredi 23/12 : Anthropic 152,90 $ (+10,92 %), Nvidia 140,81 $ (+4,36 %), Nasdaq Composite 25 028,96 (+1,14 %), S&amp;P 500 7 378,44 (+0,82 %), Dow Jones 50 106,46 (+0,65 %). "
              "Chiffres d’extraits de recherche concordants ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Anthropic", 10.92, INK), ("Nvidia", 4.36, INK), ("Nasdaq", 1.14, INK), ("S&P 500", 0.82, INK), ("Dow Jones", 0.65, INK)],
        xmin=0, xmax=12, step=2, decimals=2, signed=True),
    big=dict(value="3,4 %",
             label="PCE sous-jacent de novembre sur un an (3,3 % en octobre), publié mercredi 23/12",
             note="L’indice d’ensemble : 3,8 % sur un an, +0,1 % sur le mois."),
    stories=[
        ("Inflation : le noyau monte",
         "PCE sous-jacent à 3,4 % (+0,2 % sur le mois), tiré par les services ; l’ensemble à 3,8 %, un peu au-dessus de 3,7 % attendu."),
        ("Wall Street rebondit",
         "S&amp;P 500 +0,82 %, Nasdaq +1,14 %, Dow au-dessus de 50 000 ; Nvidia +4,4 % après −4,6 % mardi."),
        ("Anthropic : +10,9 %",
         "152,90 $, après deux séances de baisse ; la loi sur les puces attend une signature incertaine. Conflit d’intérêts signalé."),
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
items += item(1, "PCE de novembre : le noyau à 3,4 %", "Économie", "probable",
              "Selon le BEA (extraits), l’indice des prix PCE a progressé de 0,1 % sur le mois et de 3,8 % sur un an (3,7 % attendu) ; hors alimentation et énergie, +0,2 % sur le mois et 3,4 % sur un an contre 3,3 % en octobre, un plus haut depuis novembre 2023. Les services hors énergie ont monté de 0,34 %, les biens hors alimentation et énergie ont reculé de 0,03 %. " + ref(6, 7, 8))
items += item(2, "Wall Street rebondit, onze secteurs sur onze", "Marchés", "probable",
              "Clôtures du mercredi 23/12 : S&amp;P 500 7 378,44 (+0,82 %), Nasdaq Composite 25 028,96 (+1,14 %), Dow Jones 50 106,46 (+0,65 %). Nvidia gagne environ 4,4 % (140,81 $), après −4,6 % mardi. " + ref(1, 2, 3))
items += item(3, "Anthropic : +10,92 %, à 152,90 $", "Technologie", "probable",
              "Après un recul d’environ 11 % sur deux séances, le titre repasse au-dessus de 2 000 Md$ de capitalisation ; des analystes se montrent favorables (Jefferies maintient 165 $, Dan Ives passe à 200 $). Le record de clôture reste 155,07 $ (18/12). <b>Conflit d’intérêts : page 7.</b> " + ref(14, 15, 16))
items += item(4, "Puces : la loi attend la signature présidentielle", "Géopolitique", "probable",
              "Le Congrès a transmis le texte au président, qui a exprimé des réserves (« on verra » selon un récit). Son sort conditionne la lecture de la séance de mardi. " + ref(2, 13, 16))
items += item(5, "Trêve commerciale sino-américaine : prolongation rapportée", "Géopolitique", "spéculatif",
              "Plusieurs récits font état d’une prolongation de six mois ; la trêve courait jusqu’au 10/01/2027 et Donald Trump avait annoncé le 10/12 vouloir la prolonger. Les termes officiels n’ont pas été lus. " + ref(4, 10, 11))
items += item(6, "Rendement à dix ans au-dessus de 5 %, avant le PCE", "Marchés", "probable",
              "Le rendement à dix ans était à 5,016 % le lundi 21/12 ; la Fed a relevé ses taux le 9/12. Aucune clôture du 23/12 n’a été retrouvée pour les taux, le pétrole, l’or ni le bitcoin. " + ref(17))
items += item(7, "Croissance américaine : 2,3 %", "Économie", "spéculatif",
              "Une source indique que la troisième estimation du PIB du troisième trimestre ressort à 2,3 %, inchangée ; la base de comparaison (annualisée ou sur un an) n’est pas précisée. " + ref(1))
items += item(8, "Veille de Noël : séance écourtée aujourd’hui", "Marchés", "probable",
              "Les Bourses américaines ferment tôt ce jeudi 24/12 et restent fermées vendredi 25/12 (calendrier général) : les volumes sont minces et les mouvements parfois exagérés. " + ref(1))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le jeudi 24/12 à 7 h (Paris) : les indices sont les clôtures du mercredi 23/12, les autres valeurs portent leur date. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant la veille de Noël", "title"),
              Spacer(0, 2),
              P("Jeudi 24 décembre : Wall Street a effacé la baisse de mardi, mais le PCE de novembre montre un noyau d’inflation qui monte encore.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 378,44", "+0,82 %", "Clôture mercredi 23/12 " + ref(1, 2)],
    ["Nasdaq Composite", "25 028,96", "+1,14 %", "Clôture mercredi 23/12 " + ref(1, 2)],
    ["Dow Jones", "50 106,46", "+0,65 %", "Clôture mercredi 23/12 " + ref(1, 2)],
    ["Nvidia", "140,81 $", "+4,36 %", "Clôture mercredi 23/12 " + ref(1, 5)],
    ["Anthropic (ANT)", "152,90 $", "+10,92 %", "Clôture mercredi 23/12 " + ref(14, 15)],
    ["Anthropic (ANT)", "≈ 137,8 $", "≈ −7,2 %", "Clôture mardi 22/12, déduite des +10,92 % " + ref(14, 18)],
    ["Rendement 10 ans (É.-U.)", "5,016 %", "+3,65 pb", "Lundi 21/12, dernière valeur trouvée " + ref(17)],
    ["Or · bitcoin", "3 622,69 $ · 44 803 $", "−0,95 % · −3,45 %", "Lundi 21/12, dernière valeur trouvée " + ref(17)],
], [96, 84, 70, FULLW - 250])

mk_cols = [
    P("Un rebond large, pas seulement technologique", "sub"),
    P("Mercredi, les onze secteurs du S&amp;P 500 ont terminé en hausse : l’indice gagne 60,37 points, au-dessus de la clôture de lundi (7 349), et le Dow repasse la barre des 50 000. Le Nasdaq Composite récupère 1,14 % après −1,08 % mardi. Sur deux jours, le S&amp;P 500 gagne donc environ 0,4 % par rapport à lundi. " + ref(1, 2, 3, 17) + " " + conf("probable")),
    P("Nvidia récupère l’essentiel de sa baisse", "sub"),
    P("Le titre remonte de 4,36 % à 140,81 $ après −4,6 % mardi, soutenu selon un récit par un article du New York Times évoquant des achats de puces de SpaceX d’environ 250 Md$ en 2027, non vérifié ici. La note de S&amp;P Global (AA−, perspective négative) reste abaissée. " + ref(1, 5) + " " + conf("spéculatif")),
    P("Ce que l’on ne sait pas", "sub"),
    P("Pas de clôture du 23/12 pour le rendement à dix ans, le pétrole, l’or ni le bitcoin : l’inflation sous-jacente à 3,4 % pèse sur la trajectoire de la Fed, mais la réaction des taux n’a pas été lue. Ces cases restent vides plutôt qu’alimentées par des relevés anciens. " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Rebond sur tout le front : Wall Street efface la baisse de mardi", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : mercredi 23 décembre ; séance écourtée aujourd’hui, fermeture vendredi.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. La clôture d’Anthropic du 22/12 est déduite par HUGINN.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un rebond de 0,82 % <b>après une chute de 0,42 % ne tranche rien : il dit que la baisse de mardi a surtout été un réflexe sur les puces, non une révision de la demande d’IA.</b> "
                       "Objection : en séance de Noël, quelques ordres suffisent à déplacer les prix. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["23/12", "PCE de novembre, publié (8 h 30 à New York)", "Plusieurs sources " + ref(6, 7, 8)],
    ["24/12", "Séance américaine écourtée", "Calendrier général"],
    ["25/12", "Bourses américaines fermées", "Calendrier général"],
    ["28/01/2027", "Prochain PCE (données de décembre)", "BEA, extrait " + ref(6)],
], [52, 150, (FULLW - 16) / 2 - 202])

eco_cols = [
    P("Le noyau accélère, tiré par les services", "sub"),
    P("Le noyau du PCE ressort à 3,4 % sur un an, contre 3,3 % en octobre, plus haut depuis novembre 2023, avec +0,2 % sur le mois. Les services hors énergie progressent de 0,34 % pendant que les biens hors alimentation et énergie reculent de 0,03 % : l’inflation se déplace des objets vers les prestations, plus rigides. L’indice d’ensemble, à 3,8 %, dépasse d’un dixième l’attente de 3,7 %. " + ref(6, 7, 9) + " " + conf("probable")),
    P("Revenus et dépenses : la demande tient", "sub"),
    P("Le revenu personnel augmente de 94,3 Md$ (+0,3 %) et la dépense réelle de 57,6 Md$ (+0,3 %) en novembre : les ménages dépensent à un rythme proche de leurs revenus, ce qui ne dessine ni un choc de demande ni un répit pour les prix. Troisième estimation du PIB du troisième trimestre : 2,3 % selon une source, sans précision de base. " + ref(6, 1) + " " + conf("probable")),
    cal,
    P("Données tirées d’extraits ; la page du BEA n’a pas pu être ouverte. Calendrier de Noël : règle générale des places américaines.", "note"),
    P("La Fed a relevé ses taux le 9/12 (selon un aperçu du PCE) ; ce relèvement n’a pas été vérifié sur une source primaire. " + ref(8)),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Le PCE de novembre : l’inflation de fond monte encore, portée par les services", "title"),
              Spacer(0, 2),
              P("Un indice d’ensemble de 3,8 % et un noyau de 3,4 % : des chiffres proches des attentes, mais dans la mauvaise direction.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand les biens reculent et que les services accélèrent, <b>l’inflation cesse d’être un accident de la chaîne d’approvisionnement : elle devient un loyer que l’économie se verse à elle-même, que seule une demande plus faible fait céder.</b> "
                       "Objection : un mois de noyau à +0,2 % n’est pas une tendance. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["10/12/2026", "Trump annonce que les États-Unis prolongeront la trêve commerciale avec la Chine, qui expirait le 10/01/2027", ref(10)],
    ["17/12/2026", "Le ministère chinois du Commerce dit vouloir prolonger l’application des arrangements de Kuala Lumpur", ref(12)],
    ["23/12/2026", "Prolongation de six mois rapportée ; le texte sur les puces part chez le président, qui hésite", ref(2, 4, 16)],
    ["À venir", "Signature ou veto de la loi sur les puces (non connue)", ref(13)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Une trêve prolongée, une loi qui la contredit", "sub"),
    P("Plusieurs récits du 23/12 font état d’une prolongation de six mois de la trêve commerciale avec la Chine, qui devait expirer le 10 janvier 2027 ; Donald Trump l’avait annoncée le 10/12 et le ministère chinois du Commerce disait le 17/12 travailler à la prolonger. Les termes précis n’ont pas été lus. " + ref(4, 10, 12) + " " + conf("probable")),
    P("Le président face à une loi qu’il n’a pas voulue", "sub"),
    P("Le Congrès a adopté sans opposition le paquet de contrôle des exportations de puces d’IA ; le président aurait exprimé des réserves (« on verra »). Un veto pourrait être surmonté à la majorité des deux tiers, qu’un vote de 331 contre 0 laisse à portée (raisonnement général de procédure). Les récits associent le rebond des puces à cette hésitation et à la trêve. " + ref(13, 16) + " " + conf("spéculatif")),
    P("Terres rares : des valeurs en hausse", "sub"),
    P("Un récit titre sur un rebond des valeurs de terres rares mercredi, que HUGINN n’a pas pu détailler : le lien avec la trêve est plausible, non démontré. " + ref(1) + " " + conf("spéculatif")),
    P("Ukraine, Golfe, banques centrales", "sub"),
    P("Rien de daté du 23/12 n’a été retrouvé ; les derniers faits restent ceux des éditions précédentes. " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Trêve avec la Chine, loi sur les puces : Washington tire dans deux directions", "title"),
              Spacer(0, 2),
              P("Prolonger la paix commerciale tout en fermant l’accès aux puces : les deux décisions ne se lisent pas ensemble.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Le veto et sa possible annulation sont un raisonnement général de procédure.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé mercredi ?",
            "Anthropic (ANT) a gagné 10,92 % à 152,90 $, le meilleur résultat du Nasdaq-100 ce jour, et repasse au-dessus de 2 000 Md$ de capitalisation, après un creux de près de 12 % en séance le lundi 21/12, premier jour au Nasdaq-100 (clôture −4,2 %), puis un nouveau recul mardi. " + ref(14, 15, 17) + " " + conf("probable"))
tech1 += qa("2. Qu’est-ce qui a porté le titre ?",
            "Les récits citent la trêve commerciale, les réserves du président sur la loi des puces et des relèvements d’objectif : Jefferies maintient 165 $, Dan Ives passe à 200 $. Aucun fait propre à l’entreprise n’est mentionné. " + ref(14, 15, 16) + " " + conf("spéculatif"))
tech1 += qa("3. Et la clôture de mardi ?",
            "Non lue : en divisant 152,90 $ par 1,1092, HUGINN déduit environ 137,8 $, soit −7,2 % pour la séance, conforme à l’un des récits de mardi. " + ref(18, 14) + " " + conf("probable"))
tech1 += qa("4. Où en est-on par rapport au record ?",
            "Le record de clôture est de 155,07 $ (18/12) : le titre en reste à 1,4 %. Le prix d’introduction était de 83 $ (18/11). " + ref(19, 20) + " " + conf("probable"))
tech1 += qa("5. Que surveiller ?",
            "La séance écourtée du 24/12, la signature de la loi sur les puces, qui touche les fournisseurs de calcul d’Anthropic, et les déblocages d’actions annoncés dans l’édition n° 029 (5/01/2027).")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Anthropic reprend 10,9 % en une séance et touche à nouveau 2 000 Md$", "title"), Spacer(0, 2),
              P("152,90 $ mercredi, à 1,4 % du record de clôture ; la clôture de mardi est déduite, non lue.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Deux séances de chute, une séance de rebond : <b>le titre ne raconte pas l’IA mais la liquidité d’un titre neuf, tiré dans les deux sens par des flux qui n’ont rien à voir avec ses revenus.</b> "
                       "Objection : les objectifs d’analystes cités sont des opinions, non des faits. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les cours.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action fait l’objet de cette page. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés et des mécanismes généraux. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Record de clôture à 155,07 $ le 18/12 ; 148,50 $ le 21/12 (−4,2 %) ; environ 137,8 $ le 22/12 (déduit) ; 152,90 $ le 23/12 (+10,92 %). Soit environ −11 % sur lundi-mardi, puis +10,9 %. " + ref(14, 15, 17, 18)),
    P("Le mécanisme de la symétrie trompeuse", "sub"),
    P("Un recul de 7,2 % suivi d’une hausse de 10,9 % ne ramène pas au point de départ en sens inverse : il faut un gain plus grand que la perte pour compenser. Ici 137,8 $ × 1,1092 = 152,9 $, à 1,4 % du record. Arithmétique générale."),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les analystes qui relèvent leurs objectifs entretiennent l’élan ; les détenteurs libérés par les déblocages de janvier ont intérêt à un titre fort ; les vendeurs à découvert, à un échec du rebond. Personne n’a été interrogé. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Repère", "Cours", "Source"],
    ["Introduction (18/11)", "83 $", ref(19)],
    ["Clôture du 18/12 (record)", "155,07 $", ref(17)],
    ["Clôture du 21/12", "148,50 $", ref(14, 15)],
    ["Clôture du 22/12 (déduite)", "≈ 137,8 $", ref(14, 18)],
    ["Clôture du 23/12", "152,90 $", ref(14, 15)],
], [110, (FULLW - 16) / 2 - 160, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : lire le rebond", "sub"),
         P("<i>Calcul HUGINN : de 155,07 $ à 152,90 $ l’écart est de 1,4 % ; le titre reste très au-dessus des 83 $ de l’introduction (+84 %). Si la loi sur les puces est signée, les fournisseurs de calcul d’Anthropic feraient face à des licences plus strictes ; si elle est bloquée, l’éventuel soulagement est déjà en partie dans le cours.</i>"),
         P("Trois scénarios pour les prochains jours", "sub"),
         P("<b>A. Plateau</b> : le titre oscille autour de 150 $ en séance écourtée. " + conf("spéculatif")),
         P("<b>B. Nouveau record</b> : au-dessus de 155,07 $ si la loi est freinée. " + conf("spéculatif")),
         P("<b>C. Rechute</b> : la signature de la loi ou une prise de bénéfices reprend la baisse. " + conf("spéculatif")),
         P("<i>À surveiller : clôture du 24/12, volumes, signature, dates de déblocage.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Moins 7 %, puis plus 11 % : ce que dit un titre qui oscille", "title"),
              Spacer(0, 2),
              P("Chiffres connus, arithmétique de l’aller-retour et inconnues, à partir du cas d’Anthropic.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un titre qui perd 11 % puis en regagne 11 % <b>ne mesure pas la valeur d’une entreprise : il mesure la profondeur d’un marché encore jeune, où quelques flux font le prix.</b> "
                       "Objection : la clôture de mardi est déduite. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Deux pistes examinées, toutes deux écartées faute de demande démontrée."),
    opp("Piste 1 : terres rares", "Des valeurs de terres rares auraient bondi mercredi après la prolongation rapportée de la trêve. Mais un cours qui réagit à une annonce n’est pas un modèle d’affaires : le texte de la trêve n’a pas été lu, et la rentabilité d’une capacité hors de Chine reste à prouver. " + ref(1, 4)),
    opp("Piste 2 : notes de service sur l’inflation", "Un outil qui séparerait biens et services dans les contrats indexés des PME serait utile, mais les indices publiés (PCE, IPC) le font déjà gratuitement. Aucun avantage défendable identifié."),
    opp("Pourquoi ne pas forcer", "Le calendrier de Noël et une trêve non lue ne justifient pas de présenter une idée comme solide. HUGINN préfère ne pas inventer une opportunité plutôt que d’en proposer une faible."),
    opp("Prochain test", "Lire le texte de la prolongation de la trêve et la liste des produits concernés ; chercher quels acheteurs européens ou américains signent des contrats de terres rares hors de Chine. Sans acheteur identifié, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : deux pistes écartées", "title"),
              Spacer(0, 2),
              P("Dire qu’aucune idée n’est assez solide vaut mieux qu’en fabriquer une pour remplir une page.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Une annonce de marché <b>n’est pas une demande : tant qu’aucun acheteur n’a signé, une hausse de cours ne dit rien du besoin réel.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Un <b>marché mince</b> est un marché où peu d’ordres sont échangés : l’écart entre prix d’achat et de vente s’élargit et un ordre moyen déplace le cours davantage. La fin décembre en est le cas typique, avec de nombreux investisseurs absents. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("La séance américaine du 24/12 est écourtée et celle du 25/12 est fermée (calendrier général) ; les mouvements de mardi et de mercredi, de −4,6 % puis +4,4 % pour Nvidia et de −7 % puis +10,9 % pour Anthropic, se sont produits dans des volumes de veille de fête. " + ref(1, 14)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un marché mince amplifie les mouvements sans les expliquer : une baisse brutale peut venir de l’absence d’acheteurs plus que d’une mauvaise nouvelle, et un rebond de l’absence de vendeurs. Il ne change pas la valeur d’une entreprise, seulement la fiabilité du prix qui la reflète."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : si un titre ne trouve que 100 000 $ d’acheteurs au prix affiché, un ordre de vente de 500 000 $ pousse le cours vers le bas jusqu’à rencontrer d’autres acheteurs, puis le cours remonte quand ceux-ci reviennent."),
    P("Ce qu’il faut observer", "sub"),
    P("– Les volumes échangés comparés à la moyenne du titre.", "bodyl"),
    P("– L’écart entre prix d’achat et de vente.", "bodyl"),
    P("– Le retour du cours après la reprise des volumes, début janvier.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le marché mince : quand le prix dit plus sur les absents que sur la valeur", "title"),
              Spacer(0, 2),
              P("Pourquoi les séances de fin d’année exagèrent les mouvements.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un prix est <b>le résultat d’un rapport entre ceux qui sont présents, non un jugement de tous</b> : en fin d’année, il faut lire les mouvements comme des indications fragiles, à confirmer à la reprise des volumes. "
                       "Et la baisse de mardi comme le rebond de mercredi relèvent peut-être de la même mécanique.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Le noyau d’inflation monte même quand l’ensemble rassure. " + ref(6, 7), "bodyl"),
    P("– Un titre neuf oscille de façon symétrique et trompeuse. " + ref(14, 18), "bodyl"),
    P("– Washington prolonge une trêve et durcit un contrôle : les deux ne se lisent pas ensemble. " + ref(4, 13), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 24 : séance américaine écourtée ; vendredi 25 : Bourses américaines fermées (calendrier général). Décision du président sur la loi des puces à surveiller. " + ref(13)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Déblocages d’actions d’Anthropic à partir du 5 janvier 2027 selon l’édition n° 029 ; textes d’application du contrôle des exportations ; prochain PCE le 28/01/2027 ; termes de la trêve prolongée. " + ref(6)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un noyau d’inflation qui prolonge sa hausse et pousse la Fed à resserrer encore. " + ref(6, 8) + " " + conf("spéculatif"), "bodyl"),
    P("– Un veto ou une signature qui rouvre la volatilité des puces. " + conf("spéculatif"), "bodyl"),
    P("– Des mouvements de Noël pris pour des tendances. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide ; terres rares à vérifier (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les services comme moteur de l’inflation américaine. " + ref(6, 7), "bodyl"),
    P("– La coexistence de trêve commerciale et de contrôle des exportations. " + ref(4, 13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Calme de fin d’année", "Volumes réduits, pas de décision sur la loi",
     "Indices stables, puces en consolidation"],
    ["B. Choc réglementaire", "Signature de la loi ou publication de décrets",
     "Reprise de la baisse des puces et des valeurs d’IA"],
    ["C. Choc de taux", "Rendement à dix ans durablement au-dessus de 5 %, noyau d’inflation en hausse",
     "Pression sur les valeurs de croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un rebond de veille de Noël, une inflation de fond qui monte et une loi sur les puces en suspens.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le rebond de mercredi relève davantage du soulagement que d’une bonne nouvelle, et <b>la donnée qui compte reste le noyau d’inflation à 3,4 %, qui limite la marge de la Fed bien plus que n’importe quelle loi sur les puces.</b> "
               "La donnée à attendre est la reprise des volumes début janvier. "
               "Objection : un seul mois de PCE ne fait pas une tendance. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "23 December 2026 Market Close & Major Financial Headlines: Stocks Edge Higher as Chipmakers Rebound and Rare Earth Shares Rally", "Econcurrents (Substack)", "23/12/2026",
        "https://econcurrents.substack.com/p/23-december-2026-market-close-and", "secondaire"),
    src(2, "Market Close — Wednesday, December 23, 2026", "News Daily About eQuities", "23/12/2026",
        "https://ndaq.com/market-close-wednesday-december-23-2026/", "secondaire"),
    src(3, "Stocks rise as Anthropic jumps 10.9% and tech leads, QQQ up 1.2%", "Unusual Whales", "23/12/2026 (d’après l’adresse)",
        "https://unusualwhales.com/news/stock-market-close-anthropic-tech-rally-2026-12-23", "secondaire"),
    src(4, "Stock Market Today, December 23, 2026: US and China Agree to Extend Trade Truce", "StockTitan", "23/12/2026",
        "https://www.stocktitan.net/articles/stock-market-today-live-december-23-2026", "secondaire"),
    src(5, "Wall Street Rebounds on Tech Strength... Nvidia Up 4%, Anthropic Up 11%", "SBS News (Corée)", "décembre 2026 (date non lue)",
        "https://news.sbs.co.kr/english/article.do?news_id=N1008907764", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "Personal Income and Outlays, November 2026", "Bureau of Economic Analysis", "23/12/2026 (titre lu dans les résultats, page non ouverte)",
        "https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026", "primaire"),
    src(7, "US PCE Inflation November 2026: 3.8% Headline, 3.4% Core (BEA)", "Compound.ie", "décembre 2026 (date non lue)",
        "https://compound.ie/news/us-pce-inflation-november-2026-core-3-4-bea/", "secondaire"),
    src(8, "Prices Outside Food and Energy Were 3.4% Higher in November Than a Year Earlier", "StockTitan", "décembre 2026 (date non lue)",
        "https://www.stocktitan.net/articles/november-2026-pce-inflation-report", "secondaire"),
    src(9, "Core PCE price index rose 0.2% in November from October", "Quartz", "23/12/2026 (d’après l’adresse)",
        "https://qz.com/core-pce-price-index-november-inflation-122326", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(10, "Trump says US will extend trade truce with China", "Al Jazeera", "10/12/2026 (d’après l’adresse)",
        "https://www.aljazeera.com/news/2026/12/10/trump-says-us-will-extend-trade-truce-with-china", "secondaire"),
    src(11, "Beijing confirms further extension of US-China trade truce", "South China Morning Post", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://scmp.com/economy/global-economy/article/3378449/beijing-confirms-further-extension-us-china-trade-truce", "secondaire"),
    src(12, "China extending trade truce United States", "Philadelphia Inquirer", "17/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.inquirer.com/news/nation-world/china-extending-trade-truce-united-states-20261217.html", "secondaire"),
    src(13, "Futures Edge Higher as Trump Weighs Chip Bill; Oil Falls Before PCE", "StockInvest.us", "23/12/2026 (d’après l’adresse)",
        "https://stockinvest.us/digest/digest-us-premarket-2026-12-23", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(14, "Why Anthropic Stock Surged Today", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/investing/2026/12/23/why-anthropic-stock-surged-today/", "secondaire"),
    src(15, "Stock Market Today, Dec. 23: Anthropic Rises on Bullish Sentiment from Wall Street Analysts", "The Motley Fool", "23/12/2026 (d’après l’adresse)",
        "https://www.fool.com/coverage/stock-market-today/2026/12/23/stock-market-today-dec-23-anthropic-rises-on-bullish-sentiment-from-wall-street-analysts/", "secondaire"),
    src(16, "US Market Trends (December 24): Dow Reclaims 50,000 Mark, Nasdaq Up 1.14%, Anthropic Surges Nearly 11% to Reclaim $2 Tr…", "TechFlow", "24/12/2026 (titre tronqué dans les résultats)",
        "https://www.techflowpost.com/en-US/article/36371/us-stocks-dec-24-dow-reclaims-50000-nasdaq-up-1-14-anthropic-surges-11", "secondaire"),
    src(17, "Daily Financial Forex Market Recap, 21 December 2026", "BabyPips", "21/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-21", "secondaire"),
    src(18, "Anthropic stock ANT falls December 22", "FourWeekMBA", "22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://fourweekmba.com/ai-anthropic-stock-ant-falls-december-22/", "secondaire"),
    src(19, "Anthropic Falls 11.9% Intraday In Nasdaq-100 Debut | Closes At $148.50", "Value Add VC", "21/12/2026 (date non lue)",
        "https://valueaddvc.com/pulse/anthropic-nasdaq-100-debut-drop-148-50-close-below-2-trillion-2026", "secondaire"),
    src(20, "Anthropic Closes at Record $155.07 Before Nasdaq-100 Debut", "FourWeekMBA", "18/12/2026 (date non lue)",
        "https://fourweekmba.com/ai-anthropic-closes-at-record-155-07-before-nasdaq-100-debut/", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 24 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue : la page du BEA est citée d’après son titre et son extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; la clôture d’Anthropic du 22/12 est déduite du gain de 10,92 % ; le texte de la loi, les termes de la prolongation de la trêve, la déclaration de la Fed et la page du BEA n’ont pas été lus ; "
             "le rendement à dix ans, l’or et le bitcoin datent du 21/12, le Brent n’a pas pu être actualisé ; la base de la croissance de 2,3 % n’est pas précisée ; les définitions de la page 9 sont générales. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
