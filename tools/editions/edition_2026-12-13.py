"""HUGINN Daily Brief — édition n° 021, dimanche 13 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-13.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Dimanche 13 décembre 2026"
ED = "Édition n° 021"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "021")


HEADLINE = ("Wall Street rebondit vendredi mais cède 3,2 % sur la semaine ; la Fed a relevé ses taux "
            "à 4–4,25 % et en annonce d’autres")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Marchés fermés (dimanche) : dernière clôture = vendredi 11/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le S&amp;P 500 a gagné 0,28 % vendredi à 7 066,17 points mais perdu 3,2 % sur la semaine, la deuxième en baisse de suite. "
         "La Réserve fédérale a relevé son taux directeur de 25 points de base le 9 décembre et ses membres en attendent au moins deux autres en 2027. "
         "Le rachat de Zenity par F5 chiffre la sécurité des agents d’IA."),
    chart=dict(
        title="Variation hebdomadaire des indices américains, semaine close le vendredi 11 décembre (%)",
        note=("Variations sur la semaine au 11/12 : Dow −3,5 %, S&amp;P 500 −3,2 %, Nasdaq Composite −2,5 %, Russell 2000 −4,6 %. "
              "Arrondis d’un récapitulatif de recherche ; clôtures du 11/12. Pas de photographie."),
        bars=[("Russell 2000", -4.6, RED), ("Dow Jones", -3.5, RED),
              ("S&P 500", -3.2, RED), ("Nasdaq Composite", -2.5, RED)],
        xmin=-6, xmax=0, step=2),
    big=dict(value="−3,2 %",
             label="S&amp;P 500 sur la semaine close le 11 décembre, à 7 066,17 points : deuxième semaine de baisse consécutive",
             note="Chiffres d’un récapitulatif de recherche croisé avec deux autres ; pages non ouvertes."),
    stories=[
        ("La Fed relève à 4–4,25 %",
         "Hausse de 25 points de base le 9 décembre, à l’unanimité ; la médiane 2027 passe de 4,125 % à 4,625 %."),
        ("Budget américain : le Sénat avance",
         "Vote de procédure à 85 contre 14 le 11 décembre sur le texte de la Chambre jusqu’au 19 mars ; vote final non retrouvé."),
        ("F5 rachète Zenity, 700 M$",
         "Le plus gros achat de F5 depuis Shape Security (2020) vise la gouvernance des agents d’IA."),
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
items += item(1, "Wall Street : rebond du jour, semaine à −3,2 %", "Marchés", "probable",
              "Clôtures du 11/12 : S&amp;P 500 7 066,17 (+0,28 %), Nasdaq 23 587,96 (+1,09 %), Dow 48 993,88 (−0,31 %). Sur la semaine : Dow −3,5 %, S&amp;P −3,2 %, Nasdaq −2,5 %. " + ref(1, 2, 3))
items += item(2, "Fed : 4–4,25 %, vote 12 contre 0", "Économie", "confirmé",
              "Hausse de 25 points de base le 9/12, effective le 10 ; inflation PCE à 3,8 % sur douze mois (3,3 % hors énergie et alimentation) selon la presse. Prochaine réunion les 26-27 janvier 2027. " + ref(7, 8, 10))
items += item(3, "Les « dots » : au moins deux hausses en 2027", "Économie", "probable",
              "Médiane 2027 à 4,625 % (4,125 % auparavant) ; 17 des 18 participants attendent au moins deux hausses, 8 en attendent trois. " + ref(8, 9))
items += item(4, "Budget : le Sénat franchit une étape", "Géopolitique", "probable",
              "Le 11/12, procédure approuvée 85-14 pour financer l’État fédéral jusqu’au 19 mars ; un vote final était espéré le soir même. Son résultat n’a pas été retrouvé. " + ref(12, 13, 14))
items += item(5, "Zenity : F5 paie environ 700 M$", "Technologie", "probable",
              "Annonce du 3/12, clôture visée au deuxième trimestre de l’exercice 2027 ; Calcalist évoque plus de 900 M$. " + ref(15, 16, 17, 18))
items += item(6, "Pétrole et or : une séance heurtée", "Marchés", "spéculatif",
              "Le 10/12 l’or a perdu 3,4 % à 3 694 $ ; vendredi matin le WTI cédait 5,2 % à 77,67 $ et l’or regagnait 1,1 %. Heure des relevés non lue. " + ref(5, 6))
items += item(7, "Banques centrales : BoE et BCE le 17 ?", "Économie", "spéculatif",
              "Un calendrier Dow Jones place les décisions de la BoE et de la BCE le 17/12 ; une hausse de la BoE est jugée probable par une source de date incertaine. Aucun site officiel consulté. " + ref(11))
items += item(8, "Capital-risque : l’IA d’agents attire encore", "Entrepreneuriat", "spéculatif",
              "Gojiberry lève 4 M$ (9/12) ; un tracker compte 145 tours pour 9,58 Md$ entre juillet et début décembre. Agrégateurs, non recoupés. " + ref(19, 20, 21))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche. "
          "Le dimanche, les marchés sont fermés. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour clore une semaine de repli et de hausse des taux", "title"),
              Spacer(0, 2),
              P("Dimanche 13 décembre : marchés fermés ; la Fed a relevé, le Sénat avance, les banques centrales européennes suivent jeudi.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 066,17", "+0,28 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Nasdaq Composite", "23 587,96", "+1,09 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Dow Jones", "48 993,88", "−0,31 %", "Clôture du 11/12 " + ref(1, 2)],
    ["Russell 2000", "2 646,16", "−0,26 %", "Clôture du 11/12 " + ref(1)],
    ["Or (spot)", "3 722,36 $", "+1,06 %", "Vendredi 11/12, heure non lue " + ref(5)],
    ["Pétrole WTI", "77,67 $", "−5,18 %", "Vendredi 11/12 matin, séance " + ref(5)],
    ["Bitcoin", "46 685 $", "−0,40 %", "Vendredi 11/12, heure non lue " + ref(5)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Un rebond dans une mauvaise semaine", "sub"),
    P("Après la chute de jeudi (S&amp;P 500 −2,9 %), les indices ont partiellement rebondi vendredi, sauf le Dow ; sur la semaine, le Dow cède 3,5 % et le Russell 2000 4,6 %, la deuxième semaine de baisse consécutive pour le Dow et le S&amp;P 500. " + ref(1, 2, 3) +
      " Un récapitulatif isolé donne le Dow à 49 087,14 (−0,13 %), vraisemblablement un relevé en cours de séance ; nous retenons les trois chiffres concordants. " + conf("probable")),
    P("Obligations, dollar, matières premières", "sub"),
    P("Saxo décrit un « plongeon » du moral des investisseurs, avec des taux américains en recul sur la séance ; le dollar aurait touché un sommet de cycle plus tôt dans la semaine, avant de reculer vendredi selon investinglive. " + ref(4, 5) +
      " Les niveaux de rendement ne figurent pas dans les extraits lus : nous ne les publions pas. L’or est repassé de 3 694 $ (jeudi) à 3 722 $ ; le bitcoin, à environ 46 700 $, reste sous son plus bas de deux ans du 3/12 (50 861 $, édition précédente). " + ref(5, 6) + " " + conf("spéculatif")),
    P("Ce qui manque", "sub"),
    P("Les clôtures de l’or, du pétrole et du bitcoin, les rendements à 2 et 10 ans, l’euro-dollar et le Brent n’ont pas été retrouvés avec date et heure fiables. Nous ne les publions pas."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Un rebond d’un jour ne rattrape pas une semaine à −3 %", "title"),
              Spacer(0, 2),
              P("Dimanche, les marchés sont fermés : les chiffres sont ceux de la dernière clôture, le vendredi 11 décembre.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de récapitulatifs ; aucun prix n’a été vérifié sur une source primaire. Or, pétrole et bitcoin : relevés non horodatés.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le Nasdaq (+1,09 %) rebondit plus que le S&amp;P 500 (+0,28 %) alors que le Dow baisse : le marché rachète l’IA avant de racheter le reste. "
                       "<b>Ce n’est pas un retournement : une semaine à −3,2 % avec un taux directeur qui monte reste une semaine de réévaluation du coût du capital.</b> "
                       "Objection : un seul jour de rebond peut tout aussi bien être technique. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["17 déc.", "BoE et BCE (calendrier Dow Jones)", "Non confirmé " + ref(11)],
    ["17 déc.", "Lutnick, Commission bancaire du Sénat", "Repris de l’éd. 020, non revérifié"],
    ["26-27 janv.", "Prochaine réunion de la Fed", "Annoncé " + ref(7, 8)],
    ["19 mars 2027", "Échéance du texte budgétaire de la Chambre", "Si adopté " + ref(12, 14)],
], [48, 118, (FULLW - 16) / 2 - 166])

eco_cols = [
    P("La décision", "sub"),
    P("Le 9 décembre, la Réserve fédérale, présidée par Kevin Warsh, a relevé de 25 points de base la fourchette de son taux directeur, à 4–4,25 %, par 12 voix contre 0 ; la mesure est effective le 10. " + ref(7, 8, 10) +
      " Warsh a invoqué l’inflation : les prix PCE ont progressé de 3,8 % sur douze mois, de 3,3 % hors énergie et alimentation. " + ref(7) + " " + conf("confirmé")),
    P("Les projections", "sub"),
    P("La médiane des projections pour fin 2027 passe de 4,125 % à 4,625 %, soit deux hausses supplémentaires ; 17 des 18 participants en voient au moins deux et 8 en voient trois. " + ref(8, 9) +
      " Mortgage News Daily titre que le marché obligataire a, au bout du compte, « effacé » sa réaction du jour. " + ref(9) + " " + conf("probable")),
    P("Le reste du monde", "sub"),
    P("Un calendrier Dow Jones place les décisions de la BoE et de la BCE le 17 décembre et une décision de la Banque du Canada au milieu de la semaine précédente, avec une hausse attendue ; aucun site officiel n’a été ouvert. " + ref(11) +
      " Les niveaux des taux de la BCE et de la BoE n’ont pas été relevés dans une source de décembre 2026. " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; aucune page de banque centrale n’a été ouverte.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Fed relève à 4–4,25 % et prévient que ce n’est pas fini", "title"),
              Spacer(0, 2),
              P("Un durcissement monétaire qui se poursuit alors que le financement de l’IA absorbe du crédit.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("La hausse elle-même était attendue ; ce qui pèse sur les actions, c’est la trajectoire : si la médiane 2027 se réalise, le taux directeur finirait l’an prochain autour de 4,6 %. "
                       "<b>Le marché n’a pas à choisir entre inflation et croissance : il paie les deux dans le prix du crédit.</b> "
                       "Objection : les projections de la Fed ont déjà été démenties plus d’une fois. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour les attentes des autres banques.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Sénat : vote de procédure sur le « megabill » échoué, 45-50", ref(13)],
    ["09/12/2026", "Chambre : stopgap jusqu’au 19/03/2027, 344-74", ref(13)],
    ["11/12/2026", "Sénat : procédure approuvée 85-14", ref(12, 14)],
    ["11/12/2026", "Vote final espéré le soir même", ref(12)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Un grand paquet abandonné", "sub"),
    P("Mercredi 9, le Sénat n’a pas réuni les 60 voix nécessaires (45-50) pour avancer un texte regroupant la politique de défense, le projet agricole et la prolongation d’un outil de renseignement ; la Chambre avait adopté son propre texte, 344-74. " + ref(12, 13) +
      " " + conf("probable")),
    P("Le feu orange de vendredi", "sub"),
    P("Le 11 décembre, le Sénat a approuvé par 85 voix contre 14 la procédure pour financer l’État fédéral jusqu’au 19 mars ; l’échéance était minuit et un vote final était espéré le soir même pour éviter la troisième paralysie de 2026. " + ref(12, 14) +
      " " + conf("probable")),
    P("Issue inconnue", "sub"),
    P("Nous n’avons trouvé aucune source rapportant l’adoption finale, la signature ou une éventuelle interruption des services. <b>Le lecteur doit vérifier ce point.</b> Un score de 85-14 rend l’adoption très vraisemblable ; ce n’est pas un fait. " + conf("spéculatif")),
    P("Nvidia et la Chine", "sub"),
    P("L’audition du secrétaire au Commerce Howard Lutnick par le Sénat, annoncée pour le 17 décembre dans l’édition précédente, n’a pas été revérifiée aujourd’hui."),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait daté de décembre n’a été retrouvé sur l’Ukraine, le Moyen-Orient ou la Chine. HUGINN préfère un silence assumé à un récit sans source."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : un budget presque voté, une issue à confirmer", "title"),
              Spacer(0, 2),
              P("Le Sénat a franchi l’obstacle de procédure ; le résultat final manque à nos sources.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Qu’a annoncé F5 ?",
            "Le 3 décembre 2026, F5 a annoncé l’achat de Zenity, spécialiste israélien de la sécurité et de la gouvernance des agents d’IA, pour environ 700 M$ ; Zenity restera proposé comme service autonome et sera intégré à la plateforme F5 de sécurité de l’IA. " + ref(15, 17))
tech1 += qa("2. Quel calendrier ?",
            "F5 vise une clôture au deuxième trimestre de son exercice 2027, sous réserve d’autorisations réglementaires ; la contribution attendue au chiffre d’affaires 2027 est d’environ 20 M$. " + ref(15, 17))
tech1 += qa("3. Quel prix, vraiment ?",
            "Calcalist évoque plus de 900 M$, les autres sources environ 700 M$ ; l’écart peut tenir aux compléments en actions destinés à retenir les équipes, que F5 mentionne. " + ref(17, 18) + " " + conf("probable"))
tech1 += qa("4. Quelle taille pour F5 ?",
            "Selon la presse spécialisée, c’est son plus gros achat depuis Shape Security (environ 1 Md$, 2020) et sa troisième acquisition en sécurité de l’IA en quinze mois. " + ref(16, 17))
tech1 += qa("5. Quel argument de marché ?",
            "F5 cite une enquête de la Cloud Security Alliance d’avril 2026 : 47 % des organisations ont connu un incident de sécurité lié à un agent d’IA dans l’année. Chiffre fourni par l’acheteur, non vérifié. " + ref(15))
tech1 += qa("6. Autres signaux ?",
            "Cognition aurait été valorisée 78 Md$ après un tour de 3 Md$ (brève d’agrégateur) ; Gojiberry lève 4 M$ pour un agent commercial. " + ref(19, 21) + " " + conf("spéculatif"))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("F5 rachète Zenity : la sécurité des agents d’IA devient un produit de plateforme", "title"), Spacer(0, 2),
              P("Les agents autonomes entrent dans les systèmes d’entreprise ; leur surveillance suit.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un acheteur d’infrastructure réseau paie cher une start-up de gouvernance d’agents : <b>le contrôle des agents est en train de passer du projet de recherche au poste budgétaire.</b> "
                       "Objection : le prix exact varie selon les sources et la clôture n’est pas acquise. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. HUGINN n’a pas de conflit d’intérêts connu avec les sociétés citées (F5, Zenity)."),
    P("Ce que l’on sait", "sub"),
    P("Zenity couvre la découverte des agents, la gestion de leur posture de sécurité, la détection en temps réel, la prévention en ligne et la réponse aux incidents. " + ref(15) +
      " F5 y voit la suite de son offre de sécurité des interfaces de programmation. " + ref(19)),
    P("Le mécanisme", "sub"),
    P("Un agent a des droits (lire, écrire, payer) et agit seul : l’enjeu n’est plus de bloquer un intrus, mais de savoir ce que fait un employé numérique. Le contrôle passe d’un pare-feu à un registre des agents, des droits et des actions. " + ref(15, 19)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("F5 a intérêt à présenter l’IA des agents comme un risque immédiat ; le fait que le chiffre de 47 % vienne de son communiqué le rend utile mais non neutre. " + ref(15) +
      " <i>Un acheteur qui cite un risque en annonçant un achat vend aussi sa propre offre.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["avr. 2026", "Enquête CSA : 47 % d’incidents d’agents", ref(15)],
    ["03/12", "F5 annonce l’achat de Zenity", ref(15, 17)],
    ["T2 exercice 2027", "Clôture visée", ref(15)],
], [58, (FULLW - 16) / 2 - 96, 38])
deep2 = [deep_tbl,
         P("Dates tirées d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Standard de fait</b> : la gouvernance d’agents s’achète comme module d’une plateforme réseau ; les indépendants se vendent. " + conf("spéculatif")),
         P("<b>B. Spécialistes durables</b> : des acteurs dédiés gardent l’avantage sur les grands éditeurs. " + conf("spéculatif")),
         P("<b>C. Désillusion</b> : un incident grave tarde à venir, les budgets suivent peu. " + conf("spéculatif")),
         P("<i>À surveiller : la clôture du rachat, les rachats concurrents, et le premier incident majeur imputé à un agent.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Zenity : qui surveille les agents ?", "title"),
              Spacer(0, 2),
              P("Un rachat de 700 M$ pour un marché qui n’existait pas il y a deux ans.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("L’opération suggère que <b>la rareté se déplace de la puissance de calcul vers la confiance dans ce que font les agents.</b> "
                       "Objection : une opération isolée ne fait pas un marché. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Piste conditionnelle, non démontrée : à tester avant tout investissement."),
    opp("Signal", "F5 paie environ 700 M$ pour Zenity ; 47 % d’organisations déclarent un incident d’agent (chiffre de l’acheteur). " + ref(15, 17)),
    opp("Idée", "Un audit et une gouvernance d’agents d’IA pour les entreprises de taille intermédiaire, trop petites pour une plateforme de plusieurs centaines de milliers de dollars."),
    opp("Client", "Cabinets, cliniques, PME de services qui déploient des agents achetés sur étagère ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Les grandes plateformes intègrent déjà cette fonction ; une seule transaction ; le chiffre d’incidents émane d’un vendeur."),
    opp("Écartée", "Intermédiation de rachats d’équipes d’IA (édition précédente) : pas de nouvel élément aujourd’hui."),
    opp("Prochain test", "Interroger dix directions informatiques sur leur inventaire d’agents et leur budget. Arrêt : moins de trois avec un budget identifié."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Gouverner les agents d’IA des entreprises intermédiaires : une demande plausible, à prouver", "title"),
              Spacer(0, 2),
              P("Le rachat de Zenity valide un besoin chez les grands comptes ; reste à savoir s’il descend vers les plus petits.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un rachat à 700 M$ valide un besoin au sommet du marché, pas à la base. "
                       "<b>Le test n’est pas le prix de Zenity : c’est le nombre d’entreprises moyennes qui ont déjà un inventaire de leurs agents.</b> "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>diagramme à points</b> (<i>dot plot</i>) est le graphique où chaque membre du comité de politique monétaire de la Fed place un point sur le niveau de taux directeur qu’il juge approprié à une date donnée, sans nom ni engagement. La <b>médiane</b> des points sert de repère. "
      "Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("La médiane 2027 est passée de 4,125 % à 4,625 % ; 17 des 18 participants prévoient au moins deux hausses. " + ref(8, 9) +
      " C’est ce déplacement, plus que la hausse du 9 décembre, qui renseigne sur la suite."),
    P("Un exemple chiffré", "sub"),
    P("Avec un taux à 4,125 % (milieu de 4–4,25 %) et une médiane à 4,625 %, l’écart est de 0,50 point, soit deux hausses de 25 points de base. "
      "Si huit participants voient trois hausses, leur point est à 4,875 % ; la médiane ne bouge que si deux points de plus basculent. " + ref(9)),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas pourquoi les participants pensent ainsi ni quelle sera l’inflation réelle ; les points ont souvent été démentis par les faits."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas une promesse (<i>forward guidance</i> formelle), ni la probabilité de marché déduite des contrats à terme, ni le taux neutre."),
    P("Ce qu’il faut observer", "sub"),
    P("– La médiane 2027 à la prochaine réunion (26-27 janvier).", "bodyl"),
    P("– Le nombre de points au-dessus de la médiane.", "bodyl"),
    P("– L’écart avec les anticipations des contrats à terme.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le diagramme à points : lire la Fed dans ses dispersions", "title"),
              Spacer(0, 2),
              P("Pourquoi une médiane compte plus qu’une décision.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Une décision dit où l’on est ; la médiane dit où le comité pense aller. "
                       "<b>Lire la dispersion avant la médiane : huit points à trois hausses sont un risque haussier de plus.</b> "
                       "Reste que le diagramme complet n’a pas été consulté.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un rebond d’un jour ne compense pas une semaine à −3,2 % avec des taux en hausse. " + ref(1, 2, 7), "bodyl"),
    P("– La trajectoire de la Fed pèse davantage que sa dernière décision. " + ref(8, 9), "bodyl"),
    P("– Le budget américain reste à confirmer malgré le vote de procédure. " + ref(12, 14), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 14 : réaction au vote final du Sénat ; mercredi 16 : Banque du Canada, selon un calendrier non confirmé ; jeudi 17 : BoE et BCE (non confirmé). " + ref(11)),
    P("Moyen terme (décembre-mars)", "sub"),
    P("Fed les 26-27 janvier ; échéance budgétaire du 19 mars 2027 ; clôture du rachat de Zenity au deuxième trimestre de l’exercice 2027 de F5. " + ref(7, 12, 15)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un échec du vote final au Sénat. " + ref(12) + " " + conf("spéculatif"), "bodyl"),
    P("– Un durcissement concerté des banques centrales. " + ref(8, 11) + " " + conf("spéculatif"), "bodyl"),
    P("– Une nouvelle séance à −3 % sur les valeurs d’IA. " + ref(1, 2) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Sécurité et gouvernance des agents d’IA. " + ref(15, 17), "bodyl"),
    P("– Un rebond des valeurs technologiques si les taux se stabilisent. " + ref(1, 2), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Consolidation des start-up de sécurité de l’IA. " + ref(16, 17), "bodyl"),
    P("– Dispersion des « dots » de la Fed. " + ref(8, 9), "bodyl"),
    P("– Prix du bitcoin sous son plus bas de deux ans. " + ref(5), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Budget adopté, inflation en repli, BoE et BCE prudentes",
     "Rendements en baisse ; rebond des actions"],
    ["B. Surplace", "Budget adopté, trajectoire de la Fed inchangée",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Échec budgétaire, hausses concertées, inflation tenace",
     "Nouvelles baisses ; crédit plus cher"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une Fed qui monte, un budget presque voté, une IA qui doit apprendre à se contrôler.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le prix de l’argent est redevenu la variable principale, et il est tenu par la Fed plus que par les résultats d’entreprise. "
               "<b>La semaine prochaine, les banques européennes diront si le resserrement est mondial.</b> "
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
    src(4, "Market quick take – Nosedive in global risk sentiment continues – 11 December 2026", "Saxo", "11/12/2026",
        "https://www.home.saxo/en-gb/content/articles/macro/market-quick-take---nosedive-in-global-risk-sentiment-continues---11-december-2026-11122026", "secondaire", reconstructed=True),
    src(5, "Morning Kickstart: USD and yields move lower as stocks stabilize after Thursday’s rout", "investinglive", "11/12/2026 (date d’après le titre)",
        "https://investinglive.com/technical-analysis/morning-kickstart-usd-and-yields-move-lower-as-stocks-stabilize-after-thursday-s-rout", "secondaire"),
    src(6, "Daily financial forex market recap 2026-12-10", "Babypips", "10/12/2026",
        "https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-10", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(7, "Communiqué de la Réserve fédérale du 9 décembre 2026", "Réserve fédérale", "09/12/2026",
        "https://federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm", "primaire", reconstructed=True),
    src(8, "8 Fed Officials Now See 3 More Rate Hikes in 2027, the New Dot Plot Shows", "24/7 Wall St.", "10/12/2026 (d’après l’adresse)",
        "https://247wallst.com/investing/2026/12/10/8-fed-officials-now-see-3-more-rate-hikes-in-2027-the-new-dot-plot-shows/", "secondaire"),
    src(9, "Ultimately a Post-Warsh Wash For Bonds", "Mortgage News Daily", "09/12/2026 (d’après l’adresse)",
        "https://www.mortgagenewsdaily.com/markets/mbs-recap-12092026", "secondaire"),
    src(10, "FOMC update : unanimous raise, two hikes signaled for 2027", "Greenleaf Trust", "09/12/2026",
        "https://greenleaftrust.com/news/fomc-update-unanimous-raise-two-hikes-signaled-for-2027/", "secondaire", reconstructed=True),
    src(11, "Week Ahead for FX, Bonds: Fed to Lead Busy Week of Central Bank Decisions", "Morningstar (Dow Jones)", "07/12/2026 (d’après l’adresse)",
        "https://www.morningstar.com/news/dow-jones/20261207514/week-ahead-for-fx-bonds-fed-to-lead-busy-week-of-central-bank-decisions", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(12, "Senate inches closer on vote to avoid an end-of-day government shutdown", "WUNC (NPR)", "11/12/2026",
        "https://www.wunc.org/news/2026-12-11/senate-inches-closer-on-vote-to-avoid-an-end-of-day-government-shutdown", "secondaire", reconstructed=True),
    src(13, "Senate Fails to Advance Megabill After House Passes Own Stopgap", "Bloomberg Government", "09/12/2026",
        "https://news.bgov.com/bloomberg-government-news/senate-fails-to-advance-megabill-after-house-passes-own-stopgap", "secondaire"),
    src(14, "Senate Takes Step Toward House Funding Patch: Shutdown Tracker", "Bloomberg Government", "date non lue",
        "https://news.bgov.com/bloomberg-government-news/senate-takes-step-toward-house-funding-patch-shutdown-tracker", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(15, "F5 to acquire Zenity: Context and control for AI agents", "F5", "03/12/2026",
        "https://www.f5.com/zenity", "primaire"),
    src(16, "F5 to acquire Zenity AI agent security", "CyberScoop", "décembre 2026 (date non lue)",
        "https://cyberscoop.com/f5-to-acquire-zenity-ai-agent-security/", "secondaire", reconstructed=True),
    src(17, "Seattle’s F5 to buy AI agent security startup Zenity for $700M as it raises revenue outlook", "GeekWire", "décembre 2026 (date non lue)",
        "https://geekwire.com/2026/seattles-f5-to-buy-ai-agent-security-startup-zenity-for-700m-as-it-raises-revenue-outlook", "secondaire", reconstructed=True),
    src(18, "Article de Calcalist sur le rachat de Zenity (titre non lu)", "Calcalist", "décembre 2026 (date non lue)",
        "https://calcalistech.com/ctechnews/article/hyu3iwf8i", "secondaire", reconstructed=True),
    src(19, "AI agents news brief, 5 décembre 2026", "AI Agents Directory", "05/12/2026",
        "https://aiagentsdirectory.com/news/ai-agents-news-brief-december-5-2026", "secondaire", reconstructed=True),
    src(20, "Startup funding roundup, 9 décembre 2026", "StartupHub.ai", "09/12/2026",
        "https://www.startuphub.ai/ai-news/funding-roundup/2026/startup-funding-roundup-december-9-2026.md", "secondaire", reconstructed=True),
    src(21, "Gojiberry raises $4M seed round for AI sales agent", "Let’s Data Science", "09/12/2026 (d’après la recherche)",
        "https://letsdatascience.com/news/gojiberry-raises-4m-seed-round-for-ai-sales-agent-72b43972", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 13 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; le résultat du vote final du Sénat, les rendements, "
             "le dollar, le Brent et les clôtures du pétrole, de l’or et du bitcoin n’ont pas été retrouvés avec heure fiable ; les dates de la BoE, de la BCE et de la Banque du Canada reposent sur un calendrier de presse ; "
             "le prix de Zenity varie (700 M$ ou plus de 900 M$) ; le chiffre de 47 % vient de l’acheteur ; la définition de la page 9 est générale. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
