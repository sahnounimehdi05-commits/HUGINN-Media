"""HUGINN Daily Brief — édition n° 013, samedi 5 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-05.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Samedi 5 décembre 2026"
ED = "Édition n° 013"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "013")

HEADLINE = ("Le Nasdaq perd 2,4 % sur un chiffre d’OpenAI, Nvidia chute de 7,8 %, "
            "l’emploi américain recule de 6 000")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Marchés fermés (samedi) : données arrêtées aux clôtures du vendredi 04/12/2026",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Vendredi, le Nasdaq Composite a cédé 586 points (−2,37 %) et le S&amp;P 500 1,47 % après un article sur le revenu "
         "annualisé d’OpenAI, d’environ 50 Md$, et un retard possible du rapport trimestriel de Nvidia. Le rapport sur l’emploi "
         "américain a montré 6 000 postes détruits en novembre alors que la Fed reste attendue en hausse mercredi. Le bitcoin "
         "est passé sous 50 000 $."),
    chart=dict(
        title="Variation de valeurs et d’indices vendredi 4 décembre 2026",
        note=("Clôtures du 04/12 en pourcentage (valeurs : comptes de presse, écarts de 6 à 8 % pour Nvidia selon l’heure ; "
              "CoreWeave, Oracle, AMD : un seul compte). Indices : clôtures. Pas de photographie."),
        bars=[("CoreWeave", -12.2, RED), ("Oracle", -9.4, RED), ("AMD", -8.0, RED), ("Nvidia", -7.8, RED),
              ("Broadcom", -7.8, RED), ("Nasdaq Composite", -2.4, RED), ("S&P 500", -1.5, RED), ("Dow Jones", -0.8, RED)],
        xmin=-14, xmax=0, step=2),
    big=dict(value="−6 000",
             label="emplois salariés américains en novembre, contre environ +90 000 attendus ; chômage à 4,0 %",
             note="Chiffre officiel relayé par la presse ; révisions des mois précédents : −78 000."),
    stories=[
        ("Un chiffre d’OpenAI retourne la tech",
         "Revenu annualisé proche de 50 Md$, soit 20 % sous l’objectif interne, selon un article rapporté par la presse."),
        ("Emploi : −6 000, la Fed monte quand même ?",
         "Chômage à 4,0 % ; une hausse de 25 pb reste attendue mercredi ; le 10 ans passe sous 5,02 %."),
        ("Nvidia −7,8 %, bitcoin sous 50 000 $",
         "Retard possible du rapport trimestriel de Nvidia ; le bitcoin passe sous 50 000 $ pour la première fois depuis août 2024."),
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
items += item(1, "Wall Street : la tech efface la semaine", "Marchés", "probable",
              "Vendredi, le Nasdaq Composite perd 586,24 points (−2,37 %), à 24 186,78 ; le S&amp;P 500 108,91 points (−1,47 %), à "
              "7 297,07 ; le Dow Jones 396,08 points (−0,77 %), à 50 760,79. " + ref(1, 2, 3, 23) +
              " <i>Un indice large qui perd 1,5 % en une séance sur un seul récit : la concentration du marché fait le mouvement.</i>")
items += item(2, "OpenAI : un revenu annualisé proche de 50 Md$", "Technologie", "probable",
              "Selon le Wall Street Journal, relayé par la presse, le revenu annualisé d’OpenAI finissait novembre près de 50 Md$, "
              "à peu près stable depuis deux mois et environ 20 % sous l’objectif interne. HUGINN n’a pas lu l’article. " + ref(5, 22))
items += item(3, "Nvidia −7,8 % : un rapport trimestriel qui tarde", "Technologie", "probable",
              "Semafor a rapporté que les conseillers travaillaient encore jeudi soir au rapport trimestriel (10-Q) de Nvidia, qui "
              "pourrait manquer l’échéance du 4 décembre ; Nvidia n’a pas commenté. Le titre cède 6 à 8 % selon les comptes. " + ref(1, 20, 21))
items += item(4, "Emploi : −6 000 en novembre, chômage à 4,0 %", "Économie", "confirmé",
              "Les effectifs reculent de 6 000 contre environ +86 000 à +90 000 attendus ; les mois précédents sont révisés de −78 000 ; "
              "le chômage baisse à 4,0 % (4,1 % en octobre) parce que la population active se contracte. " + ref(14, 15, 16))
items += item(5, "Fed : la hausse du 9 décembre tient", "Économie", "probable",
              "Les marchés gardent une hausse d’un quart de point mercredi (plus de 94 % selon un compte) ; la probabilité de 50 pb tombe à "
              "environ 7 %. Le 10 ans cède 6 pb à 5,016 %, le 2 ans à 4,804 %. " + ref(6, 14, 17))
items += item(6, "Bitcoin sous 50 000 $, or et dollar", "Marchés", "probable",
              "Le bitcoin passe sous 50 000 $ pour la première fois depuis août 2024 (plus bas cité : 47 468 $). L’or remonte vers "
              "3 700-3 770 $ ; le dollar (DXY), à 105,31 en séance, revient vers 104,8. " + ref(4, 5, 7, 8, 11))
items += item(7, "Cognition à 78 Md$, F5 rachète Zenity", "Entrepreneuriat", "probable",
              "Le même jeudi, Cognition annonce plus de 3 Md$ levés à 78 Md$ de valorisation, Baseten 3 Md$, et F5 une acquisition "
              "de Zenity (sécurité des agents d’IA) pour environ 700 M$. " + ref(24, 25, 26))
items += item(8, "Pétrole : −5 $ sur la semaine, Ormuz en toile de fond", "Marchés", "spéculatif",
              "Le Brent traite vers 91,3-92,4 $ vendredi, en route vers une perte hebdomadaire d’environ 5 $ ; stocks américains "
              "en hausse, demande chinoise faible. Règlements non trouvés. " + ref(9, 10))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> l’accès réseau de cette session n’a pas permis "
          "d’ouvrir les pages ; les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de "
          "recherche, aucune source primaire (BLS, Fed, OpenAI, Nvidia) n’a été lue. Les marchés sont fermés ce samedi. "
          "Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la séance du vendredi", "title"),
              Spacer(0, 2),
              P("Les marchés sont fermés ce samedi 5 décembre. Les chiffres sont les clôtures du vendredi 4, sauf mention ; "
                "les niveaux de séance sont signalés comme tels.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 297,07", "−1,47 % (−108,91 pts)", "Clôture 04/12 " + ref(1, 2)],
    ["Nasdaq Composite", "24 186,78", "−2,37 % (−586,24 pts)", "Clôture 04/12 " + ref(1, 2)],
    ["Dow Jones", "50 760,79", "−0,77 % (−396,08 pts)", "Clôture 04/12 " + ref(2, 3)],
    ["Rendement du Trésor 10 ans", "5,016 %", "≈ −6 pb", "Séance 04/12 après l’emploi ; 2 ans 4,804 % " + ref(6)],
    ["Nvidia (action)", "non retenu", "−7,8 % (6 à 8 % selon l’heure)", "Clôture 04/12 selon deux comptes " + ref(1, 3)],
    ["Brent", "≈ 91,3-92,4 $", "−1,7 % en séance", "Séance 04/12, règlement non trouvé " + ref(9, 10)],
    ["Or (spot)", "≈ 3 700-3 770 $", "rebond après −2 %", "Séance 04/12, niveaux variables " + ref(7, 8)],
    ["Dollar (DXY)", "≈ 104,8", "plus haut 105,31", "Séance 04/12 " + ref(7)],
    ["Bitcoin", "< 50 000 $", "plus bas : 47 468 $", "04/12, niveaux selon sources " + ref(5, 11)],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Actions : un récit, trois indices", "sub"),
    P("Le Nasdaq perd 2,37 %, le S&amp;P 500 1,47 %, le Dow 0,77 %. Au plus bas de la séance, le Nasdaq cédait 709 points. "
      "CoreWeave (−12,2 %), Oracle (−9,4 %), AMD (−8,0 %), Broadcom (−7,8 %) et Microsoft (−3,7 %) accompagnent Nvidia. " + ref(1, 2, 3) +
      " L’indice des semi-conducteurs perd environ 6 % (6,40 % selon un compte, 5,96 % selon un autre). " + ref(2, 20) +
      " <i>La baisse est ordonnée par l’exposition à l’IA, pas par le secteur : c’est le signe d’un récit, pas d’un chiffre d’entreprise.</i> "
      + conf("probable")),
    P("Taux, dollar, or : l’emploi n’a pas calmé la Fed", "sub"),
    P("Le 10 ans cède environ 6 points de base à 5,016 % ; le dollar, monté à 105,31 (plus haut en 21 mois selon un compte), "
      "retombe vers 104,8 ; l’or, tombé de plus de 2 % avant le rapport, remonte au-dessus de 3 700 $. " + ref(6, 7, 8) +
      " Un compte indique que les paris sur la hausse de la Fed restent inchangés."),
    P("Crypto : sous 50 000 $", "sub"),
    P("Le bitcoin passe sous 50 000 $ pour la première fois depuis août 2024 ; un compte cite environ 1 Md$ de liquidations en 24 heures "
      "et un plus bas de 47 468 $ ; l’ether tourne vers 1 530 $. " + ref(5, 11, 12) +
      " Les sources divergent sur la cause : OpenAI, ou la crainte que l’informatique quantique menace le chiffrement."),
    P("Pétrole et Europe", "sub"),
    P("Le Brent recule vers 91-92 $ et perdrait environ 5 $ sur la semaine ; WTI vers 81,8-82,8 $. " + ref(9, 10) +
      " Le STOXX 600 finit à peu près stable (un compte : 656,60, −0,01 %) ; le DAX gagne 0,4 %, le CAC 40 perd 0,2 %. " + ref(13, 18) +
      " Règlements officiels non trouvés."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Une séance de 586 points sur le Nasdaq : le marché reprend le pari de l’IA", "title"),
              Spacer(0, 2),
              P("Séance du vendredi 4 décembre. Chiffres issus de sources secondaires, avec des écarts que nous "
                "signalons.", "dek"), Spacer(0, 5), mk_table,
              P("Valeurs « selon l’heure » : les comptes publiés en séance et à la clôture diffèrent ; rien n’a été estimé.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un chiffre non confirmé sur le revenu d’une entreprise non cotée a retiré 1,5 % à l’indice large. "
                       "<b>Le marché prête à l’IA des revenus futurs si précis qu’une ligne de presse suffit à les réévaluer.</b> "
                       "Objection : la semaine avait déjà beaucoup monté et la prise de bénéfices cherchait un prétexte. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour son interprétation.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["4 déc.", "Emploi américain (novembre)", "−6 000 ; chômage 4,0 % " + ref(14, 15)],
    ["9 déc.", "Fed", "Hausse de 25 pb quasi acquise ; 50 pb ≈ 7 % " + ref(14, 17)],
    ["11 déc.", "Nasdaq : résultats du rééquilibrage", "Voir éditions n° 011-012"],
    ["17 déc.", "BCE", "+25 pb vers 2,75 % jugé « prudent » par Lane " + ref(18)],
    ["18-21 déc.", "Nasdaq-100 : entrée d’Anthropic", "Dates contradictoires (édition n° 012)"],
    ["6 juin 2027", "OPEC+ : quotas 2027", "Décision renvoyée (édition n° 012)"],
], [44, 82, (FULLW - 16) / 2 - 126])

eco_cols = [
    P("États-Unis : un rapport qui se contredit", "sub"),
    P("Le rapport officiel d’emploi de novembre fait état de 6 000 emplois détruits, contre environ 90 000 attendus, et de révisions de "
      "−78 000 sur septembre et octobre. Le chômage baisse pourtant à 4,0 % : la population active se contracte plus vite que l’emploi. " +
      ref(14, 15, 16) + " Un compte l’attribue à une immigration plus faible. " + ref(15) +
      " <i>Un chômage qui baisse parce que moins de personnes cherchent du travail n’est pas un signe de santé, mais ne justifie pas non plus "
      "une baisse des taux.</i> " + conf("probable")),
    P("Fed : le dilemme des deux mandats", "sub"),
    P("Les contrats gardent une hausse de 25 pb mercredi et réduisent à 7 % (contre 14 %) la probabilité d’une hausse de 50. Un économiste "
      "cité par la presse estime que la Fed montera quand même, l’inflation dominant sa décision ; Goldman Sachs attend une hausse "
      "supplémentaire en janvier ou en mars. " + ref(14, 15, 17) + " Un titre de 24/7 Wall St. rappelle que la Fed de Kevin Warsh a "
      "déjà relevé ses taux lors d’une baisse de l’emploi."),
    P("Zone euro : inflation en reflux, BCE prudente", "sub"),
    P("L’inflation de novembre ressort à 3,7 % contre 4,0 % en octobre ; Philip Lane a jugé une hausse d’un quart de point, à 2,75 %, "
      "« prudente » pour le 17 décembre, selon un compte de presse. " + ref(18)),
    cal,
    P("Dates de la Fed et de la BCE : sources du jour ; autres dates : éditions précédentes.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Moins six mille emplois et une Fed qui monte : le marché doit choisir son mandat", "title"),
              Spacer(0, 2),
              P("Un rapport faible, une décision presque jouée : la banque centrale arbitre entre prix et emploi.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un chiffre d’emploi négatif n’a pas fait bouger la décision de la Fed : <b>c’est le signe que la banque "
                       "centrale lit d’abord l’inflation.</b> Objection : une seule publication, révisable, ne fait pas "
                       "une tendance ; les révisions de −78 000 pèsent peut-être davantage que le chiffre du mois. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Ormuz", "Attaques de pétroliers revendiquées par Téhéran ; transits qui continuent ; menaces contre des terminaux régionaux " + ref(9),
     "Un incident confirmé, ou un trafic qui retombe nettement"],
    ["Pétrole", "Brent vers 91-92 $ malgré les menaces : le marché regarde les stocks et la Chine " + ref(9, 10),
     "Un retour au-dessus de 95 $"],
    ["Puces et Chine", "Des sénateurs de camps opposés demandent la suspension de licences d’exportation de Nvidia " + ref(19),
     "Une décision du Commerce ou une enquête pénale"],
    ["Zone euro", "Inflation à 3,7 % ; BCE attendue en hausse le 17 décembre " + ref(18),
     "Un chiffre d’inflation à nouveau supérieur à 4 %"],
], [60, 196, FULLW - 256])

geo_cols = [
    P("Ormuz : des attaques, pas de choc de prix", "sub"),
    P("Un compte de presse du 4 décembre indique que l’Iran revendique deux à trois attaques de pétroliers par jour tandis que les "
      "transits se poursuivent, et que le chef d’état-major iranien, Ali Abdollahi, menace des installations énergétiques régionales. " +
      ref(9) + " HUGINN n’a pas lu l’original ; l’attribution précise est incertaine. " +
      "<i>Une menace qui ne déplace pas le prix signale que le marché estime l’offre suffisante, pas que le risque a disparu.</i> "
      + conf("spéculatif")),
    P("Puces : le Congrès resserre l’étau", "sub"),
    P("Une lettre de sénateurs des deux bords, relayée par Tom’s Hardware (date non lue), demande à Washington de suspendre les licences "
      "d’exportation de puces de Nvidia vers la Chine et ses intermédiaires, jugeant les affirmations de Jensen Huang sur l’absence de "
      "détournement contredites par la presse. " + ref(19) + " Ces demandes s’ajoutent à l’audition du 3 décembre (édition n° 012)."),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucun fait nouveau sur l’Ukraine, la Chine ou l’OPEC+ n’est ressorti des recherches du jour ; HUGINN ne comble pas le vide."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Menaces à Ormuz sans prix, lettre au Commerce sur les puces : le risque est politique avant d’être physique", "title"),
              Spacer(0, 2),
              P("Les prix montrent ce que le marché croit ; les déclarations, ce que les acteurs veulent qu’il croie.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros.", "note")]),
])

tech1 = []
tech1 += qa("1. Que rapporte-t-on sur OpenAI ?",
            "Selon le Wall Street Journal, relayé par la presse, le revenu annualisé d’OpenAI finissait novembre près de 50 Md$, à peu "
            "près au niveau d’il y a deux mois et environ 20 % sous l’objectif interne. " + ref(5, 22) +
            " HUGINN n’a lu ni l’article ni aucune déclaration d’OpenAI.")
tech1 += qa("2. Qu’est-ce que cela change pour les marchés ?",
            "Les valeurs les plus liées aux dépenses d’IA décrochent : CoreWeave −12,2 %, Oracle −9,4 %, AMD −8,0 %, Broadcom −7,8 %. " +
            ref(1, 2, 3) + " <i>OpenAI est un client, direct ou indirect, de ces fournisseurs : sa croissance fonde leurs carnets de "
            "commandes.</i>")
tech1 += qa("3. Que se passe-t-il chez Nvidia ?",
            "Semafor rapporte que le rapport trimestriel (10-Q) pourrait manquer l’échéance du 4 décembre, des conseillers y travaillant "
            "encore jeudi soir ; Nvidia n’a pas commenté. Le titre cède 6 à 8 % selon les heures. " + ref(20, 21) +
            " HUGINN ne tire aucune conclusion tant que la société se tait.")
tech1 += qa("4. Les marchés ont-ils raison de s’inquiéter ?",
            "Le revenu d’OpenAI n’est pas un résultat publié et la définition de « revenu annualisé » n’est pas auditée (voir page 9). "
            "Un trimestre plat après une croissance rapide est un signal, pas une preuve. " + conf("probable"))
tech1 += qa("5. Et le financement des acteurs de l’IA ?",
            "Le même jeudi, Cognition lève plus de 3 Md$ à 78 Md$ de valorisation, Baseten 3 Md$, et Discovery Loop clôt un tour d’amorçage de "
            "1,2 Md$. " + ref(24, 25) + " <i>Le capital continue d’affluer vers les applications et l’infrastructure pendant que le chiffre "
            "du fournisseur de modèles de référence stagne.</i>")
tech1 += qa("6. Qu’en est-il de la sécurité des agents ?",
            "F5 annonce l’acquisition de Zenity pour environ 700 M$ (jusqu’à 900 M$ selon un compte), signe d’un acheteur établi pour la "
            "sécurité des agents d’IA. " + ref(26))
tech1 += qa("7. Quelle est la fragilité du cycle ?",
            "Une demande qui progresse moins vite que les engagements d’investissement qui la précèdent. " + ref(2, 22) +
            " <i>Ce n’est pas l’usage de l’IA qui est en cause, c’est le rythme auquel il se convertit en chiffre d’affaires.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions sur le chiffre d’OpenAI, le retard de Nvidia et un marché qui reprend son souffle", "title"), Spacer(0, 2),
              P("Un seul article a suffi à renverser une semaine de gains : voici ce qu’il dit et ce qu’il ne dit pas.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le marché a réagi à un chiffre rapporté, non publié : <b>l’IA est entrée dans la phase où ses revenus, et "
                       "non plus ses promesses, fixent le prix de ses fournisseurs.</b> Objection : le chiffre vient d’une "
                       "source non nommée et les définitions de revenu varient. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour son interprétation.")),
])

deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé par "
      "Anthropic, concurrent direct d’OpenAI. HUGINN s’en tient aux faits rapportés par les sources citées et ne porte aucun jugement "
      "de valeur sur OpenAI."),
    P("Ce que l’on sait", "sub"),
    P("Le revenu annualisé d’OpenAI finissait novembre près de 50 Md$, soit une quasi-stagnation en deux mois et environ 20 % sous "
      "l’objectif interne ; le Nasdaq a perdu 2,37 % ce jour. " + ref(2, 5, 22) +
      " Un objectif inférieur de 20 % à 50 Md$ implique environ 62 Md$ (calcul de HUGINN, non issu des sources)."),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Un concurrent ou un vendeur à découvert a intérêt à faire circuler un chiffre bas ; OpenAI à le contester ou à le recadrer ; les "
      "fournisseurs de puces à le minimiser. <i>Un chiffre rapporté sans nom est une information, pas encore un fait ; le marché l’a "
      "pourtant traité comme tel.</i> " + conf("spéculatif")),
    P("Ce qui manque pour trancher", "sub"),
    P("Nous n’avons lu ni l’article d’origine, ni aucune réaction officielle d’OpenAI ou de Nvidia, ni la définition du « revenu "
      "annualisé » retenue. HUGINN ne calcule pas d’effet sur la valorisation."),
]
deep_tbl = table([
    ["Élément", "Chiffre rapporté", "Statut"],
    ["Revenu annualisé fin novembre", "≈ 50 Md$", "Presse " + ref(5, 22)],
    ["Objectif interne (écart)", "−20 % ; ≈ 62 Md$ impliqué", "Calcul HUGINN"],
    ["Nasdaq Composite 04/12", "−2,37 %", "Clôture " + ref(1, 2)],
    ["Nvidia 04/12", "−6 à −8 %", "Comptes divergents " + ref(1, 20)],
], [86, 76, (FULLW - 16) / 2 - 162])
deep2 = [deep_tbl,
         P("Chiffres rapportés par la presse ; aucune publication officielle n’a été lue.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Pause</b> : un palier saisonnier ou commercial, la croissance repart au premier trimestre. " + conf("spéculatif")),
         P("<b>B. Plafond</b> : la demande grand public sature et les ventes aux entreprises sont plus lentes que prévu. " + conf("spéculatif")),
         P("<b>C. Définition</b> : le débat porte sur la mesure (revenu annualisé, abonnements, usage), pas sur la demande. " + conf("probable")),
         P("<i>À surveiller : un démenti ou une confirmation d’OpenAI, le rapport de Nvidia, les prochains tours de financement.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("OpenAI à 50 milliards : quand un revenu annualisé devient un indice boursier", "title"),
              Spacer(0, 2),
              P("Ce qui compte n’est pas le chiffre en lui-même mais la rapidité avec laquelle le marché l’a cru.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Les sources s’accordent sur le chiffre et sur l’écart avec l’objectif ; elles divergent sur la cause de la "
                       "chute. <b>Ce qui est établi, c’est la réaction du marché ; ce qui ne l’est pas, c’est la réalité "
                       "commerciale qu’elle suppose.</b> Objection : si le chiffre est exact, le marché a peut-être enfin lu ce "
                       "qu’il évitait de lire. " + conf("probable") + " pour la réaction ; " + conf("spéculatif") +
                       " pour sa cause.")),
])

opp_rows = [
    opp("Verdict", "Une piste mérite un test à bas coût ; aucune n’est encore une opportunité établie. HUGINN détaille ce qu’il a retenu et ce qu’il a écarté."),
    opp("Piste 1", "Gouvernance et sécurité des agents d’IA pour entreprises de taille intermédiaire. F5 achète Zenity pour environ 700 M$ : "
        "un acheteur établi valide la catégorie. " + ref(26) + " Mais les grands éditeurs de sécurité s’y positionnent ; la niche "
        "viable est celle des ETI européennes sans équipe dédiée. Retenue pour test."),
    opp("Piste 2", "Outils de suivi de dépenses d’IA (FinOps de l’IA). La stagnation rapportée d’OpenAI, avec des financements toujours "
        "abondants, crée un besoin de mesurer le rendement des dépenses. " + ref(22, 24) + " Écartée : nous n’avons aucune donnée sur le "
        "budget des acheteurs et les clouds proposent déjà ces tableaux de bord."),
    opp("Piste 3", "Assurance du risque de retard de rapports financiers. Le retard possible du 10-Q de Nvidia est un signal. " + ref(20) +
        " Écartée : un seul cas, aucun produit identifiable."),
    opp("Ce qui changerait", "Une obligation réglementaire sur l’audit des agents ; deux achats d’ETI documentés ; un appel d’offres public."),
    opp("Prochain test", "Interroger quinze responsables sécurité d’ETI européennes sur leur usage d’agents et leur budget. "
        "Critère d’arrêt : moins de cinq prêts à payer un pilote."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Sécurité des agents d’IA : un rachat à 700 M$ valide la catégorie, pas la niche", "title"),
              Spacer(0, 2),
              P("Un grand acheteur qui rachète une jeune pousse prouve l’existence d’un marché ; il ne dit pas où se trouve la place d’un nouvel entrant.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un rachat est une preuve de besoin, pas de rentabilité. "
                       "<b>Tant qu’aucun acheteur intermédiaire ne paie, la sécurité des agents reste une option.</b> "
                       + conf("probable") + " pour cette lecture ; " + conf("spéculatif") +
                       " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>revenu annualisé</b> (<i>annualized run rate</i>) est le revenu d’une période courte, souvent un mois, multiplié pour "
      "représenter une année : un mois à 4,17 Md$ donne 50 Md$. Ce n’est ni un chiffre d’affaires comptable ni un résultat audité."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Un revenu annualisé proche de 50 Md$ pour OpenAI, rapporté comme 20 % sous l’objectif, a fait perdre 2,37 % au Nasdaq. " +
      ref(2, 5, 22) + " Le chiffre est plus facile à produire et à contester que le revenu comptable."),
    P("Un exemple chiffré", "sub"),
    P("Une société vend 4 M$ en décembre, mois de pointe, puis 2 M$ par mois ensuite. Son revenu annualisé de décembre est de 48 M$, "
      "son revenu réel de l’année de 26 M$. Exemple pédagogique de HUGINN, non issu des marchés."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas si la croissance ralentit durablement, ni comment sont comptés les contrats pluriannuels ou l’usage facturé. "
      "Chaque entreprise choisit sa mesure."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas l’indice pondéré (4 décembre), ni l’effet d’indexation (3 décembre), ni le taux neutre (2 décembre), ni "
      "la prime de terme (1er décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– La période de base : un mois, un trimestre ou un pic.", "bodyl"),
    P("– L’écart avec le revenu comptable publié.", "bodyl"),
    P("– La définition donnée dans les documents officiels.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le revenu annualisé : une photographie multipliée par douze", "title"),
              Spacer(0, 2),
              P("Pourquoi un chiffre non audité peut déplacer un indice de 586 points.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un revenu annualisé est une extrapolation avant d’être une mesure : "
                       "<b>le chiffre dépend du mois qu’on a choisi de multiplier.</b> C’est la grille de lecture pour "
                       "les titres du type « revenu à 50 milliards ».", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un récit peut faire plus qu’un chiffre : Nasdaq −2,37 % sur une information non confirmée. " + ref(1, 2, 22), "bodyl"),
    P("– La Fed lit l’inflation avant l’emploi : −6 000 postes, hausse maintenue. " + ref(14, 17), "bodyl"),
    P("– L’IA se finance encore : Cognition et Baseten lèvent plus de 6 Md$ le même jour. " + ref(24, 25), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Lundi 7 : réaction à la séance de vendredi ; mercredi 9 : Fed. " + ref(14, 17)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17, Nasdaq-100 les 18-21 (édition n° 012), rapport de Nvidia. " + ref(18, 20)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une confirmation du chiffre d’OpenAI qui étend la baisse. " + conf("spéculatif"), "bodyl"),
    P("– Un rapport de Nvidia reporté ou assorti de réserves. " + ref(20) + " " + conf("spéculatif"), "bodyl"),
    P("– Une Fed plus ferme que prévu face à un emploi faible. " + ref(14) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un démenti d’OpenAI ou un rebond des commandes de puces. " + ref(22), "bodyl"),
    P("– Un 10 ans durablement sous 5 % pour les valeurs de croissance. " + ref(6), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le bitcoin autour de 50 000 $. " + ref(5, 11), "bodyl"),
    P("– Les menaces à Ormuz face au prix du Brent. " + ref(9), "bodyl"),
    P("– Le financement des applications d’IA. " + ref(24), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Rebond", "Démenti d’OpenAI, rapport de Nvidia publié sans réserve",
     "Retour d’une partie de la baisse ; Fed +25 pb le 9"],
    ["B. Consolidation", "Pas de nouvelle information, Fed conforme",
     "Nasdaq sans direction ; 10 ans autour de 5 %"],
    ["C. Rechute", "Confirmation du chiffre ou report du rapport de Nvidia",
     "Poursuite de la vente de l’IA ; bitcoin sous 47 000 $"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où un revenu, un rapport trimestriel et une banque centrale décident de ce que vaut le pari de l’IA.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché doute. "
               "<b>Si le chiffre d’OpenAI tient, la baisse de vendredi n’est que le début d’une révision des revenus de l’IA ; "
               "s’il est démenti, elle n’aura été qu’un mouvement de nerfs.</b> Objection : les deux lectures sont compatibles "
               "avec le même prix. " + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "US stocks plunge on Friday as AI sell-off wipes out the week’s gains; Nvidia drops 7.8%", "N Globe News", "04/12/2026",
        "https://nglobenews.com/en/article/us-stocks-close-dec4-ai-selloff-wipes-week-gains-2026-12-04", "secondaire"),
    src(2, "Nasdaq Falls 586.24 Points as Chip Stocks Tumble 6.40 Percent on the OpenAI and Nvidia Reports", "The Daily Letter",
        "04/12/2026 (date non lue)",
        "https://dailyletter.us/story/nasdaq-falls-586-24-points-chip-stocks-tumble-6-40-percent-openai-nvidia-reports", "secondaire"),
    src(3, "Dow Drops 396 Points to 50,761 and Nasdaq Sinks 2.4% as Nvidia Plunges 8% and AI Stocks Wipe Out the Week’s Gains",
        "cbnc.com (sans lien avec CNBC)", "04/12/2026 (date non lue)",
        "https://cbnc.com/dow-drops-396-points-50761-nasdaq-sinks-nvidia-plunges-ai-stocks-wipe-out-week/", "secondaire"),
    src(4, "Stock market today: Dow, S&amp;P 500, Nasdaq sink as AI sell-off deepens, bitcoin falls below $50K", "Yahoo Finance",
        "04/12/2026",
        "https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html",
        "secondaire"),
    src(5, "Evening digest: OpenAI revenue concerns deepen, Bitcoin falls below $50K", "Invezz", "04/12/2026",
        "https://invezz.com/news/2026/12/04/evening-digest-openai-revenue-concerns-deepen-bitcoin-falls-below-50k/", "secondaire"),
    src(6, "10-year Treasury yield slides after unexpected November decline in jobs", "CNBC", "04/12/2026",
        "https://www.cnbc.com/2026/12/04/treasury-yields-bonds-fed.html", "secondaire"),
    src(7, "Gold rallies as US payrolls shrink, Fed hawkish bets unchanged", "FXStreet", "04/12/2026",
        "https://www.fxstreet.com/news/gold-rallies-as-us-payrolls-shrink-fed-hawkish-bets-unchanged-202612041727", "secondaire"),
    src(8, "Gold pares losses sharply after weak US jobs data eases higher-rate worries", "MarketScreener", "04/12/2026 (date non lue)",
        "https://www.marketscreener.com/news/gold-pares-losses-sharply-after-weak-us-jobs-data-eases-higher-rate-worries-ce7851d2dd8af226",
        "secondaire"),
    src(9, "Oil Prices Slide Toward $5 Weekly Loss as Demand Fears Outweigh Hormuz Risks", "FinScans", "04/12/2026",
        "https://finscans.com/news/2026/12/04/oil-prices-slide-toward-5-weekly-loss-as-demand-fears", "secondaire"),
    src(10, "Brent Crude Falls 4% Weekly to $91.39: Oil Price Outlook", "HDFC Sky", "date non lue (chiffres contradictoires)",
        "https://hdfcsky.com/news/brent-crude-falls-4percent-to-91-39-as-3-3-million-barrel-us-inventory-build-counters-hormuz-attacks",
        "secondaire"),
    src(11, "AI Sell-Off Sinks Nasdaq 2.4% as Bitcoin Falls Below $50,000", "HNGN", "04/12/2026",
        "https://www.hngn.com/articles/274050/20261204/ai-sell-off-sinks-nasdaq-24-bitcoin-falls-below-50000.htm", "secondaire"),
    src(12, "ETH Slides Toward $1,530 as OpenAI Revenue Scare Hits AI Stocks and Bitcoin Tests $50K", "CoinAlert", "04/12/2026",
        "https://coinalertnews.com/news/2026/12/04/eth-slides-openai-bitcoin-50k", "secondaire"),
    src(13, "European Stocks Close Mostly Higher as Tech Dips", "Wisevoter", "04/12/2026",
        "https://wisevoter.com/world/2026/12/04/european-stocks-close-higher-tech-dips-us-payrolls-fall", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(14, "Jobs market hits the brakes with ‘shocking’ 6,000 drop in November, clouding the picture for the Fed", "CNBC",
        "04/12/2026", "https://cnbc.com/2026/12/04/jobs-report-november-2026-.html", "secondaire"),
    src(15, "Instant View: Soft November jobs report complicates Fed math", "Reuters via Investing.com", "04/12/2026 (date non lue)",
        "https://www.investing.com/news/economic-indicators/instant-view-soft-november-jobs-report-complicates-fed-math-5067510",
        "secondaire"),
    src(16, "Jobs Report Today Shows the U.S. Lost 6,000 Jobs in November. The Last Time Payrolls Fell, Kevin Warsh’s Fed Raised Rates Anyway",
        "24/7 Wall St.", "04/12/2026",
        "https://247wallst.com/investing/2026/12/04/jobs-report-today-shows-the-u-s-lost-6000-jobs-in-november-the-last-time-payrolls-fell-kevin-warshs-fed-raised-rates-anyway/",
        "secondaire"),
    src(17, "Soft November Jobs Tilt Fed Toward 0.25% Hike", "Briefs", "04/12/2026 (date non lue)",
        "https://www.briefs.co/news/soft-november-payrolls-tilt-fed-odds-toward-a-quarter-point/", "secondaire"),
    src(18, "European shares close a solid week flat amid AI doubts", "Finwire", "04/12/2026 (date non lue)",
        "https://finwire.io/news/stock-markets-news/european-shares-close-a-solid-week-flat-amid-ai-doubts", "secondaire"),
]))
G.append(("Géopolitique", [
    src(19, "US senators want to suspend Nvidia AI chip export licenses to China and its intermediaries", "Tom’s Hardware",
        "date non lue", "https://www.tomshardware.com/tech-industry/us-senators-want-to-suspend-nvidia-ai-chip-export-licenses-to-china-and-its-intermediaries-bipartisan-letter-to-commerce-dept-says-that-huangs-claims-of-no-chip-diversion-were-contradicted-by-reporting-available",
        "secondaire", reconstructed=True),
]))
G.append(("Technologie et IA", [
    src(20, "Nvidia falls as it’s expected to delay 10-Q filing: report", "Seeking Alpha", "04/12/2026 (date non lue)",
        "https://seekingalpha.com/news/4679532-nvidia-falls-as-its-expected-to-delay-10-q-filing-report", "secondaire"),
    src(21, "Nvidia Stock Tumbles Amid 10-Q Filing Delay Reports", "Benzinga", "04/12/2026",
        "https://www.benzinga.com/trading-ideas/movers/26/12/63881120/nvidia-stock-tumbles-amid-10-q-filing-delay-reports", "secondaire"),
    src(22, "OpenAI Revenue Stalls at $50 Billion, Missing Target", "Newsy Today", "04/12/2026 (date non lue)",
        "https://www.newsy-today.com/openai-revenue-stalls-at-50-billion-missing-target/", "secondaire"),
    src(23, "US stocks slide as AI sell-off deepens on OpenAI revenue concerns", "Malay Mail", "05/12/2026",
        "https://www.malaymail.com/news/money/2026/12/05/us-stocks-slide-as-ai-sell-off-deepens-on-openai-revenue-concerns/246021",
        "secondaire"),
    src(24, "AI Coding Startup Cognition Valued at $78 Billion in New Round", "Bloomberg", "03/12/2026",
        "https://www.bloomberg.com/news/articles/2026-12-03/ai-coding-startup-cognition-valued-at-78-billion-in-new-round",
        "secondaire"),
    src(25, "Startup Funding News Today, December 4, 2026: Cognition, Baseten, Gestala, Pangram, Panthalassa &amp; More",
        "Tech Startups", "04/12/2026",
        "https://techstartups.com/2026/12/04/startup-funding-news-today-december-4-2026-cognition-baseten-gestala-pangram-panthalassa-more/",
        "secondaire"),
    src(26, "F5 Bets $700 Million on AI Agent Security With Zenity Deal", "SecurityWeek", "03/12/2026 (date non lue)",
        "https://securityweek.com/f5-bets-700-million-on-ai-agent-security-with-zenity-deal", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 5 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : pages non ouvertes (accès réseau restreint), faits tirés d’extraits ; aucun règlement officiel du Brent, "
             "pas de document du BLS ni d’OpenAI lu ; écarts signalés sur Nvidia (6 à 8 %), l’or, le Brent, le bitcoin ; la source n° 3 "
             "est un site sans lien avec CNBC. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
