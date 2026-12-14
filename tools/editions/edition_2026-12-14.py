"""HUGINN Daily Brief — édition n° 022, lundi 14 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-14.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Lundi 14 décembre 2026"
ED = "Édition n° 022"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "022")


HEADLINE = ("Le pétrole passe sous 85 dollars, la BCE et la BoE sont attendues en hausse jeudi, "
            "et les géants de l’IA promettent des agents qui se parlent")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Lundi matin, avant l’ouverture européenne : dernière clôture américaine = vendredi 11/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Brent sous 85 $ vendredi, au plus bas depuis août selon Saxo ; Wall Street a rebondi sauf le Dow. "
         "La BCE et la Banque d’Angleterre décident le 17 décembre, avec une hausse attendue de part et d’autre ; la suite du vote budgétaire américain reste introuvable. "
         "Nvidia, Microsoft, OpenAI et Notion s’engagent à rendre le contexte des agents portable."),
    chart=dict(
        title="Variation des indices américains le vendredi 11 décembre (clôture, %)",
        note=("Clôtures du 11/12 : Nasdaq Composite +1,09 %, S&amp;P 500 +0,28 %, Dow Jones −0,31 %, Russell 2000 −0,26 %. "
              "Calculs HUGINN à partir des points publiés par La Nación et STL.News. Pas de photographie."),
        bars=[("Nasdaq Composite", 1.09, RED), ("S&P 500", 0.28, RED),
              ("Russell 2000", -0.26, RED), ("Dow Jones", -0.31, RED)],
        xmin=-2, xmax=2, step=1),
    big=dict(value="17 déc.",
             label="BCE et Banque d’Angleterre : deux décisions le même jour, avec une hausse de taux attendue de part et d’autre",
             note="Attentes tirées d’aperçus de presse ; aucun site de banque centrale ouvert."),
    stories=[
        ("Pétrole sous 85 $",
         "Le Brent a perdu environ 5 $ en fin de semaine selon Saxo, au plus bas depuis août ; le dollar cherche son sommet."),
        ("Banques centrales : jeudi 17",
         "BCE et BoE attendues en hausse ; un aperçu évoque une probabilité de 83 % pour la BoE."),
        ("Agents d’IA : contexte portable",
         "Nvidia, Microsoft, OpenAI et Notion annoncent le 7/12 une initiative commune, sans spécification ni calendrier."),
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
items += item(1, "Wall Street : rebond de vendredi, Dow en retrait", "Marchés", "probable",
              "Clôtures du 11/12 : S&amp;P 500 7 066,17 (+0,28 %), Nasdaq 23 587,96 (+1,09 %), Dow 48 993,88 (−0,31 %), Russell 2000 2 646,16 (−0,26 %) ; sur la semaine, S&amp;P −3,2 %, Dow −3,5 %. " + ref(1, 2, 3))
items += item(2, "Brent sous 85 $ vendredi", "Marchés", "probable",
              "Selon Saxo, le Brent est resté près de 90 $ une grande partie de la semaine puis a cédé plus de 5 $ vendredi, au plus bas depuis août ; l’heure du relevé n’a pas été lue. " + ref(4))
items += item(3, "Le dollar à la recherche de son sommet", "Marchés", "probable",
              "Saxo juge que le dollar, soutenu par la ruée vers la liquidité et par une Fed à tonalité ferme, pèse sur les métaux ; la liquidité de fin d’année amplifie les mouvements. " + ref(4))
items += item(4, "BCE et BoE : décisions le 17 décembre", "Économie", "spéculatif",
              "Des aperçus attendent une troisième hausse de la BCE en 2026 et une hausse de la BoE, jugée probable à 83 % par l’un d’eux ; rien n’a été lu sur les sites des banques centrales. " + ref(5, 6, 7))
items += item(5, "Budget fédéral américain : issue non retrouvée", "Géopolitique", "probable",
              "Le Sénat a approuvé le 11/12 par 85 voix contre 14 la procédure sur le texte de la Chambre (financement jusqu’au 19 mars) ; aucune source n’annonce l’adoption finale. " + ref(8, 10, 11))
items += item(6, "Interoperable Context : promesse sans calendrier", "Technologie", "probable",
              "Le 7/12, Nvidia, Microsoft, OpenAI et Notion se sont engagés à rendre portables instructions, compétences et documents entre agents ; Anthropic n’en fait pas partie. " + ref(12, 13))
items += item(7, "F5 : deux failles de BIG-IP exploitées", "Technologie", "spéculatif",
              "Une revue hebdomadaire signale deux vulnérabilités de BIG-IP activement exploitées, avec échéance de correction au 12/12 fixée par la CISA ; source secondaire, non recoupée. " + ref(14))
items += item(8, "Capital-risque et rachats d’IA", "Entrepreneuriat", "spéculatif",
              "ZoomInfo rachète Lavender, outil d’aide à la rédaction de courriels commerciaux (revue du 11/12) ; montant non relevé. " + ref(14))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche. "
          "Lundi matin, les marchés européens et américains n’ont pas encore ouvert : les chiffres sont ceux de vendredi. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour aborder une semaine de banques centrales", "title"),
              Spacer(0, 2),
              P("Lundi 14 décembre : le pétrole a reculé, la BCE et la BoE décident jeudi, le budget américain reste à confirmer.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 066,17", "+0,28 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Nasdaq Composite", "23 587,96", "+1,09 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Dow Jones", "48 993,88", "−0,31 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Russell 2000", "2 646,16", "−0,26 %", "Clôture du 11/12 " + ref(1)],
    ["Brent", "sous 85 $", "—", "Vendredi 11/12, niveau exact non lu " + ref(4)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Un rebond dans une semaine de repli", "sub"),
    P("Le S&amp;P 500 a regagné 0,28 % vendredi après un recul de 2,9 % la veille, et le Nasdaq 1,09 % ; le Dow et le Russell 2000 ont cédé environ 0,3 %. Sur la semaine, le S&amp;P perd environ 3,2 %, le Dow 3,5 %, le Nasdaq 2,5 % et le Russell 2000 4,6 %, la deuxième semaine de baisse de suite pour le Dow et le S&amp;P, la deuxième plus mauvaise de 2026. " + ref(1, 2) +
      " Investrade chiffre la baisse du Dow à 155,60 points contre 154,71 pour les deux autres ; nous retenons 154,71. " + ref(3) + " " + conf("probable")),
    P("Pétrole et dollar", "sub"),
    P("Dans sa revue du 11 décembre, Saxo décrit un dollar qui a monté depuis septembre avec la ruée vers la liquidité et reste le principal vent contraire des matières premières, surtout des métaux. Le Brent, voisin de 90 $ presque toute la semaine, serait passé sous 85 $ vendredi. " + ref(4) +
      " La question que pose Saxo : à quel moment le dollar cesse-t-il de profiter de l’aversion au risque pour souffrir d’une croissance américaine plus faible ? " + conf("probable")),
    P("Ce qui manque", "sub"),
    P("Les cours de l’or et du bitcoin, les rendements à 2 et 10 ans, l’euro-dollar et les marchés asiatiques de lundi n’ont pas été retrouvés avec date et heure fiables. Nous ne les publions pas."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Un rebond du Nasdaq, un pétrole qui lâche, un dollar qui hésite", "title"),
              Spacer(0, 2),
              P("Lundi matin, avant l’ouverture : les chiffres sont ceux de la dernière clôture américaine, le vendredi 11 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire. Brent : niveau exact et heure non lus.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le pétrole bon marché détend l’inflation à venir, mais un pétrole qui s’effondre en quelques séances signale aussi la crainte d’une demande plus faible. "
                       "<b>Un Brent à 85 $ est bon pour les prix, ambigu pour la croissance.</b> "
                       "Objection : un seul relevé, d’un seul courtier, ne fait pas une tendance. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["17 déc.", "BCE : décision attendue", "Aperçus de presse " + ref(5, 7)],
    ["17 déc.", "Banque d’Angleterre : décision attendue", "Aperçus de presse " + ref(5, 6)],
    ["26-27 janv.", "Réunion de la Fed", "Repris de l’éd. 021, non revérifié"],
    ["19 mars 2027", "Échéance du texte budgétaire de la Chambre", "Si adopté " + ref(8, 11)],
], [48, 118, (FULLW - 16) / 2 - 166])

eco_cols = [
    P("Ce que les aperçus attendent", "sub"),
    P("Un aperçu de presse décrit une dernière semaine de l’année chargée pour la zone euro, la Grande-Bretagne, la Norvège et la Suède, avec une BCE attendue en hausse pour la troisième fois de 2026 afin de contenir une inflation au-dessus de 2 %. " + ref(5) +
      " Un autre aperçu avance 83 % de probabilité d’une hausse d’un quart de point de la BoE le 17 décembre. " + ref(6) + " " + conf("spéculatif")),
    P("Où en est la BCE ?", "sub"),
    P("Un article de Morningstar rapporte une hausse de la BCE à 2,50 % en septembre et évoque une nouvelle hausse de 25 points de base, à 2,75 %, le 17 décembre ; sa date de publication n’a pas été lue. " + ref(7) +
      " Certains économistes jugent qu’une hausse en décembre pourrait être la dernière, la croissance ralentissant. " + ref(5) + " " + conf("spéculatif")),
    P("Le contrepoint de Saxo", "sub"),
    P("Saxo voit une Fed qui laisse entrevoir deux hausses en 2027, mais estime que le resserrement des conditions financières, la baisse de l’énergie et la crainte d’un retournement de l’investissement dans l’IA pourraient finir par limiter la suite des hausses et la vigueur du dollar. " + ref(4) + " " + conf("probable")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("BCE et Banque d’Angleterre : jeudi, deux hausses en vue", "title"),
              Spacer(0, 2),
              P("Après la Fed, les banques européennes diront si le resserrement est mondial.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Les trois grandes banques centrales qui montent à quelques jours d’écart enverraient un message plus fort que chacune prise isolément : <b>le prix du crédit est repassé avant la croissance.</b> "
                       "Objection : les anticipations sont celles d’aperçus de presse et peuvent changer d’ici jeudi. "
                       + conf("spéculatif") + " pour les décisions ; " + conf("probable") + " pour le cadre décrit par Saxo.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Sénat : vote de procédure sur le « megabill » échoué, 45-50", ref(9)],
    ["09/12/2026", "Chambre : stopgap jusqu’au 19/03/2027, 344-74", ref(9)],
    ["11/12/2026", "Sénat : procédure approuvée 85-14", ref(10, 11)],
    ["11/12/2026", "Vote final espéré le jour même", ref(8)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Un grand paquet abandonné", "sub"),
    P("Mercredi 9, le Sénat n’a pas réuni les 60 voix nécessaires (45-50) pour avancer un texte large ; la Chambre avait adopté son propre texte, 344-74. " + ref(9) + " " + conf("probable")),
    P("Le feu orange de vendredi", "sub"),
    P("Le 11 décembre, le Sénat a approuvé par 85 voix contre 14 la procédure sur le texte de la Chambre qui finance l’État fédéral jusqu’au 19 mars ; un vote final était espéré le jour même pour éviter une paralysie. " + ref(8, 10, 11) +
      " " + conf("probable")),
    P("Issue toujours inconnue", "sub"),
    P("Une recherche ciblée n’a trouvé aucun compte rendu du vote final, de la signature ni d’une éventuelle interruption des services. <b>Le lecteur doit vérifier ce point.</b> Un score de 85-14 rend l’adoption très vraisemblable ; ce n’est pas un fait. " + conf("spéculatif")),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait daté de décembre fiable n’a été retrouvé aujourd’hui sur l’Ukraine, le Moyen-Orient, la Chine ni le commerce international. HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : un budget presque voté, une issue toujours à confirmer", "title"),
              Spacer(0, 2),
              P("Le Sénat a franchi l’obstacle de procédure ; le résultat final manque encore à nos sources.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Qu’a annoncé le groupe ?",
            "Le 7 décembre 2026, Microsoft, Nvidia, OpenAI et Notion ont publié une lettre ouverte par laquelle ils s’engagent à permettre aux utilisateurs d’emporter instructions, compétences et documents d’un agent d’IA à l’autre. " + ref(12, 13))
tech1 += qa("2. Sur quelle base ?",
            "Les signataires disent vouloir adopter et prolonger les standards existants, et en créer ensemble là où il n’y en a pas ; certaines informations pourront rester privées au sein des plateformes. " + ref(12, 13))
tech1 += qa("3. Quel calendrier ?",
            "Aucun : une analyse relève l’absence de spécification et de date ; les prochaines annonces devraient montrer comment chaque entreprise s’y prend. " + ref(13) + " " + conf("probable"))
tech1 += qa("4. Qui manque ?",
            "Anthropic, dont les spécifications MCP et Agent Skills sous-tendent le standard de plugins créé par OpenAI et Microsoft, n’est pas dans le groupe. " + ref(13) + " " + conf("probable"))
tech1 += qa("5. Autres signaux ?",
            "Une revue du 11/12 signale la sortie par Google DeepMind d’un modèle d’image (« Nano Banana 3 »), le rachat de Lavender par ZoomInfo et la relance par la cour d’appel du deuxième circuit d’une plainte contre OpenAI. Source unique, non recoupée. " + ref(14) + " " + conf("spéculatif"))
tech1 += qa("6. Pourquoi maintenant ?",
            "Les agents s’installent dans les outils d’entreprise ; le coût de changement de fournisseur, jusqu’ici lié au contexte accumulé, devient un enjeu commercial. Lecture de HUGINN, non sourcée.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Nvidia, Microsoft, OpenAI et Notion veulent un contexte d’agent portable", "title"), Spacer(0, 2),
              P("Une promesse d’interopérabilité qui touche au verrouillage des clients.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Une alliance de grandes plateformes qui promet la portabilité sans spécification ni date <b>annonce une intention, pas une norme : le test sera le premier format que l’on pourra réellement exporter.</b> "
                       "Objection : le simple affichage d’un standard peut aussi servir à devancer un standard concurrent. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. L’initiative citée évoque des spécifications d’Anthropic, entreprise liée à un outil que HUGINN peut utiliser pour sa recherche ; nous le signalons par transparence. HUGINN n’a pas d’autre conflit d’intérêts connu."),
    P("Ce que l’on sait", "sub"),
    P("L’annonce est un engagement public, non un produit. Elle s’appuie sur des formats existants et laisse ouverte la part qui restera privée. " + ref(12, 13)),
    P("Le mécanisme", "sub"),
    P("Un agent devient utile avec le temps : il accumule des consignes, des documents, des préférences. Ce stock crée un coût de changement. S’il devient exportable, un client peut quitter un fournisseur sans tout reconstruire ; les plateformes qui s’engagent à l’autoriser parient que la qualité l’emportera sur l’enfermement. " + ref(13)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les signataires ont intérêt à paraître ouverts et à fixer le cadre avant leurs rivaux ; l’absence d’un concurrent clé laisse penser qu’il s’agit aussi d’un geste de positionnement. " + ref(13) +
      " <i>Un standard proclamé par les plus gros acteurs reste un standard à leur mesure tant que d’autres ne l’ont pas éprouvé.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["07/12", "Lettre sur le contexte interopérable", ref(12, 13)],
    ["à venir", "Premières spécifications, sans date", ref(13)],
], [58, (FULLW - 16) / 2 - 96, 38])
deep2 = [deep_tbl,
         P("Dates tirées d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Format commun</b> : un format d’échange s’impose, les agents deviennent interchangeables. " + conf("spéculatif")),
         P("<b>B. Îlots</b> : chaque plateforme publie son format et ne lit bien que le sien. " + conf("spéculatif")),
         P("<b>C. Promesse oubliée</b> : l’initiative s’éteint faute de spécification. " + conf("spéculatif")),
         P("<i>À surveiller : la première spécification publiée, les entreprises qui rejoignent le groupe, et la position d’Anthropic.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Qui possède la mémoire de vos agents ?", "title"),
              Spacer(0, 2),
              P("Derrière la portabilité, un enjeu de pouvoir de marché.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("L’opération suggère que <b>la valeur d’un agent se déplace de sa puissance vers la mémoire qu’il a accumulée sur son utilisateur.</b> "
                       "Objection : sans calendrier ni spécification, l’analyse reste conditionnelle. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Piste conditionnelle, non démontrée : à tester avant tout investissement."),
    opp("Signal", "Quatre grands acteurs s’engagent le 7/12 à rendre le contexte des agents portable, sans spécification. " + ref(12, 13)),
    opp("Idée", "Un service de migration et de sauvegarde du contexte d’agents (consignes, documents, compétences) pour les petites équipes qui changent de fournisseur d’IA."),
    opp("Client", "Cabinets, agences, équipes de vente qui ont investi dans un agent et craignent d’être enfermés ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Les plateformes offriront l’export elles-mêmes ; aucun format n’existe encore ; clientèle peut-être trop petite."),
    opp("Écartée", "Gouvernance d’agents pour entreprises intermédiaires (édition précédente) : pas de nouvel élément aujourd’hui."),
    opp("Prochain test", "Interroger vingt utilisateurs intensifs d’agents sur le coût de changement de fournisseur. Arrêt : moins de cinq prêts à payer."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Migrer le contexte des agents d’IA : une demande plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Si les agents deviennent portables, quelqu’un devra organiser le déménagement.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Une promesse de portabilité crée un marché de services seulement si l’export reste difficile ou imparfait. "
                       "<b>Le test n’est pas l’annonce : c’est le premier format que les plateformes lisent mal.</b> "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>smile du dollar</b> (<i>dollar smile</i>) est une grille de lecture selon laquelle le dollar monte dans deux situations opposées : une forte aversion au risque, où il sert de valeur refuge, et une croissance américaine vigoureuse. Il fléchit dans la zone intermédiaire. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Saxo se demande quand le dollar cessera de profiter de l’aversion au risque pour souffrir d’une croissance américaine plus faible : c’est le passage du bras gauche au milieu de la courbe. " + ref(4)),
    P("Un exemple chiffré", "sub"),
    P("Sans donnée de change fiable aujourd’hui, un exemple d’école : si une semaine de risque élevé fait gagner 2 % au dollar, et que la semaine suivante les marchés misent sur une récession américaine, il peut en reprendre 2 % ; le sens du mouvement dépend de la cause, non du niveau de risque."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas où se situe le point de bascule ni le rôle des écarts de taux entre pays, que les banques centrales modifient cette semaine."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas la parité de pouvoir d’achat, ni une prévision de cours, ni le « sommet du dollar » : c’est une grille de lecture."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le dollar les jours de baisse des actions.", "bodyl"),
    P("– Les surprises de croissance américaine.", "bodyl"),
    P("– L’écart de taux avec l’euro et la livre après le 17 décembre.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le smile du dollar : pourquoi la monnaie refuge peut baisser", "title"),
              Spacer(0, 2),
              P("Une même devise peut monter par peur ou par confiance.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le smile n’explique rien tout seul : <b>il oblige à demander pourquoi le dollar bouge avant de conclure qu’il est fort.</b> "
                       "Reste que la revue de Saxo n’a pas été lue en entier.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un rebond de vendredi ne compense pas la semaine passée. " + ref(1, 2), "bodyl"),
    P("– Le pétrole et le dollar donnent le ton avant les banques centrales. " + ref(4), "bodyl"),
    P("– Le budget américain reste à confirmer. " + ref(8, 10), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Jeudi 17 : BCE et BoE, attendues en hausse selon les aperçus. " + ref(5, 6, 7)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Fed les 26-27 janvier (éd. 021) ; échéance budgétaire du 19 mars 2027 ; premières spécifications de l’initiative de contexte interopérable, sans date. " + ref(10, 13)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un échec du vote final au Sénat. " + ref(8) + " " + conf("spéculatif"), "bodyl"),
    P("– Une surprise des banques centrales jeudi. " + ref(5, 6) + " " + conf("spéculatif"), "bodyl"),
    P("– Une liquidité de fin d’année qui amplifie les chocs. " + ref(4) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Services de portabilité d’agents. " + ref(12, 13), "bodyl"),
    P("– Un pétrole moins cher pour l’inflation. " + ref(4), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Normes d’interopérabilité des agents. " + ref(12, 13), "bodyl"),
    P("– Le dollar autour des décisions de jeudi. " + ref(4), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Budget adopté, BCE et BoE prudentes, pétrole stable",
     "Dollar en recul ; rebond des actions"],
    ["B. Surplace", "Hausses attendues, peu de surprise",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Échec budgétaire, ton plus dur des banques centrales",
     "Nouvelles baisses ; crédit plus cher"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Des banques qui montent, un pétrole qui baisse, des agents d’IA qui cherchent un langage commun.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la semaine dira si la hausse des taux est un mouvement concerté ou une série de décisions locales. "
               "<b>Jeudi, la BCE et la BoE parleront plus fort que les marchés vendredi.</b> "
               "Objection : une partie des sources est indirecte. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Friday 12/11/2026", "La Nación (récapitulatif de séance)", "11/12/2026",
        "https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-friday-12112026-nid11122026/", "secondaire", reconstructed=True),
    src(2, "Stock market closing report, December 11, 2026", "STL.News", "11/12/2026",
        "https://www.stl.news/stock-market-closing-report-december-11-2026/", "secondaire", reconstructed=True),
    src(3, "Market review, December 11, 2026", "Investrade", "11/12/2026",
        "https://investrade.com/market-review-december-11-2026/", "secondaire", reconstructed=True),
    src(4, "Commodities weekly: Hawkish Fed, thinning liquidity and the search for peak dollar", "Saxo", "11/12/2026 (d’après l’adresse)",
        "https://www.home.saxo/en-gb/content/articles/commodities/commodities-weekly-hawkish-fed-thinning-liquidity-and-the-search-for-peak-dollar-11122026", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(5, "GRAPHIC-Take Five: 2026’s last act", "Devdiscourse (Reuters)", "décembre 2026 (date non lue)",
        "https://www.devdiscourse.com/article/international/4019912-graphic-take-five-2026s-last-act", "secondaire"),
    src(6, "A week dominated by central banks looms for FX", "Pound Sterling Live", "décembre 2026 (date non lue)",
        "https://www.poundsterlinglive.com/gbp-live-today/24000-a-week-dominated-by-central-banks-looms-for-fx", "secondaire"),
    src(7, "ECB Hikes Rates and Raises Both Inflation and Growth Forecasts", "Morningstar", "date non lue",
        "https://www.morningstar.com/economy/ecb-hikes-rates-raises-both-inflation-growth-forecasts", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(8, "Senate inches closer on vote to avoid an end-of-day government shutdown", "WUNC (NPR)", "11/12/2026",
        "https://www.wunc.org/news/2026-12-11/senate-inches-closer-on-vote-to-avoid-an-end-of-day-government-shutdown", "secondaire", reconstructed=True),
    src(9, "Senate Fails to Advance Megabill After House Passes Own Stopgap", "Bloomberg Government", "09/12/2026",
        "https://news.bgov.com/bloomberg-government-news/senate-fails-to-advance-megabill-after-house-passes-own-stopgap", "secondaire"),
    src(10, "Government shutdown: senators work to avert", "Boston Globe", "11/12/2026 (d’après l’adresse)",
        "https://www.bostonglobe.com/2026/12/11/nation/government-shutdown-senators-work-to-avert/", "secondaire", reconstructed=True),
    src(11, "Senate easily advances government funding in key test vote", "ABC7 News", "décembre 2026 (date non lue)",
        "https://abc7news.com/story/senate-tees-friday-test-vote-funding-bill-avoid-government-shutdown/20147078/", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(12, "Nvidia, Microsoft, OpenAI and Notion form AI data interoperability consortium", "SiliconANGLE", "07/12/2026 (d’après l’adresse)",
        "https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/", "secondaire", reconstructed=True),
    src(13, "Nvidia, OpenAI, and Microsoft team up on agent interoperability consortium", "ITPro", "décembre 2026 (date non lue)",
        "https://itpro.com/artificial-intelligence/agentic-ai/nvidia-openai-and-microsoft-team-up-on-agent-interoperability-consortium", "secondaire"),
    src(14, "AI update, 11 décembre 2026 : actualités de la semaine", "MarketingProfs", "11/12/2026 (d’après l’adresse)",
        "https://www.marketingprofs.com/opinions/2026/56501/ai-update-december-11-2026-ai-news-and-views-from-the-past-week", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 14 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; le résultat du vote final du Sénat, les rendements, "
             "le dollar, l’or, le bitcoin et le niveau exact du Brent n’ont pas été retrouvés avec heure fiable ; les décisions de la BCE et de la BoE reposent sur des aperçus de presse ; "
             "la définition de la page 9 est générale. Transparence : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
