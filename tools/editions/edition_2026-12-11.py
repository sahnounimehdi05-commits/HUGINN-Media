"""HUGINN Daily Brief — édition n° 019, vendredi 11 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-11.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Vendredi 11 décembre 2026"
ED = "Édition n° 019"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "019")

HEADLINE = ("Wall Street perd près de 3 % : une inflation à 3,7 % et la mise en pause d’un site d’IA "
            "font chuter le Dow de 1 587 points")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Dernières clôtures : séance du jeudi 10/12 (après le CPI de novembre) ; la séance du 11/12 n’a pas commencé à la rédaction",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Le Dow a cédé 3,13 % à 49 148,59 points, sa pire séance depuis le 5 novembre ; le S&amp;P 500 recule de 2,9 % à 7 047. "
         "L’inflation globale reste à 3,7 % sur un an et le cœur monte à 2,9 % ; le site de West Virginia que Nscale construit pour Anthropic est suspendu faute de financement ; "
         "le Sénat doit encore voter le budget avant minuit."),
    chart=dict(
        title="Variations du jeudi 10 décembre : indices, bitcoin, Brent et Broadcom",
        note=("Clôtures du 10/12 : Dow −3,13 % (49 148,59), S&amp;P 500 −2,9 % (7 047), Nasdaq Composite −3,0 % (23 334) ; Brent +0,5 % (90,18 $, un seul récit) ; "
              "bitcoin environ −5 % (≈ 47 357 $, un seul récit, hors clôture) ; Broadcom : hausse de 1,8 à 2,5 % selon les sources, valeur arrondie à +2 %. Pas de photographie."),
        bars=[("Brent, règlement", 0.5, GREY), ("Broadcom, env. séance", 2.0, GREY), ("S&P 500, clôture", -2.9, RED),
              ("Nasdaq Composite, clôture", -3.0, RED), ("Dow Jones, clôture", -3.1, RED), ("Bitcoin, env. journée", -5.0, RED)],
        xmin=-6, xmax=3, step=3),
    big=dict(value="−1 587",
             label="points : chute du Dow Jones le 10 décembre, soit −3,13 % ; clôture à 49 148,59, première sous 50 000 dans nos sources",
             note="Chiffre repris de CNBC par un agrégateur ; le recul du S&amp;P 500 (−212 points) est cohérent avec la clôture de la veille."),
    stories=[
        ("Inflation : 3,7 %",
         "Prix globaux −0,1 % sur un mois, cœur +0,2 % et 2,9 % sur un an ; les paris sur une hausse de la Fed en janvier atteignent 80 %."),
        ("Nscale : chantier suspendu",
         "Le campus Monarch, destiné à Anthropic (accord de 45 Md$), entre en « réduction maîtrisée » le temps de boucler son financement."),
        ("Budget : le Sénat tranche",
         "Schumer soutient le texte de la Chambre ; sans consentement unanime, le vote final tomberait samedi, après l’échéance de minuit."),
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
items += item(1, "Wall Street décroche : Dow −3,13 %, S&amp;P 500 −2,9 %", "Marchés", "probable",
              "Dow à 49 148,59 (−1 586,58 point), S&amp;P 500 à 7 047 (−212), Nasdaq à 23 334 (−729, −3 %) ; plus de 90 % des valeurs de l’indice ont reculé. C’est la pire séance du Dow depuis le 5 novembre. " + ref(1, 2, 3))
items += item(2, "Inflation de novembre : −0,1 % sur un mois, 3,7 % sur un an", "Économie", "probable",
              "Essence −8,6 % ; cœur +0,2 % sur un mois et 2,9 % sur un an, le plus haut depuis plusieurs mois (la date de comparaison diffère selon les sources). La probabilité d’une hausse en janvier passe de 76 à 80 %. " + ref(7, 8, 9, 12))
items += item(3, "Fed : la pression politique remonte", "Économie", "spéculatif",
              "Un titre rapporte que Donald Trump qualifie la politique de la Fed d’« insane » ; le texte n’a pas pu être ouvert. La Fed a relevé la veille sa fourchette à 4,00-4,25 %. " + ref(5, 10))
items += item(4, "Nscale suspend le site d’IA destiné à Anthropic", "Technologie", "probable",
              "Selon Bloomberg, le campus de West Virginia est en « réduction maîtrisée » ; l’accord de 45 Md$ permet à Anthropic de se retirer si le financement ou les délais manquent. Nebius perd 7 %. " + ref(18, 19, 20))
items += item(5, "Broadcom, seule valeur à résister", "Technologie", "spéculatif",
              "Hausse de 1,8 à 2,5 % selon les sources, après un trimestre à 22,3 Md$ d’IA (+245 %) ; un média évalue l’exposition aux garanties de matériel à 50 Md$ d’ici un an (texte confus). " + ref(3, 23, 25))
items += item(6, "Budget fédéral : un vote décisif, avec un risque de samedi", "Géopolitique", "probable",
              "La Chambre a voté 344 contre 74 un stopgap jusqu’au 19 mars (un récit dit 77) ; Schumer le soutient ; en l’absence de consentement unanime, le vote final serait samedi. " + ref(13, 15, 16))
items += item(7, "Nvidia : un second front politique", "Technologie", "probable",
              "Après l’audition du 3 décembre au Sénat (Megaspeed, puces détournées vers la Chine), Commerce sous assignation si Howard Lutnick ne se présente pas le 17. Un direct évoque une audition de Huang le 10. " + ref(3, 24))
items += item(8, "Bitcoin, rendement à 10 ans, Brent", "Marchés", "spéculatif",
              "Bitcoin environ −5 % à ≈ 47 357 $ ; rendement à 10 ans 4,93 % à la clôture (pic à 4,99 %) ; Brent 90,18 $, +0,5 %. Un seul récit par donnée. " + ref(1, 2))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits renvoyés par un moteur de recherche ; aucune source primaire "
          "(BLS, Fed, Nscale, Congrès) n’a été lue. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations après la pire séance de Wall Street depuis un mois", "title"),
              Spacer(0, 2),
              P("Vendredi 11 décembre, le Sénat doit voter le budget et les marchés rouvrent après un recul de près de 3 %.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "49 148,59", "−3,13 %", "Clôture du 10/12 " + ref(1, 2)],
    ["S&P 500", "7 047", "−2,9 %", "Clôture du 10/12 " + ref(1, 2)],
    ["Nasdaq Composite", "23 334", "−3,0 %", "Clôture du 10/12 " + ref(1, 4)],
    ["Rendement du Trésor à 10 ans", "4,93 %", "+1 pb", "Courbe du Trésor, 10/12 (pic 4,99 %) " + ref(2)],
    ["Brent", "90,18 $", "+0,5 %", "Règlement du 10/12, un récit " + ref(2)],
    ["Bitcoin", "≈ 47 357 $", "≈ −5 %", "10/12, un récit, hors clôture " + ref(2)],
], [96, 70, 62, FULLW - 228])

mk_cols = [
    P("Un recul sans refuge", "sub"),
    P("Près de 95 % des valeurs du S&amp;P 500 ont fini en baisse selon un récit ; le Dow a perdu 1 587 points, la plus forte baisse depuis le 5 novembre. " + ref(1, 2, 3) +
      " Le rendement à 10 ans, lui, n’a presque pas bougé (4,93 % contre 4,92 %). " + ref(2) +
      " <i>Quand les taux longs ne montent pas mais que les actions chutent de 3 %, la cause n’est pas seulement le coût de l’argent : c’est la perception du risque.</i> " + conf("probable")),
    P("Ce que les récits mettent en avant", "sub"),
    P("Trois causes sont citées : un CPI jugé collant, la perspective de nouvelles hausses de la Fed et des inquiétudes sur le financement des infrastructures d’IA, avec la suspension d’un site de West Virginia. " + ref(3, 4, 6) +
      " Les récits ne pondèrent pas ces causes ; l’ordre ci-dessus n’est pas une hiérarchie."),
    P("Broadcom, exception à vérifier", "sub"),
    P("Broadcom a progressé de 1,8 à 2,5 % selon les récits, après ses résultats du 9. " + ref(3, 25) + " Les volumes et la clôture exacte n’ont pas été lus. " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Un recul de 3 % sans que les taux longs bougent : le marché reprice le risque, pas le loyer de l’argent", "title"),
              Spacer(0, 2),
              P("Les chiffres sont ceux de la clôture du 10 décembre ; la séance du 11 n’a pas commencé à la rédaction.", "dek"),
              Spacer(0, 5), mk_table,
              P("Plusieurs récits et agrégateurs ; bitcoin et Brent reposent sur un seul récit chacun.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Une chute de 3 % avec un rendement à 10 ans stable ne se lit pas comme un choc de taux. "
                       "<b>Elle ressemble à un marché qui découvre que le coût de financement de l’IA peut devenir une contrainte physique.</b> "
                       "Objection : un seul jour, et plusieurs causes simultanées ; le CPI pèse peut-être davantage que ne le disent les récits. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["11 déc.", "Budget fédéral, Sénat", "Échéance de minuit " + ref(13, 16)],
    ["14 déc.", "Résultats d’Oracle (une source)", "Nouveau test IA " + ref(4)],
    ["17 déc.", "Lutnick devant le Sénat (assignation sinon)", "Commerce, puces " + ref(24)],
    ["13 janv.", "CPI de décembre", "Prochaine lecture " + ref(7)],
], [44, 90, (FULLW - 16) / 2 - 134])

eco_cols = [
    P("Un indice global en baisse, un cœur qui monte", "sub"),
    P("Les prix à la consommation ont reculé de 0,1 % en novembre, premier repli depuis juin, grâce à une essence en baisse de 8,6 % ; sur un an, l’inflation reste à 3,7 %. " +
      "Le cœur, hors alimentation et énergie, a gagné 0,2 % sur le mois et atteint 2,9 % sur un an, conforme au consensus. " + ref(7, 8, 9, 12) +
      " <i>Un cœur à 2,9 % reste loin de la cible, mais c’est le sens de la pente, non le niveau, que la Fed lit.</i> " + conf("probable")),
    P("La Fed après son relèvement", "sub"),
    P("La Fed, présidée par Kevin Warsh, a relevé la veille sa fourchette à 4,00-4,25 % ; Warsh a jugé l’inflation « trop élevée » sans la décrire comme en dégradation. " +
      "Après le CPI, la probabilité d’une hausse en janvier est passée de 76 à 80 %. " + ref(10, 11) + " Un commentaire titre que le cœur « échoue au test » de Warsh. " + ref(11) + " " + conf("probable")),
    P("La pression politique", "sub"),
    P("Un titre rapporte que Trump juge la politique de la Fed « insane » ; l’article n’a pas été ouvert, la citation n’est donc pas vérifiée. " + ref(5) + " " + conf("spéculatif")),
    cal,
    P("Dates tirées d’extraits ; la date d’Oracle ne repose que sur une source.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Le CPI conforme au consensus, mais le cœur à 2,9 % maintient la perspective d’une hausse en janvier", "title"),
              Spacer(0, 2),
              P("Une inflation conforme aux attentes a suffi à aggraver la séance.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une inflation « comme prévu » qui fait chuter les actions dit que le marché n’avait pas prévu ce qu’il en ferait. "
                       "<b>Le message est dans les paris de janvier : 80 % de probabilité de hausse signifient que la Fed est désormais en cycle, non en pause.</b> "
                       "Objection : les probabilités viennent d’un récit, et le cœur peut baisser en décembre. "
                       + conf("probable") + " pour les chiffres ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["09/12/2026", "Sénat : « shell bill » bloquée 45-50", ref(14)],
    ["09/12/2026", "Chambre : stopgap jusqu’au 19/03, 344-74", ref(15, 16)],
    ["10/12/2026", "Schumer soutient le texte de la Chambre", ref(13)],
    ["11/12/2026", "Échéance de financement, minuit", ref(13, 17)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("Le Sénat abandonne son grand paquet", "sub"),
    P("Le texte de fin d’année du majoritaire John Thune a échoué mercredi par 45 voix contre 50 faute d’accord sur l’Iran ; six républicains ont aussi voté contre. " + ref(14, 16) +
      " Thune s’est alors tourné vers le texte de la Chambre, plus court. " + ref(13) + " " + conf("probable")),
    P("Ce qui peut encore faire échouer le vote", "sub"),
    P("Les démocrates voulaient limiter les opérations offensives contre l’Iran sans accord du Congrès ; les discussions sur ce point et sur les fonds du Pentagone sont restées bloquées. " + ref(16) +
      " Thune n’exclut pas une rallonge d’environ une semaine si les pourparlers s’éternisent. " + ref(17)),
    P("Un décalage d’un jour peut compter", "sub"),
    P("Sans consentement unanime, le vote final serait samedi, ce qui produirait un bref arrêt partiel. " + ref(13) +
      " <i>Hypothèse de HUGINN : l’opposition de quelques sénateurs suffit à imposer ce décalage ; ce serait un coût de procédure plus qu’un vrai bras de fer.</i> " + conf("spéculatif")),
    P("Pourquoi cela compte pour les marchés", "sub"),
    P("Un arrêt, même bref, retarderait des statistiques publiques au moment où la Fed lit un cœur d’inflation à 2,9 % ; la prochaine échéance est le 19 mars. " + ref(7, 13)),
    P("Iran", "sub"),
    P("Aucun fait daté de décembre sur le détroit d’Ormuz ou les négociations n’a été retrouvé ; les récits les plus récents consultés datent d’août. Seul le conflit pèse sur le budget. " + ref(16)),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Washington : un budget à quelques heures de l’échéance, une guerre qui s’invite", "title"),
              Spacer(0, 2),
              P("La Chambre a voté ; le Sénat décide aujourd’hui entre un vote vendredi et un bref arrêt samedi.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé ?",
            "Nscale, fournisseur de calcul, a annoncé une « réduction maîtrisée » des travaux de son campus Monarch en West Virginia, « le temps de régler le financement du projet » ; Bloomberg l’a rapporté le 9. " + ref(18, 20))
tech1 += qa("2. Pourquoi cela compte-t-il ?",
            "Le campus est destiné à Anthropic, qui a signé un accord d’environ 45 Md$ ; il peut s’en retirer si le financement ou les délais ne sont pas tenus. " + ref(19, 20))
tech1 += qa("3. Où en est le financement ?",
            "Nscale attend un soutien de crédit de Nvidia, dont des discussions avaient été rapportées en octobre ; il a aussi reporté son entrée en bourse et abandonné le rachat d’Anyscale (1,65 Md$). " +
            "Il espère conclure au premier trimestre ; le montant manquant n’est pas établi (un récit évoque au moins 30 Md$). " + ref(18, 21, 22))
tech1 += qa("4. Quelle réaction ?",
            "Nebius cède 7 % et affiche −34 % en un mois ; les récits relient la baisse de jeudi à cette suspension. " + ref(3, 21))
tech1 += qa("5. Et Broadcom ?",
            "Son trimestre (IA : 22,3 Md$, +245 %, cible 2027 à 125 Md$) reste l’exception du jour ; des analystes soulignent aussi ses garanties de matériel, que Tech Times chiffre à 50 Md$ d’ici un an. " + ref(23, 25))
tech1 += qa("6. Que faut-il retenir ?",
            "Que la demande d’IA se confirme dans les carnets de commandes, mais que les chantiers dépendent d’un crédit que les marchés rationnent. " + conf("probable"))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Nscale suspend le site d’Anthropic : l’IA découvre que le béton se finance", "title"), Spacer(0, 2),
              P("Un chantier de 45 Md$ attend une garantie qui tarde.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un chantier d’IA suspendu faute de crédit déplace le risque : <b>de la demande de calcul vers la capacité des intermédiaires à lever de la dette.</b> "
                       "Objection : la pause est « temporaire » selon Nscale et un financement est espéré au premier trimestre. "
                       + conf("probable") + " pour les faits ; " + conf("spéculatif") + " pour l’interprétation.")),
])

deep = [
    P("Mention méthodologique et transparence", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction. Anthropic, concerné par ce sujet, édite l’un de ces outils ; HUGINN le signale par transparence et n’a pas d’autre conflit connu avec les sociétés citées."),
    P("Ce que l’on sait", "sub"),
    P("Nscale avait deux accords d’environ 45 Md$ chacun avec Anthropic pour 460 MW par accord, selon un récit d’octobre ; Nvidia envisageait une garantie de valeur résiduelle supérieure à 5 Md$ (estimation). " + ref(22) +
      " Le mois dernier, les sociétés de « neocloud » étaient décrites comme quasi exclues du marché obligataire. " + ref(22)),
    P("Le mécanisme", "sub"),
    P("Si Nscale ne boucle pas son financement, Anthropic peut se retirer ; si Nvidia garantit, c’est son bilan qui porte le risque en cas de défaut. " + ref(19, 22) +
      " La même logique de garantie apparaît chez Broadcom, ce qui fait de la capacité des fournisseurs de puces à garantir un facteur limitant. " + ref(23)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Nscale a intérêt à parler de pause temporaire pour rassurer prêteurs et client ; Nvidia, à garder son soutien conditionnel ; Anthropic, à conserver son option de sortie. " + ref(18, 20, 21) +
      " <i>Chaque acteur protège son bilan ; la contrainte n’est plus la puce, mais la signature qui la finance.</i> " + conf("probable")),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["30/10", "Nvidia envisage un rôle de garant", ref(22)],
    ["09/12", "Nscale suspend le site, Bloomberg", ref(18)],
    ["10/12", "Nebius −7 %, Dow −3,1 %", ref(3, 21)],
    ["T1 2027", "Financement espéré", ref(20)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Dates tirées d’extraits ; aucune page n’a été ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Financement bouclé</b> au premier trimestre avec le soutien de Nvidia ; le chantier reprend. " + conf("spéculatif")),
         P("<b>B. Renégociation</b> : Anthropic réduit ou déplace une partie de sa capacité ; les contrats sont revus. " + conf("spéculatif")),
         P("<b>C. Contagion</b> : d’autres projets de « neocloud » s’arrêtent faute de crédit ; la confiance dans les carnets de commandes en pâtit. " + conf("spéculatif")),
         P("<i>À surveiller : l’annonce d’un garant, le texte exact de la clause de sortie, et les résultats d’Oracle le 14 (une source).</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Nscale : quand le garant manque, le chantier s’arrête", "title"),
              Spacer(0, 2),
              P("Un contrat de 45 Md$, une clause de sortie et un garant qui hésite : l’architecture du crédit de l’IA.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un campus d’IA suspendu faute de garant montre que <b>la chaîne de valeur de l’IA est limitée par la signature de crédit, pas par le silicium.</b> "
                       "Objection : un seul projet, et Nscale parle d’une pause temporaire. "
                       + conf("probable") + " pour la mécanique ; " + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste assez solide aujourd’hui. Trois idées examinées, aucune retenue ; la moins faible est ci-dessous."),
    opp("Signal", "Un chantier de data center peut s’arrêter faute de crédit, et les prêteurs et le client ont besoin de savoir où il en est. " + ref(18, 19, 20)),
    opp("Idée", "Un suivi indépendant de l’avancement physique des chantiers d’IA (permis, énergie, effectifs, imagerie) vendu aux prêteurs et aux assureurs, avec un indicateur « prêt à livrer »."),
    opp("Client", "Prêteurs, assureurs de crédit et clients de capacité ; hypothèse de HUGINN, non sourcée."),
    opp("Risque", "Les prêteurs exigent déjà des rapports d’ingénieurs ; l’information utile est contractuelle et non publique ; un client unique par projet."),
    opp("Écartées", "Courtage de capacité de calcul libérée par les pauses (marché inexistant) ; assurance de livraison de chantier (marché d’assureurs spécialisés)."),
    opp("Prochain test", "Huit entretiens avec prêteurs et assureurs. Critère d’arrêt : moins de trois acteurs prêts à payer pour un indicateur indépendant."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Suivre où en sont les chantiers d’IA : une demande probable, un marché non démontré", "title"),
              Spacer(0, 2),
              P("La suspension du campus Monarch rend visible un besoin : savoir si un chantier financé avance vraiment.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un besoin d’information n’est pas un marché. "
                       "<b>Le test n’est pas la taille des chantiers : c’est le nombre de prêteurs qui paieraient une source indépendante plutôt que leur propre ingénieur.</b> "
                       + conf("spéculatif") + " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>inflation sous-jacente</b> (<i>core inflation</i>) mesure la hausse des prix en retirant les composantes les plus volatiles, en général l’alimentation et l’énergie, pour mieux voir la tendance. "
      "C’est une définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("En novembre, l’indice global a reculé de 0,1 % sur un mois à cause de l’essence (−8,6 %), alors que le cœur a progressé de 0,2 % et atteint 2,9 % sur un an. " + ref(7, 8, 12)),
    P("Un exemple chiffré", "sub"),
    P("Un panier de 100 € comprend 10 € d’énergie ; si l’énergie baisse de 8 % (−0,80 €) et que le reste monte de 0,2 % (+0,18 €), le panier perd 0,62 €, soit −0,6 %, alors que la partie hors énergie monte. "
      "Exemple pédagogique de HUGINN, non lié à des données réelles."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas que l’énergie « ne compte pas » : un ménage la paie. Il dit que son mouvement est souvent transitoire, ce qui n’est pas garanti quand les chocs sont répétés, comme avec la guerre d’Iran."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas le financement par le fournisseur (10 décembre), la faiblesse significative (9), l’orientation prospective (8), l’effet de base (7), le spread de crédit (6), le revenu annualisé (5), "
      "l’indice pondéré (4), l’effet d’indexation (3), le taux neutre (2) ni la prime de terme (1er)."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le cœur sur trois et six mois annualisés, plus parlants que le mois isolé.", "bodyl"),
    P("– Le prix de l’essence et du pétrole dans les prochains relevés.", "bodyl"),
    P("– Les services hors logement, ce que Warsh a désigné comme repère (à vérifier).", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’inflation sous-jacente : ce que l’on retire pour mieux voir", "title"),
              Spacer(0, 2),
              P("Pourquoi un indice qui baisse et un cœur qui monte disent des choses différentes.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un indice global qui baisse grâce à l’essence peut masquer une pente qui s’installe ailleurs. "
                       "<b>La bonne question n’est pas « combien ce mois-ci ? » mais « quelle tendance sans les chocs ? ».</b> "
                       "Reste à ne pas oublier que le retrait de l’énergie suppose que son choc soit passager.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une inflation conforme aux attentes (3,7 %) a suffi à produire la pire séance du Dow depuis un mois. " + ref(1, 7, 9), "bodyl"),
    P("– Le financement de l’IA devient une variable de marché : la pause de Nscale en est le signal. " + ref(18, 20), "bodyl"),
    P("– Un budget voté à quelques heures de l’échéance reste un risque de court terme. " + ref(13, 16), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Vendredi 11 : vote du Sénat avant minuit ; lundi 14 : résultats d’Oracle (une source). " + ref(4, 13)),
    P("Moyen terme (décembre-janvier)", "sub"),
    P("Le 17, Lutnick devant le Sénat ; réunion de janvier de la Fed ; CPI de décembre le 13 janvier. " + ref(7, 10, 24)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un cœur d’inflation qui ne redescend pas et ancre le cycle de hausses. " + ref(10, 11) + " " + conf("probable"), "bodyl"),
    P("– D’autres chantiers d’IA suspendus faute de crédit. " + ref(18, 21) + " " + conf("spéculatif"), "bodyl"),
    P("– Un bref arrêt budgétaire samedi. " + ref(13) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Une demande d’IA qui se confirme (Broadcom). " + ref(25), "bodyl"),
    P("– Un recul de l’énergie qui allège l’indice global. " + ref(7, 8), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Garanties de crédit de Nvidia et de Broadcom. " + ref(22, 23), "bodyl"),
    P("– Enquêtes et auditions autour de Nvidia. " + ref(24), "bodyl"),
    P("– Financement des « neocloud ». " + ref(21, 22), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Rebond", "Vote du Sénat avant l’échéance, financement de Nscale annoncé, résultats d’Oracle rassurants",
     "Stabilisation des indices ; moindre prime de risque"],
    ["B. Surplace", "Arrêt de quelques heures, financement toujours en attente",
     "Marchés sans direction, volatilité élevée"],
    ["C. Aggravation", "Cœur chaud, autres chantiers suspendus, crédit durci",
     "Poursuite de la baisse ; rendement en hausse"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une Fed en cycle, une IA qui cherche son garant, un budget au bord de l’échéance.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : l’IA reste portée par la demande, mais sa contrainte est devenue le crédit. "
               "<b>Si la Fed doit relever ses taux en janvier, le coût de la garantie, et non celui de la puce, décidera des chantiers.</b> "
               "Objection : un seul projet suspendu ne fait pas une tendance. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Dow sinks 1,587 points, its worst day since Nov. 5, as S&P 500 drops 2.9%", "MLQ.ai (d’après CNBC)", "10/12/2026 (déduit du contenu)",
        "https://mlq.ai/news/dow-sinks-1587-points-its-worst-day-since-nov-5-as-sp-500-drops-29/", "secondaire"),
    src(2, "The S&P 500 sinks 2.9%, and the Dow drops 1,500 in a wipeout on Wall Street as inflation stays high", "BNN Bloomberg (AP)", "10/12/2026 (adresse datée)",
        "https://www.bnnbloomberg.ca/markets/2026/12/10/the-sp-500-tumbles-2-and-the-dow-drops-1300-points-in-a-near-wipeout-on-wall-street/", "secondaire"),
    src(3, "Stock market today: Dow falls 1,500 points, S&P 500 and Nasdaq tank as Fed, AI angst returns", "Yahoo Finance", "10/12/2026 (déduit du contenu)",
        "https://finance.yahoo.com/markets/live/stock-market-today-cpi-report-weighs-on-dow-nasdaq-sinks-with-jensen-huangs-congressional-hearing-in-focus-161819073.html", "secondaire"),
    src(4, "U.S. Stocks Tumble, Dow Drops 1,587 Points as Inflation Hits 3.7%", "Time News", "10/12/2026 (déduit du contenu)",
        "https://time.news/u-s-stocks-tumble-dow-drops-1587-points-as-inflation-hits-3-7/", "secondaire"),
    src(5, "Dow Sinks 1,587 Points as Trump Calls Fed Policy 'Insane'", "HNGN", "10/12/2026 (d’après l’adresse)",
        "https://www.hngn.com/articles/274106/20261210/dow-sinks-1587-points-trump-calls-fed-policy-insane.htm", "secondaire"),
    src(6, "Stock Market Today, December 10, 2026: Dow Falls 1,587 Points as Sticky CPI, a Hawkish Fed and AI Funding Worries Rattle Wall Street", "Vista Global", "10/12/2026",
        "https://vistapglobal.com/stock-market-today-december-10-2026-dow-falls-1587-points-as-sticky-cpi-a-hawkish-fed-and-ai-funding-worries-rattle-wall-street-aapl-ant-avgo-bmy-cat-cost-eprx-googl-modd-nvda-psky/", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(7, "U.S. inflation eased in November, new CPI data shows", "Yahoo Finance", "10/12/2026 (date non lue)",
        "https://finance.yahoo.com/economy/policy/articles/u-inflation-eased-november-cpi-134423159.html", "secondaire"),
    src(8, "Inflation Eased in November as Gas Prices Fell But Remains Well Above Fed’s Target", "Yahoo Finance", "10/12/2026 (date non lue)",
        "https://finance.yahoo.com/economy/policy/articles/inflation-eased-november-gas-prices-135407993.html", "secondaire"),
    src(9, "US CPI inflation holds steady at 3.7% in November as anticipated", "FXStreet", "10/12/2026 (d’après l’adresse)",
        "https://fxstreet.com/news/us-cpi-set-to-cool-as-markets-look-beyond-feds-december-rate-hike-202612100930", "secondaire"),
    src(10, "November CPI falls 0.1% a day after Warsh's hike, but core inflation still backs the Fed", "Startup Fortune", "10/12/2026 (date non lue)",
        "https://startupfortune.com/november-cpi-falls-01-a-day-after-warshs-hike-but-core-inflation-still-backs-the-fed/", "secondaire"),
    src(11, "Core CPI Fails Warsh’s Test", "TheStreet Pro", "10/12/2026 (date non lue)",
        "https://pro.thestreet.com/market-commentary/core-cpi-fails-warshs-test", "secondaire"),
    src(12, "November CPI Falls 0.1%, Core Inflation Holds at 2.9%", "Briefs", "10/12/2026 (date non lue)",
        "https://www.briefs.co/news/november-cpi-falls-0-1-core-inflation-2-9/", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(13, "Senate to take up House-passed stopgap spending bill to avert shutdown", "The Washington Times", "10/12/2026 (d’après l’adresse)",
        "https://www.washingtontimes.com/news/2026/dec/10/senate-take-house-passed-stopgap-spending-bill-avert-shutdown/", "secondaire"),
    src(14, "Government shutdown looms as Senate test vote on year-end ‘megabill’ fails", "The Washington Times", "09/12/2026 (d’après l’adresse)",
        "https://www.washingtontimes.com/news/2026/dec/9/government-shutdown-looms-senate-test-vote-year-end-megabill-fails/", "secondaire"),
    src(15, "House passes stopgap spending bill to avert government shutdown", "Government Executive", "09/12/2026 (d’après l’adresse)",
        "https://www.govexec.com/management/2026/12/house-passes-stopgap-spending-bill-avert-government-shutdown/417676/", "secondaire"),
    src(16, "House Passes Stopgap Funding Bill, but Senate Deadlocks Over Iran War Restrictions Ahead of Friday Shutdown Deadline", "Latin Times", "date non lue",
        "https://www.latintimes.com/house-passes-stopgap-funding-bill-senate-deadlocks-over-iran-war-restrictions-ahead-friday-602482", "secondaire"),
    src(17, "Senate Leaders Don’t Rule Out a Weeklong Stopgap as Funding Talks Continue", "The Washington Sun", "date non lue",
        "https://www.washingtonsun.com/congress/senate-leaders-government-funding-shutdown-weeklong-stopgap-iran-war", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(18, "Nscale Pauses Work on Data Center for Anthropic Amid Cash Crunch", "Bloomberg", "09/12/2026 (d’après l’adresse)",
        "https://www.bloomberg.com/news/articles/2026-12-09/nscale-pauses-construction-of-a-major-data-center-for-anthropic", "secondaire"),
    src(19, "Neocloud Company Pauses Work On Anthropic Data Center Project", "Bisnow", "décembre 2026 (date non lue)",
        "https://www.bisnow.com/news/national/data-center-capital-markets/neocloud-company-pauses-work-on-anthropic-data-center-project", "secondaire"),
    src(20, "Nscale begins ‘managed ramp-down’ at data center Anthropic promised $45B toward", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/technology/article/nscale-begins-managed-ramp-down-at-data-center-anthropic-promised-45b-toward-160310846.html", "secondaire"),
    src(21, "Nscale’s Anthropic data center on hold as Nvidia’s austerity bites", "Yahoo Finance", "décembre 2026 (date non lue)",
        "https://finance.yahoo.com/technology/ai/articles/nscale-anthropic-data-center-hold-145802163.html", "secondaire"),
    src(22, "Nvidia weighs playing the cosigner for Nscale’s AI data center in West Virginia", "TechCrunch", "30/10/2026 (d’après l’adresse)",
        "https://techcrunch.com/2026/10/30/nvidia-weighs-playing-the-cosigner-for-nscales-ai-data-center-in-west-virginia", "secondaire", reconstructed=True),
    src(23, "Broadcom Earnings: AI Hardware Guarantee Exposure Forecast to Jump From $1.5B to $50B in One Year", "Tech Times", "10/12/2026 (d’après l’adresse)",
        "https://www.techtimes.com/articles/332448/20261210/broadcom-earnings-ai-hardware-guarantee-exposure-forecast-jump-15b-50b-one-year.htm", "secondaire"),
    src(24, "What we learned from Nvidia CEO Jensen Huang’s Senate testimony", "OPB", "03/12/2026 (d’après l’adresse)",
        "https://www.opb.org/article/2026/12/03/four-takeaways-from-nvidia-ceo-jensen-huangs-senate-testimony/", "secondaire"),
    src(25, "Earnings call transcript: Broadcom tops Q4 2026 forecasts, lifts AI outlook", "Investing.com", "09/12/2026 (date non lue)",
        "https://www.investing.com/news/transcripts/earnings-call-transcript-broadcom-tops-q4-2026-forecasts-lifts-ai-outlook-93CH-5077811", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 11 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; les chiffres du bitcoin et du Brent ne reposent que sur un récit ; "
             "le vote de la Chambre est donné à 344-74 ou 344-77 selon les récits ; la citation attribuée à Trump ne vient que d’un titre ; "
             "l’audition de Huang du 10 n’a pas été confirmée ; le montant manquant de Nscale (30 Md$) n’est pas établi ; la définition de la page 9 est générale. "
             "Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
