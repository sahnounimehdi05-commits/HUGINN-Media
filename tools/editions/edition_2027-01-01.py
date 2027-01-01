"""HUGINN Daily Brief — édition n° 040, vendredi 1er janvier 2027."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2027-01-01.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Vendredi 1er janvier 2027"
ED = "Édition n° 040"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "040")


HEADLINE = ("2026 se clôt sur un dix ans à 5,2 %, un Brent à 90 $ et une Fed qui prépare de nouvelles hausses")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Vendredi 01/01, 7 h à Paris : Bourses américaines fermées (jour férié) ; dernières clôtures = jeudi 31/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Wall Street a fini 2026 sur quatre séances de baisse, avec un S&amp;P 500 à 7 265,61 (+6,1 % sur l’année) ; le Brent a bondi d’environ 7 % le 31/12 sur la crainte de nouvelles frappes américaines contre l’Iran. "
         "Les minutes de la Fed, publiées le 30/12, annoncent de nouvelles hausses de taux. "
         "La loi américaine sur les exportations de puces d’IA entre en vigueur le 1er ou le 2 janvier selon les sources."),
    chart=dict(
        title="Année 2026 : variation des grands indices américains (%)",
        note=("Variations annuelles rapportées au 31/12/2026 (AP via Yahoo Finance, WTOP ; valeurs arrondies par les sources). "
              "Pas de photographie."),
        bars=[("Dow Jones", 3.0, INK), ("Nasdaq Comp.", 5.4, INK), ("S&P 500", 6.1, INK)],
        xmin=0.0, xmax=8.0, step=2.0, decimals=1, signed=True),
    big=dict(value="+48 %",
         label="Brent en 2026 : de 60,85 $ fin 2025 à environ 90,33 $ le 31/12/2026 (règlement)",
         note="Calcul HUGINN d’après Global Oil Shock ; d’autres sites donnent +47 % ou un règlement à 87,5 $."),
    stories=[
        ("Brent : +7 % le dernier jour",
         "Trump étudie de nouvelles frappes sur l’Iran ; mines en mer Rouge."),
        ("Fed : au moins deux hausses",
         "Minutes du 30/12 : « presque tous » les membres voient d’autres hausses."),
        ("Puces d’IA : la loi s’applique",
         "Sans signature présidentielle, effective le 1er ou le 2 janvier."),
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
items += item(1, "Wall Street : quatre baisses d’affilée", "Marchés", "probable",
              "Le 31/12 : S&amp;P 500 7 265,61 (−0,9 %), Dow Jones 49 520,78 (−0,9 %), Nasdaq Composite 24 493,17 (environ −1 %). Année : +6,1 %, +3 % et +5,4 %. Quatrième baisse mensuelle de suite pour le S&amp;P 500. " + ref(1, 2, 3))
items += item(2, "Taux : le dix ans au-dessus de 5 %", "Économie", "probable",
              "Le rendement à dix ans finit 2026 autour de 5,2 % (5,20 à 5,21 % selon les sources), premier solde annuel au-dessus de 5 % depuis 2001 ; +104 points de base sur l’année. " + ref(4, 5))
items += item(3, "Fed : de nouvelles hausses", "Économie", "confirmé",
              "Les minutes de la réunion des 8-9 décembre (publiées le 30/12) : hausse de 0,25 point à 4-4,25 % votée 12-0 ; presque tous les participants voient d’autres hausses ; inflation PCE à 3,8 % en octobre. " + ref(6, 7, 8))
items += item(4, "Pétrole : Brent +7 % le 31/12", "Marchés", "probable",
              "Brent environ 90,33 $, WTI environ 80,87 $ (+5,9 %) : reports que Washington pourrait reprendre ses frappes sur l’Iran, mines houthies en mer Rouge. Hausse annuelle proche de 48 %. " + ref(11, 12, 13))
items += item(5, "Cuba : l’ONU sans résolution", "Géopolitique", "probable",
              "Réunion d’urgence du Conseil de sécurité le 29/12 : les États-Unis défendent la frappe, la Chine et la Russie la condamnent, le Royaume-Uni dit ne pas pouvoir la soutenir ; ni vote ni résolution. " + ref(14, 15, 16))
items += item(6, "Puces d’IA : loi effective", "Technologie", "probable",
              "L’Export Controls Modernization Act (S. 6088) devient loi sans signature de Donald Trump ; vote 331-0 à la Chambre. Date d’entrée en vigueur : 1er janvier pour la plupart des sources, 2 janvier pour une. " + ref(21, 22, 23))
items += item(7, "IA : le financement se tend", "Technologie", "probable",
              "Anthropic chercherait environ 17 Md$ pour acheter des puces Nvidia, avec le matériel en garantie ; OpenAI rencontrerait la résistance de banques américaines. Reportages de presse, non confirmés par les entreprises. " + ref(25, 26))
items += item(8, "Or et bitcoin : l’année des actifs sans rendement", "Marchés", "probable",
              "Or autour de 3 600 $, soit −16 à −17 % sur 2026 ; bitcoin environ 49 188 $ (−44,5 %), deuxième année de baisse ; dollar +9 %. " + ref(5, 4))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction ; l’éditeur de ces outils pouvant être cité en page 6 (Anthropic), ce conflit d’intérêts potentiel est signalé. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des titres et extraits de moteur de recherche, sauf mention. "
          "Édition arrêtée le vendredi 01/01 à 7 h (Paris) : <b>marchés américains fermés ; les chiffres sont ceux de la clôture du 31/12.</b> Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour le premier jour de 2027", "title"),
              Spacer(0, 2),
              P("Vendredi 1er janvier : une année de taux élevés qui finit sur le pétrole, la Fed et les puces.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "49 520,78", "−0,9 % (jour) · +3 % (2026)", "Clôture jeudi 31/12 " + ref(1, 2)],
    ["S&amp;P 500", "7 265,61", "−0,9 % (jour) · +6,1 % (2026)", "Clôture jeudi 31/12 " + ref(1, 3)],
    ["Nasdaq Composite", "24 493,17", "≈ −1 % (jour) · +5,4 % (2026)", "Clôture jeudi 31/12 " + ref(1, 2)],
    ["Rendement 10 ans (É.-U.)", "≈ 5,2 %", "+104 pb sur 2026", "Fin d’année 2026 " + ref(4)],
    ["Brent", "≈ 90,33 $", "+7 % (jour) · +48 % (2026)", "Règlement jeudi 31/12 " + ref(12)],
    ["WTI", "≈ 80,87 $", "+5,9 % (jour)", "Règlement jeudi 31/12 " + ref(13)],
    ["Or (spot)", "≈ 3 600 $", "−16 à −17 % (2026)", "Fin d’année, niveau approximatif " + ref(5)],
    ["Bitcoin", "≈ 49 188 $", "−44,5 % (2026)", "Fin d’année 2026 " + ref(5)],
], [96, 70, 120, FULLW - 286])

mk_cols = [
    P("Une clôture d’année sur quatre séances de baisse", "sub"),
    P("Le S&amp;P 500 a reculé de 0,9 % le 31/12 et achevé décembre sur une quatrième baisse mensuelle consécutive, la plus longue série depuis 2011 selon les sources. Les médias citent le pétrole, les rendements obligataires et les inquiétudes sur les valeurs de l’IA. Invezz donne des niveaux légèrement différents (Dow 49 515,09 ; S&amp;P 500 7 266,93) : HUGINN retient les chiffres d’AP. Depuis le 29/12, l’écart est de −1,7 % pour le S&amp;P 500 et de −1,9 % pour le Dow (calcul HUGINN). " + ref(1, 2, 3) + " " + conf("probable")),
    P("Les actifs sans rendement ont payé l’année", "sub"),
    P("L’or aurait perdu 16 à 17 % en 2026, sa pire année depuis 2013, après un record au-dessus de 5 500 $ fin janvier ; le bitcoin recule de 44,5 %. Le dollar a gagné 9 %, sa meilleure année depuis 2015. Les analystes relient ces mouvements à des rendements réels redevenus positifs. Les chiffres proviennent d’agrégateurs et divergent d’un site à l’autre. " + ref(4, 5) + " " + conf("probable")),
    P("Pétrole : le dernier jour change le bilan", "sub"),
    P("Le Brent est passé d’environ 60,85 $ fin 2025 à environ 90,33 $ ; un site donne toutefois 87,5 $ au règlement. Le plus haut de clôture de 2026 serait de 118,35 $, année marquée par un conflit avec l’Iran (source unique, non recoupée). " + ref(12, 32) + " " + conf("probable")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le dix ans à 5,2 % et le pétrole à 90 $ : 2026 finit sur un coût de l’argent élevé", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : jeudi 31 décembre. Bourses américaines fermées le 1er janvier.", "dek"),
              Spacer(0, 5), mk_table,
              P("Données de presse et d’agrégateurs ; aucun prix n’a été vérifié sur une source primaire. pb : points de base.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un dix ans à 5,2 %, un dollar à +9 % et un or à −16 % <b>disent la même chose : en 2026, détenir un actif qui ne rapporte rien est redevenu coûteux.</b> "
                       "Objection : le pétrole, lui, a monté de près de moitié, ce qui brouille la lecture par les seuls taux. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["01/01", "Bourses américaines fermées", "Calendrier"],
    ["01-02/01", "Loi sur les puces d’IA effective (sources divergentes)", "Récit " + ref(21)],
    ["26-27/01", "Réunion du FOMC (Fed)", "Minutes " + ref(6)],
], [56, 112, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Fed : le débat porte sur la taille des hausses", "sub"),
    P("Selon les minutes, le comité a voté à l’unanimité (12-0) une hausse de 0,25 point, à 4-4,25 %. Presque tous les participants jugent d’autres hausses appropriées ; les projections indiquent au moins deux hausses supplémentaires en 2027, et quelques membres ont vu un intérêt à 0,50 point si l’inflation ne recule pas nettement. L’inflation PCE atteignait 3,8 % sur douze mois en octobre. Les minutes évoquent aussi les risques liés à l’IA : déplacement d’emplois, cybersécurité et coût des centres de données. " + ref(6, 7, 8) + " " + conf("confirmé")),
    P("Europe : la BCE a relevé, l’activité faiblit", "sub"),
    P("La BCE a relevé son taux de dépôt de 0,25 point à 2,75 % en décembre, troisième hausse de l’année, et ne voit l’inflation revenir à 2 % qu’en 2029. L’indice PMI composite flash de la zone euro est tombé à 51,3 en décembre, plus bas en six mois ; ING parle d’élan qui s’érode sans récession. Aucune donnée chinoise de décembre n’a été trouvée. " + ref(9, 10) + " " + conf("probable")),
    P("Énergie : le prix du risque", "sub"),
    P("Le Brent gagne près de 48 % sur l’année ; le dernier jour, la hausse tient à des craintes de frappes sur l’Iran et à des attaques visant des infrastructures saoudiennes. " + ref(11, 12) + " " + conf("probable")),
    cal,
    P("Dates tirées d’extraits et de la page de la Fed.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("La Fed hausse encore, l’Europe ralentit : 2027 s’ouvre sur l’argent cher", "title"),
              Spacer(0, 2),
              P("Les banques centrales n’ont pas fini de resserrer ; l’énergie ajoute un risque d’inflation.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Des minutes qui évoquent jusqu’à 0,50 point <b>et un dix ans un point au-dessus du taux directeur montrent que le marché exige déjà plus de resserrement que la Fed n’en a annoncé.</b> "
                       "Objection : l’écart entre taux long et taux court peut aussi refléter une prime de terme, non des anticipations. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("confirmé") + " pour le contenu des minutes.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["28/12/2026", "Frappe américaine sur un site militaire et un chantier naval à La Havane", ref(14, 15)],
    ["29/12/2026", "Conseil de sécurité : réunion d’urgence demandée par Cuba, la Russie et la Chine", ref(14, 15)],
    ["29/12/2026", "Fin de réunion sans résolution ni vote ; veto américain possible", ref(15, 16)],
    ["30-31/12", "Trump étudie de nouvelles frappes sur l’Iran (« nothing imminent »)", ref(19, 20)],
    ["31/12/2026", "Mines dérivantes houthies en mer Rouge ; missile visant Riyad", ref(18)],
], [76, FULLW - 116, 40])

geo_cols = [
    P("Cuba : l’ONU comme tribune", "sub"),
    P("Le 29/12, l’ambassadeur américain Mike Waltz a défendu la frappe comme protection du territoire contre une menace offensive et dit que le directeur de la CIA, John Ratcliffe, avait averti La Havane en mai. La plupart des membres ont condamné la frappe ou appelé à la retenue ; le Royaume-Uni dit ne pas pouvoir la soutenir. Cuba nie avoir des armes offensives. Le Mexique propose sa médiation ; Trump affirme que Marco Rubio a transmis des « conditions » à Cuba. Les sources divergent sur la cible : port et chantier naval, ou sites militaires et de drones. " + ref(14, 15, 16, 17) + " " + conf("probable")),
    P("Iran et mer Rouge : le risque pétrolier", "sub"),
    P("Des responsables de la sécurité nationale ont discuté d’options à Mar-a-Lago le 30/12 ; Trump dit n’avoir pris aucune décision et que rien n’est imminent. La coalition dirigée par l’Arabie saoudite affirme que les Houthis posent des mines dérivantes dans le sud de la mer Rouge (26 retirées) et dit avoir détruit un missile visant Riyad. L’Iran se dit prêt à une reprise de la guerre. Des informations sur des pétroliers touchés à Ormuz n’ont pas été vérifiées. " + ref(18, 19, 20) + " " + conf("probable")),
    P("Ce que chacun y gagne", "sub"),
    P("<i>Lecture HUGINN : Washington veut montrer sa détermination sans s’engager militairement ; Moscou et Pékin trouvent à l’ONU une tribune contre les États-Unis à faible coût ; les Houthis et l’Iran pèsent sur l’énergie, levier le moins cher.</i> " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Cuba sans résolution, Iran en suspens : le pétrole prend le risque en compte", "title"),
              Spacer(0, 2),
              P("Deux dossiers ouverts : l’un s’est joué à l’ONU, l’autre se joue dans le prix du baril.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits et de comptes rendus ; la page de l’ONU n’a pas été ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que dit la loi sur les puces ?",
            "L’Export Controls Modernization Act of 2026 (S. 6088) regroupe le Chip Security Act, l’AI Overwatch Act et le MATCH Act. Il a été adopté à l’unanimité au Sénat et par 331 voix à 0 à la Chambre. Trump a dit qu’il ne le signerait pas mais ne mettrait pas de veto. " + ref(21, 22, 23) + " " + conf("probable"))
tech1 += qa("2. Quelles obligations ?",
            "Les sources décrivent un suivi des puces exportées, des sanctions plus lourdes, l’interdiction de licences pour les puces « restreintes » (dont Blackwell) vers des entreprises en Chine, et une vérification anti-détournement (audits, attestations, vérification de localisation). Les règles seraient proposées sous 270 jours, les premières exigences sous un an ; un résumé unique, à recouper. " + ref(23, 24) + " " + conf("probable"))
tech1 += qa("3. Pékin réagit ?",
            "Pékin a averti de représailles, sans mesure précise trouvée à ce jour. " + ref(21) + " " + conf("probable"))
tech1 += qa("4. Qui profite d’un texte sans signature ?",
            "Un président qui laisse passer sans signer garde la distance avec une mesure qu’il juge nuisible aux relations avec la Chine, tout en évitant un veto qui serait sans doute surmonté. C’est une lecture de HUGINN, non un fait établi. " + conf("spéculatif"))
tech1 += qa("5. Que surveiller ?",
            "Les projets de règles du département du Commerce, les licences pour les entreprises chinoises hors de Chine et la réponse de Pékin.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Puces d’IA : une loi sans signature entre en vigueur", "title"), Spacer(0, 2),
              P("Le Congrès a imposé un contrôle à l’exportation que le président juge inutile ; les règles précises viendront plus tard.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un vote de 331 à 0 <b>montre que la rivalité avec la Chine est l’un des rares sujets où le Congrès agit de lui-même, même contre le goût du président.</b> "
                       "Objection : les détails viennent de résumés de presse et d’un site spécialisé ; le texte officiel n’a pas été lu ici. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Ce que l’on sait", "sub"),
    P("Selon Semafor, OpenAI ferait face à la résistance de banques américaines et devrait croître assez vite pour honorer environ 750 Md$ de contrats de calcul. Le site Primary décrit un tour de 20 Md$ comme bloqué, alors qu’OpenAI avait annoncé en mars 2026 un tour de 122 Md$ d’engagements : les deux récits se contredisent ou portent sur des opérations différentes. Anthropic négocierait environ 17 Md$ pour acquérir des puces Nvidia, avec le matériel en garantie. Nvidia aurait investi 30 Md$ dans OpenAI et engagé jusqu’à 10 Md$ dans Anthropic (dates discutées). OpenAI, Microsoft et Meta prévoiraient d’utiliser davantage de puces maison en 2027. " + ref(25, 26, 27, 29)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les laboratoires ont intérêt à montrer que la demande de calcul reste énorme ; Nvidia, à soutenir ses propres clients, qui sont aussi ses actionnaires ; les banques, à faire payer le risque de contrepartie. <i>Lecture HUGINN, non vérifiée.</i> " + conf("spéculatif")),
    P("Contradiction à signaler", "sub"),
    P("Le même jour, on lit que l’IA manque d’argent et que Nvidia pourrait distribuer des modèles gratuits (Ed Yardeni, 29/12) pour vendre plus de puces, ce qui serait défavorable à OpenAI et à Anthropic. Les deux lectures ne sont pas exclusives, mais elles ne peuvent pas être toutes deux dominantes. " + ref(28) + " " + conf("spéculatif")),
]
deep_tbl = table([
    ["Acteur", "Ce que disent les sources", "Incertitude"],
    ["Anthropic", "≈ 17 Md$ pour des puces, matériel en garantie", "Source unique"],
    ["OpenAI", "Résistance de banques ; ≈ 750 Md$ de contrats", "Tours contradictoires"],
    ["Nvidia", "30 Md$ (OpenAI) ; jusqu’à 10 Md$ (Anthropic)", "Dates discutées"],
], [64, (FULLW - 16) / 2 - 140, 76])
deep2 = [deep_tbl,
         P("Sources : " + ref(25, 26, 27, 28, 29), "note"),
         P("Analyse : quand le client est aussi l’actionnaire", "sub"),
         P("<i>Calcul HUGINN : si Nvidia finance ses clients qui lui achètent des puces, une partie de son chiffre d’affaires dépend de la capacité de ces clients à lever de la dette. Un prêt garanti par des processeurs suppose que ceux-ci conservent leur valeur : or une génération chasse l’autre en un ou deux ans, et les grands acteurs prévoiraient plus de puces maison en 2027. Le risque porte moins sur la demande que sur la valeur de revente des garanties.</i>"),
         P("Trois scénarios pour le premier semestre 2027", "sub"),
         P("<b>A. Financement fluide</b> : les banques suivent, garanties acceptées. " + conf("spéculatif")),
         P("<b>B. Financement cher</b> : marges de sécurité plus élevées, calcul plus cher. " + conf("spéculatif")),
         P("<b>C. Fissure</b> : une échéance manquée fait douter de la valeur des garanties. " + conf("spéculatif")),
         P("<i>À surveiller : conditions de prêt, prix de location des processeurs, annonces de puces maison.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Le calcul s’emprunte : l’IA, ses banques et son fournisseur", "title"),
              Spacer(0, 2),
              P("Des laboratoires qui empruntent contre des processeurs, un fournisseur qui les finance et des taux à 5 % : qui porte le risque ?",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un secteur qui emprunte pour acheter des actifs qui se déprécient vite <b>dépend des taux autant que de l’innovation : dans un monde à 5 %, le coût du calcul devient une variable financière.</b> "
                       "Objection : les montants viennent de reportages de presse ; aucun document d’entreprise n’a été lu. Anthropic étant cité, rappel du conflit d’intérêts potentiel signalé page 2. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Piste crédible mais conditionnelle : pas encore assez solide pour se lancer.</b> Reprise de la piste écartée hier, dont le statut a changé."),
    opp("Piste", "Un service de vérification de la localisation et de l’usage final des puces d’IA pour des revendeurs et des exploitants de centres de données hors de Chine, maintenant que la loi est en vigueur. Les sources citent des audits sur site, des attestations d’opérateurs américains et une vérification par « ping » ; le besoin est donc défini par la loi. " + ref(23, 24)),
    opp("Pourquoi ce n’est pas encore solide", "Les règles ne sont proposées que sous 270 jours et les premières exigences dans un an ; le texte officiel n’a pas été lu ici ; des exigences techniques risquent d’être imposées par les fabricants eux-mêmes."),
    opp("Prochain test", "Lire S. 6088 sur govinfo, puis interroger cinq exploitants de centres de données et revendeurs hors de Chine sur leur budget d’audit et leur préférence (audit, attestation, logiciel). Si moins de deux sont prêts à payer avant les règles, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Conformité des puces : un marché défini par la loi, des règles à venir", "title"),
              Spacer(0, 2),
              P("La loi existe ; le cahier des charges, pas encore.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un marché créé par une loi <b>existe seulement quand les règles d’application précisent qui paie quoi : avant cela, on peut tester la demande, pas construire le produit.</b> "
                       "Autre repère : 73 start-up ont été rachetées plus d’1 Md$ chacune en 2026 (Crunchbase), signe que les acheteurs paient cher l’IA et les puces ; ce n’est pas un signal pour cette piste. " + ref(30, 31) + " "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>taux réel</b> est le taux d’intérêt nominal moins l’inflation attendue. C’est ce que rapporte vraiment un placement sans risque une fois l’érosion monétaire déduite. Le <b>coût d’opportunité</b> d’un actif qui ne verse rien (or, bitcoin) est ce qu’on abandonne en ne détenant pas une obligation ou un dépôt. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("En 2026, le dix ans américain a terminé autour de 5,2 % avec une inflation PCE de 3,8 % en octobre : le rendement réel, sur la base de l’inflation observée, est d’environ 1,4 point (calcul HUGINN). Avec un tel rendement, garder de l’or ou du bitcoin coûte plus cher : c’est l’explication la plus citée de leur baisse. " + ref(4, 6, 5)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un taux réel élevé pèse sur les actifs sans rendement et sur les valorisations dont les profits sont lointains. Mais il ne dit pas tout : l’or peut monter malgré des taux réels élevés si les banques centrales en achètent ou si la peur domine, et l’inflation attendue n’est pas l’inflation passée."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : avec un taux à dix ans de 5 % et une inflation attendue de 3 %, le taux réel est de 2 %. Un investisseur qui détient un lingot d’or à 100 renonce, sur un an, à environ 2 de rendement réel : le lingot doit donc s’apprécier d’au moins 2 % pour faire jeu égal."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le rendement des obligations indexées sur l’inflation, mesure directe du taux réel.", "bodyl"),
    P("– L’écart entre inflation observée et inflation attendue.", "bodyl"),
    P("– Les achats d’or des banques centrales.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le taux réel : ce que coûte vraiment de ne rien toucher", "title"),
              Spacer(0, 2),
              P("Pourquoi l’or et le bitcoin ont reculé pendant que les obligations rapportaient.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le taux réel rappelle que <b>la valeur d’un actif sans rendement se mesure contre ce que rapporte l’argent sans risque : quand le second monte, le premier doit justifier son prix.</b> "
                       "L’exemple est un calcul d’école ; le rendement réel du jour dépend de l’inflation retenue.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un dix ans à 5,2 % et un dollar +9 % ont redonné un prix à l’argent immobile : or −16 %, bitcoin −44 %. " + ref(4, 5), "bodyl"),
    P("– La Fed n’a pas fini de resserrer : au moins deux hausses sont dans les projections de 2027. " + ref(6, 7), "bodyl"),
    P("– Le pétrole, plus que les Bourses, a pris en compte le risque iranien le dernier jour de l’année. " + ref(11, 12), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("01/01 : Bourses américaines fermées ; première séance de 2027 lundi 4 janvier ; entrée en vigueur de la loi sur les puces. " + ref(21)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("Réunion de la Fed les 26-27 janvier ; projets de règles du Commerce ; financements des laboratoires d’IA. " + ref(6, 23)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une reprise des frappes sur l’Iran et un Brent durablement plus haut. " + ref(19, 20) + " " + conf("spéculatif"), "bodyl"),
    P("– Une hausse de la Fed de 0,50 point. " + ref(7) + " " + conf("probable"), "bodyl"),
    P("– Un resserrement du crédit pour les laboratoires d’IA. " + ref(25, 26) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Conformité des puces, à tester avant de construire (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le rapport entre rendements réels, or et dollar. " + ref(4, 5), "bodyl"),
    P("– La financiarisation du calcul d’IA. " + ref(25, 27), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Détente", "Pas de frappes sur l’Iran ; inflation en recul",
     "Brent en retrait, dix ans sous 5 %"],
    ["B. Statu quo tendu", "Tensions sans escalade ; Fed à 0,25 point",
     "Marchés étroits, or sans direction"],
    ["C. Choc", "Frappes sur l’Iran ou fermeture d’un détroit",
     "Brent nettement plus haut, taux et actions sous pression"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Taux élevés, pétrole sensible, puces encadrées : 2027 démarre sur un coût du capital plus lourd.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>2027 s’ouvre sur un coût du capital plus élevé que ne le disent les taux directeurs</b> : dix ans à 5,2 %, hausses annoncées, pétrole exposé à l’Iran. "
               "La donnée à attendre est la décision de la Fed des 26-27 janvier. "
               "Objection : un apaisement au Moyen-Orient ou une inflation plus basse que prévu ferait reculer les taux plus vite. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "How major US stock indexes fared Thursday 12/31/2026", "Yahoo Finance (AP)", "31/12/2026 (titre lu dans la recherche)",
        "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-220624000.html", "secondaire"),
    src(2, "How major US stock indexes fared Thursday 12/31/2026", "WTOP (AP)", "31/12/2026 (titre lu dans la recherche)",
        "https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-thursday-12-31-2026/", "secondaire"),
    src(3, "S&P 500 ends 2026 up 6.1% after a four-day slide as oil jumps 6%", "MLQ.ai", "31/12/2026 (titre lu dans la recherche)",
        "https://mlq.ai/news/sp-500-ends-2026-up-61-after-a-four-day-slide-as-oil-jumps-6/", "secondaire"),
    src(4, "2026 Ends With Stocks Up Just 6% and the 10-Year Treasury Above 5% — a Costlier Starting Line for 2027", "QUE.com", "fin décembre 2026 (titre lu dans la recherche, date non lue)",
        "https://que.com/2026-ends-with-stocks-up-just-6-and-the-10-year-treasury-above-5-a-costlier-starting-line-for-2027/", "secondaire"),
    src(5, "Bitcoin, Gold and Bonds: How a $1,000 Investment Did in 2026", "Coindoo", "fin décembre 2026 (titre lu dans la recherche, date non lue)",
        "https://coindoo.com/bitcoin-gold-and-bonds-how-a-1000-investment-did-in-2026/", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(6, "Minutes of the Federal Open Market Committee, December 8-9, 2026", "Réserve fédérale", "30/12/2026 (titre lu dans la recherche ; document non ouvert)",
        "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm", "primaire"),
    src(7, "Fed officials see more rate hikes ahead, with some open to bigger moves, minutes show", "CNBC", "30/12/2026 (titre lu dans la recherche)",
        "https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html", "secondaire"),
    src(8, "Fed Minutes Flag AI Labor Displacement, Cyber Risk and Data Center Costs", "Let’s Data Science", "30/12/2026 (titre lu dans la recherche, date non lue)",
        "https://letsdatascience.com/news/fed-minutes-flag-ai-labor-displacement-cyber-risk-and-data-c-837ae2fb", "secondaire"),
    src(9, "Eurozone economy loses momentum at the end of the year", "ING Think", "décembre 2026 (titre lu dans la recherche)",
        "https://think.ing.com/snaps/eurozone-pmi-dec26", "secondaire"),
    src(10, "Eurozone flash PMI slips to six-month low in December as higher interest rates take a growing toll", "S&P Global Market Intelligence", "décembre 2026 (titre lu dans la recherche)",
        "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/12/eurozone-flash-pmi-slips-to-six-month-low-in-december-as-higher-interest-rates-take-a-growing-toll", "primaire"),
    src(11, "Oil Prices Jump 6% on the Final Day of 2026", "Mansfield Energy", "31/12/2026 (titre lu dans la recherche)",
        "https://mansfield.energy/2026/12/31/oil-prices-jump-6-on-the-final-day-of-2026/", "secondaire"),
    src(12, "Brent Crude Price: $90.33 Close as Trump Weighs Iran Strikes", "Global Oil Shock", "31/12/2026 (titre lu dans la recherche)",
        "https://globaloilshock.com/en/news/brent-crude-price-trump-iran-strikes-red-sea-mines-31-december-2026/", "secondaire"),
    src(13, "US Oil Jumps 5.9% to US$80.87 a Barrel on Iran Fears", "Rio Times", "31/12/2026 (titre lu dans la recherche)",
        "https://riotimesonline.com/oil-markets-latam-thursday-december-31-2026", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(14, "Security Council LIVE: US attack on Cuba", "ONU Info (UN News)", "29/12/2026 (titre lu dans la recherche)",
        "https://news.un.org/en/story/2026/12/1169085", "primaire"),
    src(15, "U.S. defends Cuba strikes during U.N. Security Council emergency meeting", "NPR", "29/12/2026 (titre lu dans la recherche)",
        "https://www.npr.org/2026/12/29/nx-s1-6095061/un-security-council-emergency-meeting-trump-cuba-attack", "secondaire"),
    src(16, "US and Cuba clash at UN Security Council as Britain says it ‘can’t support’ Havana strike", "ABC News (Australie)", "30/12/2026 (titre lu dans la recherche)",
        "https://www.abc.net.au/news/2026-12-30/trump-cuba-strikes-face-mounting-criticism/107544330", "secondaire"),
    src(17, "U.S. strike on Cuba draws criticism at UN Security Council emergency meeting", "CBC News", "29/12/2026 (titre lu dans la recherche)",
        "https://www.cbc.ca/news/world/livestory/trump-us-cuba-strike-international-response-9.7476232", "secondaire"),
    src(18, "Houthis deploy mines at oil chokepoint in southern Red Sea, Saudi military says", "CNBC", "31/12/2026 (titre lu dans la recherche)",
        "https://www.cnbc.com/2026/12/31/houthi-mine-red-sea-saudi-arabia-iran-war.html", "secondaire"),
    src(19, "Middle East war: Trump weighs new Iran strikes; blast heard in Riyadh after aerial threat alert", "Gulf News", "31/12/2026 (titre lu dans la recherche)",
        "https://gulfnews.com/world/mena/middle-east-war-trump-weighs-new-iran-strikes-blast-heard-in-riyadh-after-aerial-threat-alert-1.500801180", "secondaire"),
    src(20, "Iran says it is ready for renewed war as Trump weighs resuming strikes", "Business Recorder", "31/12/2026 (titre lu dans la recherche)",
        "https://www.brecorder.com/news/40456274/iran-says-it-is-ready-for-renewed-war-as-trump-weighs-resuming-strikes", "secondaire"),
]))
G.append(("Technologie et IA, entrepreneuriat", [
    src(21, "Chip export controls to become law without Trump signature", "Spectrum News", "28/12/2026 (titre lu dans la recherche)",
        "https://spectrumlocalnews.com/us/snplus/politics/2026/12/28/chip-export-controls-to-become-law-without-trump-signature", "secondaire"),
    src(22, "Trump rejects bipartisan bill on chip security for foreign adversaries", "The Philadelphia Inquirer", "27/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.inquirer.com/news/nation-world/trump-reject-bipartisan-bill-chip-security-foreign-adversaries-lutnick-20261227.html", "secondaire"),
    src(23, "S. 6088 (texte adopté par le Sénat)", "GovInfo (Congrès des États-Unis)", "2026 (titre reconstitué d’après l’adresse de la page ; texte non ouvert)",
        "https://www.govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm", "primaire"),
    src(24, "US AI Chip Export Bill S. 6088: 4x Penalties & Compliance Timeline", "i10x.ai", "décembre 2026 (titre lu dans la recherche, date non lue)",
        "https://i10x.ai/news/us-ai-chip-export-bill-s6088-signature-penalties-timeline", "secondaire"),
    src(25, "AI cash crunch intensifies as Anthropic, OpenAI seek new funds", "Semafor", "16/12/2026 (titre lu dans la recherche)",
        "https://www.semafor.com/article/12/16/2026/ai-cash-crunch-intensifies-as-anthropic-openai-seek-new-funds", "secondaire"),
    src(26, "Anthropic Seeks $17B Funding for Nvidia AI Chips", "The AI Chronicle", "31/12/2026 (titre lu dans la recherche)",
        "https://theaicronicle.com/en/news/companies/anthropic-17-billion-funding-nvidia-chips", "secondaire"),
    src(27, "Nvidia’s OpenAI and Anthropic Stakes, Dated and Sized", "Tech Insider", "2026 (titre lu dans la recherche, date non lue)",
        "https://tech-insider.org/nvidia-openai-anthropic-investment-pullback-2026/", "secondaire"),
    src(28, "Wall Street veteran warns Anthropic stock investors about Nvidia", "TheStreet", "fin décembre 2026 (titre lu dans la recherche, date non lue)",
        "https://thestreet.com/investing/stocks/wall-street-veteran-warns-anthropic-stock-investors-about-nvidia", "secondaire"),
    src(29, "Nvidia-backed AI labs are working on their own chips", "AI Stock Wire", "décembre 2026 (titre lu dans la recherche)",
        "https://aistockwire.com/blog/nvidia-nvda-openai-anthropic-own-ai-chips-circular-deals-december-2026", "secondaire"),
    src(30, "Public Companies Spent Record Sums Buying Startups This Year", "Crunchbase News", "décembre 2026 (titre lu dans la recherche)",
        "https://news.crunchbase.com/business/public-company-startup-acquisitions-2026-spacex-cursor-nvda-hugging-face-data/", "secondaire"),
    src(31, "Buyers agreed to pay $1 billion or more for each of 73 startups in 2026", "AI Matter", "30/12/2026 (titre lu dans la recherche)",
        "https://aimatter.in/2026/12/30/buyers-agreed-to-pay-1-billion-or-more-for/", "secondaire"),
    src(32, "Brent Crude 2026: Iran War Year, $118.35 Closing High, Annotated", "Clash Report", "2026 (titre lu dans la recherche, date non lue)",
        "https://clashreport.com/focus/articles/brent-s-war-year-iran-conflict-drives-oil-to-a-118-35-closing-high-in-2026-g6qzx4a2ssa", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme de titres et d’extraits de recherche le 1er janvier 2027. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Les sources 6, 10, 14 et 23 sont primaires mais n’ont été lues que sous forme d’extrait.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés de titres et d’extraits ; les agrégateurs divergent sur l’or (3 600 $, −16 à −17 %), le Brent (87,5 $ ou 90,33 $) et le dix ans (5,20 ou 5,21 %) ; la date d’entrée en vigueur de la loi sur les puces (1er ou 2 janvier) et ses échéances (270 jours, un an) ne sont pas recoupées sur le texte ; les financements d’Anthropic et d’OpenAI sont des reportages non confirmés par les entreprises ; aucune donnée chinoise de décembre trouvée ; les écarts depuis le 29/12 et le taux réel sont calculés par HUGINN ; la définition de la page 9 est générale. Conflit d’intérêts potentiel : les outils d’aide à la rédaction utilisés peuvent provenir d’Anthropic, cité dans la rubrique technologie.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
