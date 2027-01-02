"""HUGINN Daily Brief — édition n° 041, samedi 2 janvier 2027."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2027-01-02.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 2 janvier 2027"
ED = "Édition n° 041"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "041")


HEADLINE = ("Les États-Unis et Israël frappent de nouveau l’Iran, marchés fermés : le pétrole rouvre dimanche soir sur un risque de guerre")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Samedi 02/01, 7 h à Paris : marchés fermés ; dernières clôtures = jeudi 31/12/2026 (vendredi 01/01 férié aux États-Unis)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Les frappes lancées dans la soirée du 1er janvier visent des chefs militaires et des sites de missiles en Iran ; les Gardiens de la révolution répliquent par des tirs de missiles et de drones. "
         "Le Brent avait déjà gagné 7,1 % le 31/12, à 90,33 $, et les marchés pétroliers rouvrent dimanche 3/01 à 18 h (heure de New York). "
         "Le 1er janvier entrent aussi en vigueur une taxe de 15 % sur le cuivre raffiné et la loi sur les puces d’IA."),
    chart=dict(
        title="Dernière séance de 2026 (31/12) : variation sur la journée (%)",
        note=("Clôtures du jeudi 31/12/2026 rapportées par la presse (niveaux arrondis par les sources) ; "
              "marchés fermés depuis. Pas de photographie."),
        bars=[("Brent (règlement)", 7.1, RED), ("WTI (règlement)", 5.9, RED), ("Dow Jones", -0.88, INK), ("S&amp;P 500", -0.90, INK), ("Nasdaq Comp.", -0.96, INK)],
        xmin=-2.0, xmax=8.0, step=2.0, decimals=2, signed=True),
    big=dict(value="90,33 $",
         label="Brent : règlement du jeudi 31/12/2026, avant les frappes du 1er janvier",
         note="Les contrats perpétuels, ouverts en continu, auraient gagné plus de 5 % vendredi soir ; aucun prix officiel avant dimanche."),
    stories=[
        ("Iran : nouvelle offensive",
         "Frappes américano-israéliennes le 01/01 ; riposte des Gardiens de la révolution."),
        ("Cuivre : 15 % de taxe",
         "Droit sur le cuivre raffiné américain depuis le 01/01, 30 % en 2028."),
        ("Puces d’IA : loi effective",
         "Licences et suivi des puces avancées ; niveaux de puces encore discutés."),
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
items += item(1, "Iran : les frappes reprennent", "Géopolitique", "probable",
              "Dans la soirée du 1er janvier, les États-Unis et Israël ont lancé une nouvelle offensive, après plusieurs mois d’accalmie d’un conflit vieux d’environ dix mois. Israël cite des chefs militaires, des sites de missiles et des défenses aériennes au centre et à l’ouest de l’Iran ; les Gardiens de la révolution répliquent par des missiles et des drones. " + ref(14, 15, 16))
items += item(2, "Pétrole : rouverture dimanche", "Marchés", "probable",
              "Le Brent a réglé à 90,33 $ (+7,1 %) le 31/12 et le WTI à 80,87 $ (+5,9 %), avant l’attaque. Les contrats perpétuels, négociés en continu, ont encore gagné plus de 5 % (Brent) et plus de 7,5 % (WTI) vendredi soir ; les marchés officiels rouvrent dimanche 3/01 à 18 h à New York. " + ref(1, 19, 20, 21))
items += item(3, "Wall Street : quatre baisses d’affilée", "Marchés", "probable",
              "Le 31/12 : S&amp;P 500 7 265,61 (−0,90 %), Dow Jones 49 520,78 (−0,88 %), Nasdaq Composite −0,96 %. Les Bourses américaines rouvrent lundi 4/01. " + ref(1, 5))
items += item(4, "Taux : dix ans à 5,2 %", "Économie", "probable",
              "Le dix ans termine 2026 à environ 5,21 % (5,20 % selon une source), premier solde annuel au-dessus de 5 % depuis 2001 ; le deux ans gagne 15 points de base, vers 4,98 %. Selon les minutes de la Fed, presque tous les décideurs jugent d’autres hausses justifiées en 2027. " + ref(1, 2, 3))
items += item(5, "Cuivre : 15 % de taxe américaine", "Économie", "confirmé",
              "Une proclamation signée le 30/12 taxe le cuivre raffiné importé à 15 % depuis le 1er janvier, puis 30 % le 1er janvier 2028. Les importations concernées ont atteint 16,64 Md$ en 2025, dont 8,91 Md$ du Chili. Le cuivre américain a gagné jusqu’à 19 % jeudi avant de revenir vers +10 %. " + ref(10, 11, 12))
items += item(6, "Chine : l’industrie sous le seuil de 50", "Économie", "confirmé",
              "L’indice PMI manufacturier officiel s’établit à 49,5 en décembre (49,4 en novembre), troisième mois sous 50 ; les commandes sont à 49,3 et la production à 51,2. " + ref(7, 8, 9))
items += item(7, "Puces d’IA : la loi s’applique", "Technologie", "probable",
              "L’Export Controls Modernization Act entre en vigueur le 1er janvier sans signature de Donald Trump : licences pour les puces avancées vers des acheteurs liés à la Chine, suivi des exportations, amendes jusqu’à 1,2 M$ par infraction. Les sources divergent sur les puces visées. " + ref(25, 26, 27))
items += item(8, "Cuba : médiations offertes", "Géopolitique", "probable",
              "Après la frappe du 28/12, le Mexique et la CARICOM proposent une médiation ; la présidente mexicaine dit n’avoir reçu aucune demande formelle. Donald Trump promet « un Cuba libre ». " + ref(22, 23, 24))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction ; l’éditeur de ces outils pouvant être cité dans l’actualité technologique (Anthropic), ce conflit d’intérêts potentiel est signalé. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des titres et extraits de moteur de recherche, sauf mention. "
          "Édition arrêtée le samedi 02/01 à 7 h (Paris) : <b>marchés fermés ; les chiffres sont ceux de la clôture du 31/12.</b> L’offensive en Iran est en cours : ses détails évoluent. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour le premier week-end de 2027", "title"),
              Spacer(0, 2),
              P("Samedi 2 janvier : la guerre reprend avant que les marchés puissent réagir.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "49 520,78", "−0,88 % (jour)", "Clôture jeudi 31/12 " + ref(1)],
    ["S&amp;P 500", "7 265,61", "−0,90 % (jour) · +6,1 % (2026)", "Clôture jeudi 31/12 " + ref(1, 5)],
    ["Nasdaq Composite", "n. c.", "−0,96 % (jour)", "Clôture jeudi 31/12 " + ref(1)],
    ["Rendement 10 ans (É.-U.)", "≈ 5,21 %", "premier solde annuel &gt; 5 % depuis 2001", "Fin d’année 2026 " + ref(1, 2)],
    ["Rendement 2 ans (É.-U.)", "≈ 4,98 %", "+15 pb (jour)", "Fin d’année 2026 " + ref(2)],
    ["Brent (mars)", "90,33 $", "+7,13 % (jour)", "Règlement jeudi 31/12 " + ref(20)],
    ["WTI", "80,87 $", "+5,9 % (jour)", "Règlement jeudi 31/12 " + ref(20)],
    ["Brent, contrat perpétuel", "n. c.", "&gt; +5 % (vendredi soir)", "Hors séance officielle " + ref(19, 20)],
], [96, 56, 130, FULLW - 282])

mk_cols = [
    P("Une clôture d’année sur quatre séances de baisse", "sub"),
    P("Le S&amp;P 500 a reculé de 0,90 % le 31/12, quatrième baisse consécutive, et garde +6,1 % sur 2026. Les comptes rendus associent la chute à la hausse du pétrole sur les informations relatives à l’Iran et à des rendements obligataires élevés. Ces séances précèdent l’offensive du 1er janvier : <b>aucun marché officiel n’a donc encore réagi</b>. " + ref(1, 5) + " " + conf("probable")),
    P("Ce que l’on peut lire en attendant", "sub"),
    P("Seuls les contrats perpétuels, qui se négocient 24 heures sur 24, ont bougé : le Brent de plus de 5 %, le WTI de plus de 7,5 % vendredi soir. Leur prix ne garantit pas l’ouverture de dimanche, car ces marchés sont plus minces. Des sites de courtage proposent des objectifs à 94,80 $ (Brent) et 86,11 $ (WTI) : ce sont des scénarios de courtiers, non des prévisions. " + ref(6, 19, 20) + " " + conf("probable")),
    P("Le détroit d’Ormuz, point sensible", "sub"),
    P("Environ un cinquième du pétrole et du gaz naturel liquéfié du monde transite par Ormuz ; des informations non vérifiées évoquent des mines et un pétrolier touché au large de Khasab. " + ref(19, 20) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Marchés fermés, guerre rouverte : le pétrole décidera de la première séance de 2027", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 31 décembre. Rouverture du pétrole dimanche 3/01 à 18 h (New York), des actions lundi 4/01.", "dek"),
              Spacer(0, 5), mk_table,
              P("Données de presse et d’agrégateurs ; aucun prix n’a été vérifié sur une source primaire. n. c. : non communiqué dans les extraits lus ; pb : points de base.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le pétrole avait monté de 7 % <b>avant</b> l’attaque : la première séance de 2027 dira si le marché avait tout anticipé ou seulement une partie. "
                       "Objection : un marché de contrats perpétuels peu profond exagère souvent les mouvements du week-end. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["03/01 · 18 h", "Rouverture du pétrole (New York)", "Calendrier " + ref(20)],
    ["04/01", "Reprise des Bourses américaines", "Calendrier " + ref(1)],
    ["01/01/2028", "Taxe sur le cuivre raffiné portée à 30 %", "Texte " + ref(11)],
], [60, 108, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Cuivre : la taxe sur le métal raffiné", "sub"),
    P("La proclamation du 30/12 applique 15 % aux cathodes, fils, billettes et alliages de cuivre raffiné depuis le 1er janvier, puis 30 % en 2028 ; la mesure étend les droits de 50 % instaurés en 2025 sur les demi-produits, qui épargnaient le métal raffiné. Le Chili fournit plus de la moitié des importations concernées (8,91 Md$ sur 16,64 Md$ en 2025, soit environ 54 %, calcul HUGINN). Le cuivre américain a bondi jusqu’à 19 % jeudi avant de ramener le gain vers 10 %. Le texte prévoit une possible pause pour les pays qui concluraient un accord d’ici 2028. " + ref(10, 11, 12, 13) + " " + conf("confirmé")),
    P("Chine : demande faible, production soutenue", "sub"),
    P("L’indice PMI manufacturier officiel monte à 49,5 en décembre, attendu par les analystes ; les grandes entreprises passent à 50,8 et la haute technologie à 50,4, tandis que les commandes reculent à 49,3 : le Bureau national des statistiques juge la demande « insuffisante ». L’indice hors industrie revient à 50,0 et le composite à 50,4 ; moyenne annuelle de l’industrie 49,7. " + ref(7, 8, 9) + " " + conf("confirmé")),
    P("Taux : pas de répit", "sub"),
    P("Le dix ans américain finit l’année à 5,2 % et les minutes de la Fed évoquent d’autres hausses en 2027, au nom d’une inflation persistante et d’une croissance résistante. Rapport des minutes de la veille, non rouvert ce jour. " + ref(1, 3, 4) + " " + conf("probable")),
    cal,
    P("Dates tirées d’extraits et de la proclamation.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Le cuivre devient un enjeu de douane, la Chine reste sous le seuil de 50", "title"),
              Spacer(0, 2),
              P("Protectionnisme sur les métaux, demande chinoise molle et taux longs à 5 % : l’année s’ouvre sur un coût d’approvisionnement plus lourd.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("En taxant le métal raffiné, Washington <b>parie que le renchérissement du cuivre sera absorbé par les consommateurs américains plutôt que par le Chili.</b> "
                       "Objection : l’effet dépend des stocks et d’éventuels accords de pause ; le bond de 19 % est un pic de séance, non un prix stabilisé. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("confirmé") + " pour le contenu de la proclamation.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["28/12/2026", "Frappe américaine sur La Havane ; réunion d’urgence à l’ONU le 29/12", ref(24)],
    ["31/12/2026", "Brent +7,1 % sur des informations de réunion militaire à Mar-a-Lago", ref(20)],
    ["01/01/2027", "Lancement de l’offensive américano-israélienne (« missiles, air, drones »)", ref(14, 15, 16)],
    ["02/01/2027", "Riposte des Gardiens de la révolution ; tirs revendiqués vers Israël", ref(14, 17)],
    ["02/01/2027", "Bilan annoncé par l’agence Fars à Mashhad : 2 morts, 20 blessés", ref(14)],
], [70, FULLW - 116, 46])

geo_cols = [
    P("Iran : ce qui est établi, ce qui ne l’est pas", "sub"),
    P("Donald Trump a annoncé une attaque « par missiles, air et drones », citant le développement d’armes chimiques et des projets d’attentats. Israël nomme l’opération « True Alliance » et dit avoir visé des chefs militaires, des sites de missiles et des défenses aériennes. Des reportages de Fox News et d’Axios, cités par Al Jazeera et fondés sur des sources anonymes, affirment qu’Israël a tenté de tuer le guide suprême Mojtaba Khamenei à Mashhad ; Trump évalue à « 50-50, peut-être 70-30 » la probabilité que lui et le chef des Gardiens soient morts. <b>Ces affirmations ne sont pas vérifiées.</b> Les Gardiens disent riposter, Al Jazeera mentionne des tirs contre l’Arabie saoudite, les Émirats, le Qatar, le Koweït et la Jordanie ; les sources divergent sur les détails. " + ref(14, 15, 16, 17, 18) + " " + conf("probable")),
    P("Contexte politique américain", "sub"),
    P("NPR rappelle que la guerre a été impopulaire lors des élections de mi-mandat ; des élus démocrates annoncent leur opposition. SBS relie la reprise à des mois de blocage sur Ormuz et le nucléaire. " + ref(15, 17) + " " + conf("probable")),
    P("Cuba en toile de fond", "sub"),
    P("Le Mexique et la CARICOM proposent de médier, mais aucune demande formelle n’a été reçue ; Trump répond « un Cuba libre ». " + ref(22, 23) + " " + conf("probable")),
    P("<i>Lecture HUGINN : l’offensive arrive au moment où le Congrès change de majorité et où les pourparlers sont bloqués ; elle donne à Washington et à Israël l’initiative, mais expose les installations énergétiques du Golfe, que Trump a lui-même mises en garde contre toute attaque.</i> " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Iran : l’offensive est lancée, ses conséquences restent à établir", "title"),
              Spacer(0, 2),
              P("Un week-end sans marché pour dire ce que vaut le risque.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits et de comptes rendus en direct ; les pages des journaux n’ont pas été ouvertes. Bilans non vérifiés.", "note")]),
])

tech1 = []
tech1 += qa("1. Que change la loi ?",
            "L’Export Controls Modernization Act of 2026 (S. 6088), adopté à l’unanimité, s’applique à partir du 1er janvier 2027 car Donald Trump n’a ni signé ni opposé de veto. Elle exige des licences pour des puces avancées vendues à des acheteurs liés à la Chine et porte les amendes civiles à 1,2 M$ par infraction. " + ref(25, 26, 27) + " " + conf("probable"))
tech1 += qa("2. Quelles puces ?",
            "Les sources divergent : l’une range Blackwell dans le niveau interdit, une autre classe le H200 comme « couvert », une troisième dit que le H200 et le MI325X d’AMD ne sont pas interdits. Le texte n’a pas été relu aujourd’hui. " + ref(26, 27, 28) + " " + conf("spéculatif"))
tech1 += qa("3. Quel effet pour Nvidia ?",
            "Selon ces comptes rendus, Nvidia écrit dans son rapport annuel que l’éventualité de contrôles plus stricts a déjà pesé sur la demande ; ses prévisions excluent déjà le calcul pour centres de données en Chine. " + ref(25, 26) + " " + conf("probable"))
tech1 += qa("4. Qui profite d’un texte sans signature ?",
            "Un président qui n’appose pas sa signature garde ses distances avec une mesure qu’il critique, sans l’empêcher. C’est une lecture de HUGINN, non un fait établi. " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "Les règles d’application du département du Commerce, la réaction de Pékin et les licences accordées à des filiales hors de Chine.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Puces d’IA : la loi est applicable, les détails restent flous", "title"), Spacer(0, 2),
              P("Le contrôle à l’exportation entre en vigueur ; le périmètre exact des puces dépend de la source consultée.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un texte voté sans opposition <b>montre que le contrôle des puces est devenu un sujet de sécurité, où le Congrès agit même quand le président garde ses distances.</b> "
                       "Objection : les sources sont secondaires et divergent sur les puces visées. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Ce que l’on sait", "sub"),
    P("Selon Crunchbase, les start-up ont levé bien plus de 800 Md$ en 2026 (mesure au 28/12), un record ; les catégories d’IA en ont capté plus de 600 Md$, plus du double du sommet de 2025. Le tour de 122 Md$ d’OpenAI, en mars, est le plus gros investissement jamais réalisé dans une start-up. Au troisième trimestre, 27 entreprises ont levé 1 Md$ ou plus, et 429 tours de 100 M$ ou plus ont concerné des sociétés du stade amorçage à la série B (221 en 2025). Les entreprises cotées ont dépensé un record de 224 Md$ pour racheter des start-up financées par le capital-risque (+87 %). " + ref(29, 30, 31, 32)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un fonds de capital-risque a intérêt à présenter l’année comme un record durable ; les fondateurs, à signaler que l’IA concentre l’argent ; les acquéreurs cotés, à justifier leurs prix par la rareté. <i>Lecture HUGINN, non vérifiée.</i> " + conf("spéculatif")),
    P("Contradiction à signaler", "sub"),
    P("Un compte rendu du troisième trimestre rapporte que la part de l’IA dans le capital-risque est tombée à 64 %, alors que le total annuel donne plus de 75 % (plus de 600 Md$ sur plus de 800 Md$, calcul HUGINN). Les périodes et les périmètres diffèrent, mais les deux chiffres ne peuvent être comparés sans précaution. " + ref(29, 33) + " " + conf("probable")),
]
deep_tbl = table([
    ["Indicateur 2026", "Valeur rapportée", "Incertitude"],
    ["Fonds levés (monde)", "&gt; 800 Md$", "Plancher, au 28/12"],
    ["Dont IA", "&gt; 600 Md$", "Périmètre variable"],
    ["Tour OpenAI (mars)", "122 Md$", "Record unique"],
    ["Rachats par cotées", "224 Md$ (+87 %)", "Crunchbase"],
], [70, (FULLW - 16) / 2 - 150, 80])
deep2 = [deep_tbl,
         P("Sources : " + ref(29, 30, 31, 32, 33), "note"),
         P("Analyse : un record porté par quelques tours", "sub"),
         P("<i>Calcul HUGINN : un seul tour de 122 Md$ représente environ 15 % d’un total de 800 Md$ ; les 27 tours d’au moins 1 Md$ du troisième trimestre pèsent aussi lourd. Le record total dit donc moins l’état de la start-up moyenne que la concentration du capital sur quelques dizaines de noms, à l’heure où le dix ans américain vaut 5,2 % : pour un actif qui ne rapportera que dans plusieurs années, le coût du capital compte plus que l’enthousiasme.</i>"),
         P("Trois scénarios pour le premier semestre 2027", "sub"),
         P("<b>A. Concentration prolongée</b> : les plus gros tours continuent, les autres suivent peu. " + conf("spéculatif")),
         P("<b>B. Tri par le coût du capital</b> : les taux élevés freinent les valorisations des sociétés sans revenu. " + conf("spéculatif")),
         P("<b>C. Choc extérieur</b> : une guerre prolongée et un pétrole cher assèchent l’appétit pour le risque. " + conf("spéculatif")),
         P("<i>À surveiller : part des tours de 1 Md$, prix des rachats, premier bilan du quatrième trimestre.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Un record de financement, mais porté par quelques noms", "title"),
              Spacer(0, 2),
              P("Plus de 800 Md$ levés par les start-up en 2026 : que mesure ce chiffre, et que cache-t-il ?",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un record de collecte <b>mesure la foule des capitaux, pas la solidité des entreprises financées : dans un monde à 5 %, la dispersion des résultats en dira plus que le total.</b> "
                       "Objection : les chiffres viennent de Crunchbase, repris par des sites secondaires, aucun tableau n’a été ouvert. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Piste crédible mais conditionnelle : pas encore assez solide pour se lancer.</b> Nouvelle piste, née de la taxe sur le cuivre."),
    opp("Piste", "Un service de stockage, de certification d’origine et de logistique du cuivre raffiné pour les importateurs américains, qui doivent arbitrer entre le métal entré avant le 1er janvier, le métal taxé à 15 % et la hausse à 30 % en 2028. Le besoin est défini par un texte officiel ; les importations concernées pesaient 16,64 Md$ en 2025. " + ref(11, 12, 13)),
    opp("Pourquoi ce n’est pas encore solide", "La proclamation prévoit des pauses possibles pour les pays qui concluent un accord ; le texte a été lu uniquement sous forme d’extrait ; les grands négociants et fonderies ont déjà leurs propres entrepôts ; la marge d’un intermédiaire dépend d’un écart de prix qui peut se refermer."),
    opp("Prochain test", "Lire la proclamation et la liste des codes douaniers, puis interroger cinq importateurs et transformateurs américains sur leur volume sous douane, leurs coûts de stockage et leur disposition à payer un service de certification. Si moins de deux sont prêts à payer avant le prochain changement de taux, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Cuivre taxé : un marché de logistique et de certification, à condition que la taxe dure", "title"),
              Spacer(0, 2),
              P("Un droit de douane crée des services ; la durée de la règle décide de leur rentabilité.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un marché créé par une taxe <b>vaut ce que vaut la durée de la taxe : avant d’investir, il faut prouver que la règle survit aux négociations bilatérales.</b> "
                       "Repère : les entreprises cotées ont dépensé 224 Md$ pour racheter des start-up en 2026 (Crunchbase), ce qui ne dit rien de cette piste. " + ref(11, 32) + " "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Un <b>contrat à terme perpétuel</b> est un produit dérivé sans date d’échéance : son prix reste proche du prix au comptant grâce à des paiements périodiques entre acheteurs et vendeurs, appelés taux de financement. Il se négocie en continu, y compris le week-end, contrairement aux contrats à terme classiques. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Les marchés pétroliers officiels étant fermés du vendredi au dimanche soir, les contrats perpétuels sont le seul instrument qui a réagi à l’offensive : le Brent y a gagné plus de 5 % et le WTI plus de 7,5 % vendredi soir. " + ref(19, 20)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Il donne un signal avant la réouverture. Mais il est moins profond que le marché officiel, le prix peut être déformé par des ordres forcés (liquidations) et il n’est pas toujours adossé à un règlement physique. Il indique une direction, rarement un niveau."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : si un baril vaut 90 $ vendredi à la clôture et que le contrat perpétuel affiche 94,5 $ dimanche, l’écart de 5 % est une estimation de l’ouverture ; si le marché officiel ouvre à 92 $, le contrat perpétuel avait surestimé la réaction de 2,7 %."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart entre le contrat perpétuel et le contrat officiel à l’ouverture.", "bodyl"),
    P("– Le volume échangé et les liquidations.", "bodyl"),
    P("– Le taux de financement, signe d’un déséquilibre.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le contrat à terme perpétuel : un prix quand tout est fermé", "title"),
              Spacer(0, 2),
              P("Pourquoi le pétrole a bougé pendant que le marché était fermé.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un prix de week-end <b>est une information sur l’humeur du marché plutôt qu’un prix d’échange profond : il prépare la lecture de lundi, il ne la remplace pas.</b> "
                       "L’exemple est un calcul d’école ; les écarts réels dépendent du contrat et de la plateforme.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La hausse du pétrole a précédé l’attaque : le marché avait déjà une part du risque dans ses prix. " + ref(1, 20), "bodyl"),
    P("– Les droits de douane deviennent un outil sur les métaux : cuivre raffiné à 15 % puis 30 %. " + ref(10, 11), "bodyl"),
    P("– Le coût du capital pèse sur l’IA comme sur le reste : dix ans à 5,2 %. " + ref(1, 2), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("03/01 : rouverture du pétrole ; 04/01 : rouverture des Bourses américaines ; réponse de l’Iran et des pays du Golfe. " + ref(20)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("Réunion de la Fed fin janvier (date non revérifiée) ; règles d’application de la loi sur les puces ; éventuels accords de pause sur le cuivre. " + ref(11, 25)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une atteinte aux installations énergétiques du Golfe ou à Ormuz. " + ref(19, 20) + " " + conf("spéculatif"), "bodyl"),
    P("– Un pétrole durablement plus cher qui nourrit l’inflation et les taux. " + ref(1, 3) + " " + conf("probable"), "bodyl"),
    P("– Une escalade simultanée à Cuba et en Iran. " + ref(22, 24) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Logistique et certification du cuivre, à tester avant de construire (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Protectionnisme sur les métaux critiques. " + ref(10, 11), "bodyl"),
    P("– Concentration du capital-risque sur l’IA. " + ref(29, 30), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Opération brève", "Frappes limitées, riposte contenue, Golfe épargné",
     "Brent proche de 90 $, prime de risque en recul"],
    ["B. Conflit prolongé", "Plusieurs jours de frappes et de tirs de missiles",
     "Brent plus haut, taux et actions sous pression"],
    ["C. Choc énergétique", "Attaque d’installations du Golfe ou blocage d’Ormuz",
     "Hausse brutale du pétrole et du gaz, repli des actifs risqués"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Guerre, taux et droits de douane : 2027 démarre sur un coût du risque plus élevé.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>la première séance de 2027 mesurera le prix du risque iranien, avec un dix ans à 5,2 % qui laisse peu de marge aux actifs exposés.</b> "
               "La donnée à attendre est l’ouverture du pétrole dimanche soir, puis celle des actions lundi. "
               "Objection : si l’opération reste brève et le Golfe épargné, une partie de la hausse de jeudi pourrait se résorber. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Markets slide, oil prices soar and Treasury yields tick higher to close out a turbulent 2026", "The Daily News (Iron Mountain)", "01/2027 (titre lu dans la recherche)",
        "https://www.ironmountaindailynews.com/news/local-news/2027/01/markets-slide-oil-prices-soar-and-treasury-yields-tick-higher-to-close-out-a-turbulent-2026/", "secondaire"),
    src(2, "Market Briefing: Yields End 2026 Above 5%", "Rapunzl", "01/01/2027 (titre lu dans la recherche)",
        "https://rapunzl.com/blog/market-briefing-2027-01-01", "secondaire"),
    src(3, "Treasury Yields Hit 5.20% as Oil Surges and U.S. Copper Tariffs Begin—What It Means for U.S. and Korean Stocks", "Market Intel Shot", "01/2027 (titre lu dans la recherche)",
        "https://www.marketintelshot.com/2027/01/treasury-yields-hit-520-as-oil-surges.html", "secondaire"),
    src(4, "Oil Surges Above $90 as 10-Year Yields Hit 5.20%: How Hawkish Fed Minutes Reshape US and Korean Stocks", "Market Intel Shot", "01/2027 (titre lu dans la recherche)",
        "https://www.marketintelshot.com/2027/01/oil-surges-above-90-as-10-year-yields.html", "secondaire"),
    src(5, "Year-End Shock: Wall Street Enters 2027 Under Oil, Rates and a New Congress", "Foreign Affairs Forum", "01/01/2027 (titre lu dans la recherche)",
        "https://www.faf.ae/home/2027/1/1/year-end-shock-wall-street-enters-2027-under-oil-rates-and-a-new-congress", "secondaire"),
    src(6, "Oil Price Forecast — WTI ($80.87, +5.9%) $86.11, Brent ($90.33, +7.1%) $94.80 Upside Targets on Iran Risk", "TradingNews", "31/12/2026 (titre lu dans la recherche)",
        "https://www.tradingnews.com/news/oil-wti-80-87-brent-90-33-iran-strike-risk-86-11-wti-94-80-brent-usd-targets", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(7, "China’s official manufacturing PMI rises slightly from 49.4 to 49.5 in December", "StockAnalysis", "31/12/2026 (titre lu dans la recherche)",
        "https://stockanalysis.com/news/china-official-manufacturing-pmi-december-2026/", "secondaire"),
    src(8, "China’s manufacturing PMI rises to 49.5 in December", "Xinhua", "31/12/2026 (titre lu dans la recherche)",
        "https://english.news.cn/20261231/64b40a5a12b349f387c595199e51de31/c.html", "primaire"),
    src(9, "China’s factory activity contracts for third straight month as December PMI hits 49.5", "MLQ.ai", "12/2026 (titre lu dans la recherche)",
        "https://mlq.ai/news/chinas-factory-activity-contracts-for-third-straight-month-as-december-pmi-hits-495/", "secondaire"),
    src(10, "Trump announces 15 percent tariff on copper imports to US", "Al Jazeera", "01/01/2027 (titre lu dans la recherche)",
        "https://www.aljazeera.com/economy/2027/1/1/trump-announces-15-percent-tariff-on-copper-imports-to-us", "secondaire"),
    src(11, "Further Strengthening Actions Taken to Adjust Imports of Copper into the United States", "Maison-Blanche", "12/2026 (titre lu dans la recherche ; texte non ouvert)",
        "https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/", "primaire"),
    src(12, "FACTBOX: US 2027 refined copper tariffs set to impact billions in trade", "S&amp;P Global", "31/12/2026 (titre lu dans la recherche)",
        "https://www.spglobal.com/energy/en/news-research/latest-news/metals/123126-factbox-us-2027-refined-copper-tariffs-set-to-impact-billions-in-trade", "secondaire"),
    src(13, "Refined Copper Tariffs: 15% in 2027, 30% in 2028", "GHY International", "12/2026 (titre lu dans la recherche)",
        "https://www.ghy.com/trade-compliance/section-232-refined-copper-tariffs/", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(14, "US and Israel attack Iran again: What we know so far", "Al Jazeera", "02/01/2027 (titre lu dans la recherche)",
        "https://www.aljazeera.com/news/2027/1/2/us-and-israel-attack-iran-again-what-we-know-so-far", "secondaire"),
    src(15, "The U.S. and Israel have launched new strikes against Iran", "NPR", "01/01/2027 (titre lu dans la recherche)",
        "https://www.npr.org/2027/01/01/nx-s1-6099077/us-israel-strike-iran", "secondaire"),
    src(16, "Live updates: U.S. and Israel launch major new attack on Iran", "NBC News", "01/2027 (titre lu dans la recherche)",
        "https://www.nbcnews.com/world/middle-east/live-blog/live-updates-iran-trump-us-israel-launch-attack-mojtaba-khamenei-rcna617414", "secondaire"),
    src(17, "LIVE: US, Israel launch major new attack on Iran; IRGC retaliates with missiles towards Israel", "SBS News", "01/2027 (titre lu dans la recherche)",
        "https://www.sbs.com.au/news/live-blog/live-us-and-israel-launch-joint-strikes-on-iran-as-explosions-rock-tehran/g8eagisvu", "secondaire"),
    src(18, "U.S., Israel launch heavy strikes on Iran as Trump says its Revolutionary Guard is a ‘cancer’ and ‘must be eradicated’", "PBS NewsHour", "01/2027 (titre lu dans la recherche)",
        "https://www.pbs.org/newshour/world/iranian-state-media-reports-explosions-in-tehran-and-other-cities-as-u-s-iran-tensions-ratchet-up", "secondaire"),
    src(19, "Sun futures: Hormuz mines test the peace bet", "The Energy Brief", "titre lu dans la recherche, date non lue",
        "https://theenergybrief94.substack.com/p/sun-futures-hormuz-mines-test-the", "secondaire"),
    src(20, "Will gas prices go up after the new Iran strikes? Oil jumped 7% before they began, and markets reopen Sunday", "Nacionale", "01/2027 (titre lu dans la recherche)",
        "https://www.nacionale.com/en/articles/will-gas-prices-go-up-after-new-iran-strikes-january-2027-oil-90-markets-reopen-sunday", "secondaire"),
    src(21, "Oil Prices Jump After Iran Strikes; Markets Reopen Sunday", "Conservative Daily News", "01/2027 (titre lu dans la recherche)",
        "https://conservativedailynews.com/2027/01/oil-prices-jump-after-iran-strikes-regular-markets-stay-closed-until-sunday/", "secondaire"),
    src(22, "Mexico would consider refuge for Cuban officials, sources say", "Arab News", "titre lu dans la recherche, date non lue",
        "https://www.arabnews.com/world/mexico-would-consider-refuge-for-cuban-officials-sources-say-3018217", "secondaire"),
    src(23, "As tensions between the U.S. and Cuba escalate, group of Caribbean nations offers to mediate", "PBS NewsHour", "titre lu dans la recherche, date non lue",
        "https://www.pbs.org/newshour/world/as-tensions-between-the-u-s-and-cuba-escalate-group-of-caribbean-nations-offers-to-mediate", "secondaire"),
    src(24, "US and Cuba clash at UN Security Council as Britain says it ‘can’t support’ Havana strike", "ABC News (Australie)", "30/12/2026 (titre lu dans la recherche)",
        "https://www.abc.net.au/news/2026-12-30/trump-cuba-strikes-face-mounting-criticism/107544330", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(25, "Nvidia Stock and the Chip Export Law: What Changes Friday", "FinanceFeeds", "12/2026 (titre lu dans la recherche)",
        "https://financefeeds.com/nvidia-stock-chip-export-law-what-changes-friday/", "secondaire"),
    src(26, "Nvidia’s China AI Chip Curbs Become Federal Law on 1 January", "Chip Dispatch", "12/2026 (titre lu dans la recherche)",
        "https://chipdispatch.com/articles/nvidia-s-china-ai-chip-curbs-harden-into-federal-law", "secondaire"),
    src(27, "Trump Won’t Sign the Chip Export Law: Which Nvidia Chips Face Limits", "How2Shout", "12/2026 (titre lu dans la recherche)",
        "https://news.how2shout.com/chip-export-law-restricted-covered-chips/", "secondaire"),
    src(28, "New US AI Chip Export Legislation to Take Effect on January 1", "UECN", "12/2026 (titre lu dans la recherche)",
        "https://uecn.org/new-us-ai-chip-export-legislation-to-take-effect-on-january-1/", "secondaire"),
    src(29, "From Biggest IPO To Largest Funding Round, Startups Set Scores Of New Records In 2026", "Crunchbase News", "12/2026 (titre lu dans la recherche)",
        "https://news.crunchbase.com/startups/biggest-funding-round-venture-year-ipo-records-2026-data/", "secondaire"),
    src(30, "Startup funding 2026: record $800B+, OpenAI $122B round", "Value Add VC", "12/2026 (titre lu dans la recherche)",
        "https://valueaddvc.com/pulse/startup-funding-800b-record-2026-openai-122b-crunchbase", "secondaire"),
    src(31, "Crunchbase counts 429 seed-to-Series-B rounds of $100 million or more in 2026, nearly double 2025’s 221", "MindPattern", "29/12/2026 (titre lu dans la recherche)",
        "https://mindpattern.ai/s/2026-12-29-crunchbase-counts-429-seed-to-series-b-rounds-of-100-million-or-more-in-2026-nearly-d", "secondaire"),
    src(32, "Crunchbase Data: Q3 2026 Posted A Record Count Of Billion-Dollar Rounds As The Global AI Race Heats Up", "Crunchbase News", "Q3 2026 (titre lu dans la recherche)",
        "https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/", "secondaire"),
    src(33, "Crunchbase: Record 27 Startups Raised $1B+ Rounds in Q3 as AI’s Venture Share Fell to 64%", "AI Bacon", "Q3 2026 (titre lu dans la recherche)",
        "https://aibacon.net/posts/crunchbase-q3-2026-venture-funding-159b-record-27-billion-dollar-rounds-ai-share-64-percent-100m-seed-rounds.html", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme de titres et d’extraits de recherche le 2 janvier 2027. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Les sources 8 et 11 sont primaires mais n’ont été lues que sous forme d’extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés de titres et d’extraits ; l’offensive sur l’Iran est en cours et ses détails (cibles, bilans, sort de Mojtaba Khamenei, pays frappés en riposte) ne sont pas vérifiés ; l’affirmation de Fox News et d’Axios repose sur des sources anonymes ; les niveaux de puces visés par la loi divergent ; le niveau du Nasdaq n’a pas été lu ; les totaux Crunchbase sont repris par des sites secondaires ; les parts (54 % du Chili, 15 % du tour d’OpenAI, 75 % de l’IA) sont calculées par HUGINN ; la définition de la page 9 est générale. Conflit d’intérêts potentiel : les outils d’aide à la rédaction utilisés peuvent provenir d’Anthropic, susceptible d’être cité dans l’actualité technologique.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
