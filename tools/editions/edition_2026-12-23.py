"""HUGINN Daily Brief — édition n° 031, mercredi 23 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-23.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mercredi 23 décembre 2026"
ED = "Édition n° 031"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "031")

HEADLINE = ("Le Congrès verrouille l’export de puces d’IA, Wall Street rompt sa série (S&amp;P 500 −0,42 %) et Anthropic recule pour la deuxième séance")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mercredi, avant l’ouverture européenne : clôtures de Wall Street du mardi 22/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 a perdu 0,42 % mardi, à 7 318,07, et le Nasdaq Composite 1,08 %, après l’adoption par la Chambre (331 voix contre 0) du paquet sur les exportations de puces et la dégradation de Nvidia par S&amp;P Global. "
         "Anthropic avait fini lundi à 148,50 $ (−4,2 %) ; mardi, il aurait encore reculé, sans clôture vérifiée. "
         "Le PCE américain de novembre sort ce mercredi à 14 h 30, heure de Paris."),
    chart=dict(
        title="Variation, séance du mardi 22/12/2026 (%)",
        note=("Clôtures du mardi 22/12 : S&amp;P 500 −0,42 % (7 318,07), Nasdaq Composite −1,08 % (24 745,98), Dow Jones −0,04 % (49 781,23) ; indice des semi-conducteurs −4,57 % selon un relevé, −6,2 % selon un autre. "
              "Chiffres d’extraits de recherche concordants ; aucune page n’a pu être ouverte. Pas de photographie."),
        bars=[("Semi-conducteurs", -4.57, RED), ("Nasdaq", -1.08, RED), ("S&P 500", -0.42, RED), ("Dow Jones", -0.04, RED)],
        xmin=-5, xmax=0, step=1, decimals=2, signed=True),
    big=dict(value="331–0",
             label="Vote de la Chambre, lundi 21/12, sur le paquet de contrôle des exportations de puces d’IA",
             note="Le Sénat l’avait adopté par consentement unanime ; il attend la signature du président."),
    stories=[
        ("Puces : le Congrès a voté",
         "Chambre 331–0, Sénat à l’unanimité ; licences refusées pour les puces les plus puissantes vers la Chine."),
        ("Wall Street rompt sa série",
         "S&amp;P 500 7 318,07 (−0,42 %), Nasdaq −1,08 % ; Nvidia −4 % à −4,6 %, note abaissée à AA−."),
        ("Anthropic : deux séances de baisse",
         "148,50 $ lundi (−4,2 %) ; mardi, −7 % à −9 % en séance selon deux récits. Conflit d’intérêts signalé."),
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
items += item(1, "Chip export : le Congrès a voté", "Géopolitique", "probable",
              "Lundi 21/12, la Chambre a adopté le paquet par 331 voix contre 0 ; le Sénat l’avait adopté par consentement unanime. Il exigerait du département du Commerce de refuser toute licence d’exportation des puces de centres de données les plus puissantes vers la Chine et d’autres pays préoccupants. Signature présidentielle attendue. " + ref(9, 10))
items += item(2, "Wall Street rompt sa série de quatre hausses", "Marchés", "probable",
              "Clôtures du mardi 22/12 : S&amp;P 500 7 318,07 (−0,42 %), Nasdaq Composite 24 745,98 (−1,08 %), Dow 49 781,23 (−0,04 %). Le secteur technologique du S&amp;P 500 perd 2,1 %, la plupart des autres secteurs terminent en hausse. " + ref(1, 2, 3))
items += item(3, "Nvidia : −4 % à −4,6 % et une note abaissée", "Marchés", "probable",
              "S&amp;P Global a ramené la note de long terme de Nvidia de AA à AA−. Selon les relevés, le titre cède 4 % ou 4,6 % et l’indice des semi-conducteurs 4,57 % (un autre relevé : 6,2 %, probablement à un autre moment de la séance). " + ref(2, 5, 11))
items += item(4, "Anthropic : 148,50 $ lundi, plus bas mardi", "Technologie", "probable",
              "Pour son premier jour au Nasdaq-100 (lundi 21/12), le titre a perdu près de 12 % en séance avant de finir à 148,50 $ (−4,2 % ; record 155,07 $ le 18/12). Mardi : −7,2 % selon un récit, près de −9 % en après-midi selon un autre ; aucune clôture vérifiée. <b>Conflit d’intérêts : page 7.</b> " + ref(14, 15, 16))
items += item(5, "PCE de novembre : mercredi 23/12, 14 h 30", "Économie", "probable",
              "Oxford Economics attend un PCE d’ensemble à 3,7 % sur un an (3,8 % en octobre), sans répit pour le sous-jacent. Un marché de prédiction donne 73 % de chances à un sous-jacent mensuel supérieur à 0,1 %. Octobre : 3,3 % sur un an contre 3,2 % attendu. " + ref(6, 7, 8))
items += item(6, "Rendements, pétrole, bitcoin : aucune donnée du 22/12", "Marchés", "spéculatif",
              "Aucun relevé daté de mardi n’a été retrouvé pour le rendement à dix ans, le Brent, l’or ou le bitcoin ; les derniers chiffres sont dans l’édition n° 030 et ne sont pas repris ici comme actuels. " + ref(2))
items += item(7, "Megaspeed et contrebande de puces", "Géopolitique", "spéculatif",
              "Le texte a été porté par l’affaire Megaspeed (client de Nvidia à Singapour soupçonné de contribuer à des envois vers la Chine) ; l’entreprise dit coopérer à une enquête interne. Affirmations rapportées, non établies ici. " + ref(12))
items += item(8, "Le contrôle des exportations : un signal à Pékin", "Géopolitique", "spéculatif",
              "Aucune réaction chinoise datée du 22/12 n’a été retrouvée. Lecture HUGINN : la riposte, si elle vient, passera par les terres rares et les achats, pas par une réponse symétrique. " + ref(9))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Cette édition est arrêtée le mercredi 23/12 à 7 h (Paris) : les indices sont les clôtures du mardi 22/12, les autres valeurs portent leur date. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant le PCE de mercredi", "title"),
              Spacer(0, 2),
              P("Mercredi 23 décembre : le Congrès a tranché sur les puces, Wall Street a payé la facture mardi, et le PCE de novembre arrive à 14 h 30.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&amp;P 500", "7 318,07", "−0,42 %", "Clôture mardi 22/12 " + ref(1, 3)],
    ["Nasdaq Composite", "24 745,98", "−1,08 %", "Clôture mardi 22/12 " + ref(1, 3)],
    ["Dow Jones", "49 781,23", "−0,04 %", "Clôture mardi 22/12 " + ref(1, 3)],
    ["Semi-conducteurs", "—", "−4,57 %", "Un relevé ; un autre : −6,2 % " + ref(1, 5)],
    ["Nvidia", "—", "−4 % à −4,6 %", "Séance du 22/12, relevés divergents " + ref(5, 11)],
    ["Anthropic (ANT)", "148,50 $", "−4,2 %", "Clôture lundi 21/12 " + ref(14, 15)],
    ["Anthropic (ANT)", "—", "−7 % à −9 %", "Mardi, en séance, clôture inconnue " + ref(16)],
    ["Rendement 10 ans, Brent, bitcoin", "—", "—", "Aucune donnée du 22/12 retrouvée"],
], [96, 70, 70, FULLW - 236])

mk_cols = [
    P("Une baisse concentrée sur les puces", "sub"),
    P("Le recul du S&amp;P 500 (−31,09 points) et surtout du Nasdaq (−271,30 points) vient des semi-conducteurs : le secteur technologique du S&amp;P 500 perd 2,1 % pendant que la plupart des autres secteurs progressent, et le Dow, moins exposé, ne bouge presque pas (−0,04 %). La série de quatre hausses du S&amp;P 500 s’arrête. " + ref(1, 2, 3) + " " + conf("probable")),
    P("Deux chocs le même jour pour Nvidia", "sub"),
    P("Le titre subit à la fois le vote du Congrès sur les licences vers la Chine et l’abaissement de sa note par S&amp;P Global, d’AA à AA−. Les relevés donnent −4 % ou −4,6 % ; pour l’indice des semi-conducteurs −4,57 % ou −6,2 %. L’écart tient vraisemblablement à l’heure du relevé : nous donnons les chiffres sans trancher. " + ref(5, 11, 12) + " " + conf("probable")),
    P("Ce qui manque", "sub"),
    P("Pas de chiffre daté du 22/12 pour le rendement à dix ans, le pétrole, l’or ni le bitcoin, ni de clôture vérifiée pour Anthropic mardi. Ces cases restent vides plutôt qu’alimentées par des relevés anciens. " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le vote sur les puces coûte 1,08 % au Nasdaq et met fin à quatre hausses", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : mardi 22 décembre ; prochaine séance américaine mercredi 23 à 15 h 30 (Paris).", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. Les écarts de relevés sont signalés dans le tableau.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une loi adoptée à 331 voix contre 0 <b>n’est pas une surprise politique mais un changement de régime : le risque réglementaire sur les puces cesse d’être une hypothèse de marché et devient une contrainte de calendrier.</b> "
                       "Objection : la séance de veille de Noël amplifie les mouvements et la baisse peut être surjouée. "
                       + conf("probable") + " pour les clôtures ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["23/12", "PCE de novembre, 14 h 30 Paris", "Plusieurs sources " + ref(6, 7)],
    ["23/12", "Séance américaine ordinaire", "Calendrier général"],
    ["24/12", "Séance américaine écourtée", "Calendrier général"],
    ["25/12", "Bourses américaines fermées", "Calendrier général"],
], [40, 150, (FULLW - 16) / 2 - 190])

eco_cols = [
    P("Un sous-jacent à surveiller plus que l’indice d’ensemble", "sub"),
    P("Oxford Economics attend, pour novembre, un PCE d’ensemble à 3,7 % sur un an contre 3,8 % en octobre, mais « aucun répit » pour le sous-jacent ; elle prévient que les biens se calmeraient (mesure des ordinateurs reprise du CPI) alors que les services chaufferaient (tarifs aériens issus de l’indice des prix à la production). Une publication de ce type peut donc afficher un recul d’ensemble qui masque une hausse en services. " + ref(6) + " " + conf("probable")),
    P("Octobre en toile de fond", "sub"),
    P("Un calendrier économique indique un sous-jacent d’octobre à 3,3 % sur un an contre 3,2 % attendu ; un aperçu antérieur citait 3,2 %. Les sources divergent donc sur la base de comparaison. Un marché de prédiction attribue 73 % de probabilité à un sous-jacent mensuel supérieur à 0,1 % : c’est une probabilité de marché, pas une prévision d’analyste. " + ref(7, 8) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de statistique officielle ni de banque centrale n’a été ouverte. Calendrier de Noël : règle générale des places américaines.", "note"),
    P("Le titre de la note d’Oxford évoque un « argument renforcé pour une hausse de janvier » : HUGINN n’a pas lu la note et ne reprend pas ce pari comme un fait. " + ref(6)),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Le PCE de novembre : un recul d’ensemble peut cacher un sous-jacent têtu", "title"),
              Spacer(0, 2),
              P("Publication à 14 h 30 (Paris) ; l’attente tient à la composition, pas au seul niveau.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Quand l’indice d’ensemble recule en raison des biens et que les services accélèrent, <b>le chiffre vedette rassure et la composition inquiète : c’est le sous-jacent mensuel, et sa part en services, qui décidera de la lecture des marchés.</b> "
                       "Objection : les prévisions citées viennent d’aperçus secondaires. "
                       + conf("probable") + " pour le calendrier ; " + conf("spéculatif") + " pour la lecture.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["10/12/2026", "Un vote de la Chambre sur des mesures anti-Chine est annoncé, dans l’affaire Nvidia et Megaspeed", ref(12)],
    ["21/12/2026", "La Chambre adopte le paquet par 331 voix contre 0 ; le Sénat l’avait adopté par consentement unanime", ref(10)],
    ["22/12/2026", "Les valeurs de puces chutent ; Schumer parle d’« un premier pas parmi d’autres »", ref(9, 11)],
    ["À venir", "Signature ou veto du président (non connue)", ref(10)],
], [70, FULLW - 110, 40])

geo_cols = [
    P("Un texte quasi unanime", "sub"),
    P("Le paquet a été voté sans opposition dans les deux chambres : 331–0 à la Chambre le 21/12, consentement unanime au Sénat. Il obligerait le département du Commerce à refuser toute licence d’exportation des puces de centres de données les plus puissantes vers la Chine et d’autres pays préoccupants. Il reste à être signé par le président. La phrase de Schumer, « le premier pas de beaucoup », est rapportée par un titre de presse ; nous n’avons lu ni le texte ni la déclaration. " + ref(9, 10, 11) + " " + conf("probable")),
    P("Ce que cela change pour Nvidia et ses concurrents", "sub"),
    P("Les extraits associent la chute de Nvidia, AMD et ASML au vote ; le marché lit le texte comme un plafond durable sur les ventes vers la Chine, non plus comme un risque de négociation. Une analyse parle d’un secteur des semi-conducteurs en « forte baisse » et de craintes sur l’IA qui « refont surface ». " + ref(9, 12) + " " + conf("probable")),
    P("Pékin, Ukraine, Golfe : rien de daté d’hier", "sub"),
    P("Aucune réaction chinoise datée du 22/12 n’a été retrouvée, ni information sur les pourparlers russo-ukrainiens ou sur le détroit d’Ormuz ; les derniers faits connus restent ceux des éditions précédentes. " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Puces d’IA : le Congrès ferme la porte, sans une seule voix contre", "title"),
              Spacer(0, 2),
              P("Quand deux chambres votent sans opposition, la question n’est plus « si » mais « comment la Chine répond ».", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte. Les accusations visant Megaspeed sont des affirmations rapportées, non établies ici.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé lundi ?",
            "Pour son premier jour au Nasdaq-100, Anthropic (ANT) a perdu jusqu’à près de 12 % en séance avant de finir à 148,50 $, soit −4,2 % par rapport au record de clôture de 155,07 $ du 18/12, qui valorisait la société à environ 2 070 Md$. " + ref(14, 15, 17) + " " + conf("probable"))
tech1 += qa("2. Et mardi ?",
            "Un récit parle d’un nouveau recul de 7,2 %, soit 11 % sur deux séances ; un autre, citant Bloomberg, de près de 9 % en après-midi, soit 13 % sur deux jours. Ce sont des chiffres de séance, pas des clôtures. " + ref(16, 18) + " " + conf("spéculatif"))
tech1 += qa("3. Pourquoi l’indice n’a-t-il pas aidé ?",
            "Les analystes avaient prévenu qu’une entrée dans un indice n’assure pas la hausse : SpaceX avait reculé d’environ 7 % le jour de son entrée au Nasdaq-100 en juillet. Les achats de fonds indiciels étaient connus d’avance, donc déjà anticipés. " + ref(13, 17) + " " + conf("probable"))
tech1 += qa("4. Un mot de contexte",
            "Le titre reste, selon une source, en hausse d’environ 66 % depuis l’introduction du 18/11 (83 $ le prix d’introduction). Le contexte sectoriel du jour, avec la chute des puces, pèse aussi sur les valeurs d’IA : le lien n’est pas démontré pour Anthropic. " + ref(14) + " " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "La clôture de mardi et de mercredi, le volume, les déblocages d’actions annoncés dans l’édition n° 029 (5/01), et la signature de la loi sur les puces, qui touche aussi les fournisseurs de calcul d’Anthropic.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Anthropic : deux séances de baisse après l’entrée au Nasdaq-100", "title"), Spacer(0, 2),
              P("148,50 $ lundi, plus bas mardi en séance ; la clôture du 22/12 reste à vérifier.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("L’indice a fait ce qu’il fait : <b>acheter à la clôture un titre que tout le monde savait acheté. Le vrai signal de la semaine n’est pas la baisse d’Anthropic mais ce qu’elle dit de l’appétit pour l’IA quand la réglementation s’en mêle.</b> "
                       "Objection : deux séances ne font pas une tendance. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour le chiffre de lundi.")),
])

deep = [
    P("Mention méthodologique et conflit d’intérêts", "sub"),
    P("<b>Conflit d’intérêts à signaler :</b> HUGINN est rédigé avec des outils numériques d’aide à la recherche et à la rédaction, dont l’un, Claude, est développé par Anthropic, société dont l’action fait l’objet de cette page. HUGINN ne détient aucun titre Anthropic à notre connaissance, ne formule aucune recommandation, et s’est limité à rapporter des faits sourcés et des mécanismes généraux. Le lecteur est invité à pondérer en conséquence."),
    P("Ce que l’on sait", "sub"),
    P("Entrée au Nasdaq-100 le 21/12 ; record de clôture à 155,07 $ le 18/12 ; clôture à 148,50 $ le 21/12 (−4,2 %) après un creux d’environ −12 % en séance ; recul supplémentaire mardi selon deux récits, sans clôture. " + ref(14, 15, 16, 17)),
    P("Le mécanisme du « jour J »", "sub"),
    P("Un fonds indiciel achète le titre à la clôture du jour d’entrée, quelle que soit la valorisation. Ceux qui l’ont anticipé en amont ont intérêt à vendre à ce moment, quand la demande forcée est maximale : le cours peut alors fléchir précisément ce jour-là, puis se normaliser. Mécanisme général, non tiré d’une source du jour. " + conf("spéculatif")),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un récit de « déception » nourrit la thèse de la vente sur la nouvelle ; les détenteurs libérés par les déblocages ont intérêt à un titre fort ; les fonds indiciels n’ont aucun choix. Personne n’a été interrogé. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
]
deep_tbl = table([
    ["Repère", "Valeur", "Source"],
    ["Introduction (18/11)", "83 $", ref(14)],
    ["Clôture du 18/12 (record)", "155,07 $", ref(17)],
    ["Clôture du 21/12", "148,50 $", ref(14, 15)],
    ["Mardi 22/12 (séance)", "−7 % à −9 %", ref(16, 18)],
], [96, (FULLW - 16) / 2 - 146, 50])
deep2 = [deep_tbl,
         P("Chiffres tirés d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : lire l’écart", "sub"),
         P("<i>Calcul HUGINN : de 155,07 $ à 148,50 $, la baisse est de 4,2 % ; si le recul de mardi atteignait 7,2 %, le cours serait voisin de 137,8 $ (calcul à partir d’un chiffre de séance, non d’une clôture). Dans les deux cas, le titre resterait nettement au-dessus du prix d’introduction de 83 $. Une baisse de ce type mesure moins la valeur de l’entreprise que la profondeur du marché le jour où les ordres mécaniques se déversent.</i>"),
         P("Trois scénarios pour les prochains jours", "sub"),
         P("<b>A. Digestion</b> : le titre se stabilise après la séance d’indexation. " + conf("spéculatif")),
         P("<b>B. Correction</b> : le recul se prolonge tant que l’offre (déblocages à venir) l’emporte. " + conf("spéculatif")),
         P("<b>C. Rebond</b> : les volumes réduits de Noël favorisent un retour vers le record. " + conf("spéculatif")),
         P("<i>À surveiller : clôtures du 22 et du 23/12, volumes, dates de déblocage.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Quand l’achat connu d’avance se retourne contre le titre", "title"),
              Spacer(0, 2),
              P("Mécanisme de l’entrée dans un indice, chiffres connus et inconnues, à partir du cas d’Anthropic.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un flux d’achat connu d’avance <b>ne soutient pas le cours : il offre une liquidité à ceux qui veulent sortir, et son effet se mesure sur plusieurs séances, pas sur une.</b> "
                       "Objection : nous n’avons pas la clôture de mardi. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Hypothèse à tester, pas une opportunité acquise :</b> un service de traçabilité et de conformité pour revendeurs, hébergeurs et exportateurs d’accélérateurs d’IA, confrontés à un régime de licences durci."),
    opp("Le besoin", "Le texte voté exige des refus de licence et l’affaire Megaspeed illustre le risque de détournement vers un client final non prévu. Il en découle un besoin de documenter la chaîne : numéro de série, lieu d’installation, client final. " + ref(9, 10, 12)),
    opp("Le client", "Distributeurs, intégrateurs, fournisseurs de calcul en nuage de taille moyenne, hors grands groupes qui internalisent la conformité. Taille du marché non chiffrée."),
    opp("Concurrence", "Cabinets de conformité commerciale, éditeurs de logiciels de gestion des exportations et fabricants eux-mêmes ; aucune comparaison de tarifs n’a été faite. L’avantage ne pourrait venir que d’une spécialisation étroite sur les accélérateurs."),
    opp("Risque", "Le texte n’est pas encore signé et ses décrets d’application sont inconnus ; un service qui atteste de la conformité engage une responsabilité juridique. Risque élevé. " + conf("spéculatif")),
    opp("Prochain test", "Interroger dix distributeurs ou hébergeurs pour savoir s’ils paieraient pour un audit de chaîne ; moins de trois réponses positives, abandonner. Et lire le texte final avant tout développement."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Conformité des puces d’IA : un besoin plausible, une demande à prouver", "title"),
              Spacer(0, 2),
              P("Un durcissement réglementaire crée des tâches nouvelles ; reste à savoir qui paiera pour les faire.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Le besoin découle d’une loi, <b>mais une loi crée de la demande pour ceux qui la subissent, pas automatiquement pour un tiers : sans disposition à payer démontrée, c’est une hypothèse.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Une <b>notation de crédit</b> est l’opinion d’une agence sur la capacité d’un émetteur à rembourser sa dette. Les échelles de S&amp;P Global vont de AAA à D ; « AA− » est le troisième barreau de la catégorie AA, sous AA+ et AA. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("S&amp;P Global a abaissé la note de long terme de Nvidia d’un cran, de AA à AA−. " + ref(5, 12)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un cran est mineur : AA− reste une signature de très grande qualité. L’effet porte sur le coût d’emprunt, le plus souvent de quelques points de base, et sur les règles internes de certains investisseurs. Il ne dit rien du résultat net ni de la demande, et c’est le motif de l’agence qui compte : ici, le lien avec le vote sur les exportations n’est pas établi par les extraits."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : sur un emprunt de 10 Md$, un écart de 0,10 point de pourcentage représente 10 M$ d’intérêts annuels. Si la société paie déjà un taux faible, l’impact reste marginal."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le motif invoqué par l’agence et la perspective associée.", "bodyl"),
    P("– Les écarts de rendement des obligations de l’émetteur.", "bodyl"),
    P("– Les décisions des autres agences.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("La notation de crédit : ce que vaut un cran en moins", "title"),
              Spacer(0, 2),
              P("Pourquoi une dégradation de AA à AA− est un signal, pas un verdict.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Une note est <b>une opinion datée sur la solvabilité, non un jugement sur la qualité d’une activité</b> : un cran en moins ne dit pas si une entreprise est menacée, seulement si son profil de risque s’est déplacé. "
                       "Et le marché réagit souvent avant l’agence.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un vote sans opposition change un risque d’hypothèse en contrainte. " + ref(10), "bodyl"),
    P("– Un événement d’indice connu d’avance n’offre pas de soutien au cours. " + ref(14, 17), "bodyl"),
    P("– Un indice d’ensemble qui recule peut cacher un sous-jacent têtu. " + ref(6), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mercredi 23 : PCE de novembre à 14 h 30 (Paris) ; jeudi 24 : séance écourtée ; vendredi 25 : Bourses américaines fermées (calendrier général). Signature de la loi sur les puces à surveiller. " + ref(6, 7, 10)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Déblocages d’actions d’Anthropic à partir du 5 janvier 2027 selon l’édition n° 029 ; textes d’application du contrôle des exportations ; réaction chinoise : aucune date connue."),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une riposte chinoise sur les terres rares ou les achats. " + conf("spéculatif"), "bodyl"),
    P("– Un PCE sous-jacent plus fort que prévu, avec services en accélération. " + ref(6) + " " + conf("spéculatif"), "bodyl"),
    P("– Une séance de Noël sans liquidité qui amplifie les mouvements. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Conformité des chaînes d’approvisionnement en puces, à tester (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le contrôle des exportations comme politique durable, non négociable. " + ref(9, 10), "bodyl"),
    P("– Les notations et les écarts de rendement des grands émetteurs d’IA. " + ref(5), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Rebond de fin d’année", "PCE conforme, volumes réduits avant Noël",
     "Indices en reprise, puces en partie récupérées"],
    ["B. Prolongation de la baisse", "Prolongation du recul des puces et d’Anthropic",
     "Pression sur les valeurs d’IA récentes"],
    ["C. Choc extérieur", "PCE élevé, riposte chinoise, incident dans le Golfe",
     "Taux longs ou pétrole en hausse, pression sur la croissance"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un texte voté à l’unanimité, une séance de repli et un indicateur d’inflation attendu à 14 h 30.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la loi sur les puces fixe un plafond politique que les marchés viennent seulement d’intégrer, et <b>la semaine testera moins la demande d’IA que la rapidité avec laquelle les entreprises s’adaptent à un accès fermé au marché chinois.</b> "
               "La donnée à attendre est le PCE du 23 décembre. "
               "Objection : la signature présidentielle n’est pas acquise. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "S&P 500 falls 0.42% to 7,318.07 as semiconductor index drops 4.57%", "CEO Economy", "22/12/2026 (d’après l’adresse)",
        "https://ceoeconomy.com/article/nyse-market-close-2026-12-22", "secondaire"),
    src(2, "Wall Street Falls as Tech Stocks and Nvidia Slide", "Eurasia Business News", "23/12/2026 (d’après l’adresse)",
        "https://eurasiabusinessnews.com/2026/12/23/stock-market-today-december-22-2026-chip-export-curbs-and-nvidia-downgrade-end-wall-streets-winning-streak/", "secondaire"),
    src(3, "Stock Market: Nasdaq falls 1.08% after chip export vote", "Journal Arta", "23/12/2026 (d’après l’adresse)",
        "https://journalarta.com/en/2026/12/23/stock-market-today-nasdaq-and-sp-500-fall-after-congress-backs-chip-export-curbs/", "secondaire"),
    src(4, "How major US stock indexes fared Tuesday 12/22/2026", "Yahoo Finance", "22/12/2026",
        "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-212427266.html", "secondaire"),
    src(5, "Semiconductor Export Control Bill Passes, Nvidia Credit Rating Downgraded; New York Stocks Turn Lower After Five Sessions", "BigGo Finance", "décembre 2026 (date non lue)",
        "https://finance.biggo.com/news/6ec0c6e3-0804-42ee-962b-8e5b309eb41a", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(6, "US PCE nowcast: broad inflation pressures strengthen case for January rate hike", "Oxford Economics", "16/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.oxfordeconomics.com/resource/us-pce-nowcast-broad-inflation-pressures-strengthen-case-for-january-rate-hike/", "secondaire", reconstructed=False),
    src(7, "US Core PCE Price Index 23 December 2026", "Forex Fundamentals", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://forexfundamentals.com/economic-calendar/us-core-pce/2026-12-23", "secondaire"),
    src(8, "How much will core PCE increase in November? Odds & Predictions 2026", "Kalshi", "décembre 2026 (date non lue)",
        "https://kalshi.com/markets/kxpcecore/us-core-pce-inflation/kxpcecore-26nov", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(9, "Chip stocks fall after House passes bill tightening AI export controls", "CNBC", "22/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/22/asml-us-export-chip-rules-match-act-china.html", "secondaire"),
    src(10, "The House Passed AI Export Control Bills. Chipmaker Stocks are Falling.", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/technology/ai/articles/house-passed-ai-export-control-162422186.html", "secondaire"),
    src(11, "Nvidia Falls 4% as Congress Passes Chip Export Curbs: Schumer Warns of “The First Step of Many”", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/markets/stocks/articles/nvidia-falls-4-congress-passes-184033257.html", "secondaire"),
    src(12, "New chip export-control legislation tanks Nvidia, AMD and others as semiconductor index posts steep drop and AI trade fears resurface", "Moneywise", "décembre 2026 (date non lue)",
        "https://moneywise.com/investing/stocks/chip-export-legislation-ai-stocks-semiconductor-decline", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(13, "Anthropic is joining the Nasdaq-100. What it means for index fund investors", "CNBC", "21/12/2026 (d’après l’adresse)",
        "https://www.cnbc.com/2026/12/21/anthropic-nasdaq-100-index-funds.html", "secondaire"),
    src(14, "Anthropic Rebounds From Nearly 12% Slide to Close Down 4.2% in Volatile Nasdaq 100 Debut", "Latin Times", "21/12/2026 (date non lue)",
        "https://www.latintimes.com/anthropic-stock-drops-after-nasdaq-100-debut-603221", "secondaire"),
    src(15, "Anthropic Stock $148.50: Day Two After a 4% Nasdaq-100 Drop", "FinanceFeeds", "22/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://financefeeds.com/anthropic-ant-stock-148-tuesday-day-two-after-4-percent-nasdaq-100-debut-drop-bull-175-bear-137/", "secondaire"),
    src(16, "Anthropic stock slides after Nasdaq 100 debut as OpenAI and Google roll out new safety guardrails", "Fox News (direct)", "22/12/2026 (d’après l’adresse)",
        "https://www.foxnews.com/live-news/ai-news-anthropic-claude-models-safety-12-22-26", "secondaire"),
    src(17, "Anthropic Closes at Record $155.07 Before Nasdaq-100 Debut", "FourWeekMBA", "18/12/2026 (date non lue)",
        "https://fourweekmba.com/ai-anthropic-closes-at-record-155-07-before-nasdaq-100-debut/", "secondaire"),
    src(18, "Anthropic stock drops 11% after joining Nasdaq-100", "Tech in Asia", "22/12/2026 (date non lue)",
        "https://www.techinasia.com/news/anthropic-stock-drops-11-joining-nasdaq100", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 23 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; la clôture d’Anthropic du 22/12, le texte de loi, la déclaration de S&amp;P Global, les statistiques officielles et les communiqués de banques centrales n’ont pas été lus ; "
             "les variations de Nvidia (−4 % ou −4,6 %) et de l’indice des semi-conducteurs (−4,57 % ou −6,2 %) divergent selon les sources ; "
             "le recul d’Anthropic de mardi vient de deux récits de séance (−7,2 % ; près de −9 %) ; rendement à dix ans, Brent, or, bitcoin, Ukraine et Golfe n’ont pas pu être actualisés ; la définition de la page 9 est générale. Transparence et conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
