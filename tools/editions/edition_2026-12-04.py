"""HUGINN Daily Brief — édition n° 012, vendredi 4 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-04.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Vendredi 4 décembre 2026"
ED = "Édition n° 012"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "012")

HEADLINE = ("Le Dow perd 0,2 % et met fin à sept hausses, Nvidia cède 0,8 % après Huang, "
            "le Brent recule à 92,94 $")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées aux clôtures du 03/12/2026 ; rapport sur l’emploi américain du 04/12 non encore lu",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Jeudi, le Dow Jones a perdu 0,2 % après sept séances de hausse, tandis que le S&amp;P 500 (+0,06 %) et le Nasdaq "
         "(+0,3 %) gagnaient peu, dans une séance portée par la cybersécurité. Jensen Huang a été interrogé près de "
         "trois heures et demie par le Sénat ; Nvidia a fini en baisse de 0,8 % selon la plupart des comptes. Le Brent a "
         "reculé de 2,5 % à 92,94 $ sur des stocks américains en hausse, et le rapport sur l’emploi tombe ce vendredi."),
    chart=dict(
        title="Variation des marchés jeudi 3 décembre 2026",
        note=("Clôtures et règlements du 03/12. Brent (février) et WTI (janvier) : règlements ; Nvidia : −0,81 % selon un "
              "compte, −3 % selon un autre (écart non réglé). Or, 10 ans et bitcoin : niveaux du jour non relevés. "
              "Pas de photographie."),
        bars=[("WTI", -3.0, RED), ("Brent", -2.5, RED), ("Nvidia", -0.8, RED), ("Dow Jones", -0.2, RED),
              ("S&P 500", 0.06, RED), ("Nasdaq Composite", 0.3, RED)],
        xmin=-4, xmax=2, step=2),
    big=dict(value="92,94 $",
             label="le baril de Brent (février) au règlement de jeudi 3 décembre, en baisse de 2,39 $",
             note="Règlement relevé dans une dépêche relayée par la presse ; certains sites donnent 93,24 $ en séance."),
    stories=[
        ("Huang trois heures et demie devant le Sénat",
         "Il nie toute violation, admet des puces retrouvées en Chine et annonce un directeur de la conformité."),
        ("Le Dow met fin à sept hausses",
         "−0,20 % à 51 156,87 ; Salesforce (−4,93 %) pèse ; le S&amp;P 500 gagne 0,06 %."),
        ("Pétrole : stocks en hausse, Ormuz à 53 %",
         "Production américaine record ; le trafic d’Ormuz ne retrouve que 53 % de son niveau d’avant-guerre."),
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
items += item(1, "Wall Street : le Dow décroche, l’indice large tient", "Marchés", "probable",
              "Jeudi, le Dow Jones perd 100,45 points (−0,20 %), à 51 156,87, et voit s’arrêter une série de sept hausses ; le S&amp;P 500 "
              "gagne 4,72 points (+0,06 %), à 7 405,98, et le Nasdaq Composite 84,01 points (+0,34 %), à 24 773,02. " + ref(1, 2) +
              " <i>Un indice large stable sous un Dow en repli : la rotation de la veille s’est interrompue sans s’inverser.</i>")
items += item(2, "Fed : une hausse de 25 pb presque acquise, l’emploi décide", "Économie", "probable",
              "Les contrats à terme donnent environ 92 % de probabilité à une hausse d’un quart de point le 9 décembre ; le 10 ans "
              "terminait mercredi près de 5,07 %. Le rapport sur l’emploi de novembre est attendu ce vendredi, consensus à 90 000 "
              "créations après 165 000 en octobre, chômage à 4,1 %. " + ref(5, 6, 8))
items += item(3, "Huang au Sénat : « non », mais des puces en Chine", "Technologie", "confirmé",
              "Après près de trois heures et demie, Huang répond « no sir » quand on lui demande s’il pense que Nvidia a violé "
              "les contrôles à l’exportation, reconnaît un cas de puces retrouvées en Chine et annonce un directeur de la "
              "conformité et un comité du conseil. Warren l’accuse d’avoir menti ; Gallego dit croire à des délits. " + ref(17, 18, 19, 22))
items += item(4, "Nvidia −0,8 %, loin des −3 % de la veille", "Technologie", "probable",
              "Selon deux comptes, le titre finit à 150,49 $ (−0,81 %) après avoir brièvement effacé sa baisse ; un autre site "
              "parle de −3 % vers 147 $. HUGINN retient −0,81 % et signale l’écart. " + ref(2, 3, 6))
items += item(5, "Pétrole : −2,5 %, stocks et production record", "Marchés", "probable",
              "Brent (février) à 92,94 $ (−2,39 $), WTI (janvier) à 84,36 $ (−2,63 $), après deux séances de hausse ; les stocks "
              "américains de brut montent de 3,3 millions de barils, quatrième hausse hebdomadaire. " + ref(12, 13))
items += item(6, "OPEC+ : les quotas 2027 renvoyés au 6 juin", "Géopolitique", "probable",
              "Réunie le 29 novembre, l’OPEC+ garde ses objectifs actuels et renvoie ses décisions de 2027 à juin, l’Irak contestant "
              "l’estimation de sa capacité (4,9 Mb/j). " + ref(10, 11))
items += item(7, "Anthropic : Nasdaq-100 le 21 décembre ? Calendrier contesté", "Technologie", "spéculatif",
              "Bloomberg, relayé par un site, voit l’entrée au Nasdaq-100 le 21 décembre ; JPMorgan chiffre les achats indiciels à "
              "environ 12,7 Md$ ; un autre compte donne un effet le 18. " + ref(24, 25) +
              " <i>Voir page 7 pour la mention de conflit d’intérêts.</i>")
items += item(8, "Bitcoin à un plus bas de deux ans, cybersécurité en hausse", "Marchés", "probable",
              "Un titre de BNN Bloomberg du 3 décembre parle d’un bitcoin à un plus bas de deux ans ; le niveau n’est pas lu. "
              "Les valeurs de la cybersécurité et du quantique montent (D-Wave +13 %) après un avertissement de la NSA. " + ref(4, 26))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> l’accès réseau de cette session n’a pas permis "
          "d’ouvrir les pages ; les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de "
          "recherche. Le rapport sur l’emploi du 4 décembre n’a pas été trouvé ; aucune source n’a été ouverte. "
          "Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la journée", "title"),
              Spacer(0, 2),
              P("Les marchés américains ont clôturé jeudi 3 décembre. Les chiffres sont des clôtures ou règlements du "
                "03/12, sauf mention ; le vendredi 4 est à peine entamé.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 405,98", "+0,06 % (+4,72 pts)", "Clôture 03/12 " + ref(1, 2)],
    ["Nasdaq Composite", "24 773,02", "+0,34 % (+84,01 pts)", "Clôture 03/12 " + ref(1, 2)],
    ["Dow Jones", "51 156,87", "−0,20 % (−100,45 pts)", "Clôture 03/12 ; fin de sept hausses " + ref(1, 2)],
    ["Rendement du Trésor 10 ans", "≈ 5,07 %", "non relevée", "Clôture 02/12 (mercredi) ; 30 ans 5,41 % en séance jeudi " + ref(6)],
    ["Nvidia (action)", "150,49 $", "−0,81 %", "Clôture 03/12 ; un autre compte : −3 % vers 147 $ " + ref(2, 6)],
    ["Brent (février)", "92,94 $", "−2,5 % (−2,39 $)", "Règlement 03/12 " + ref(12)],
    ["WTI (janvier)", "84,36 $", "−3,0 % (−2,63 $)", "Règlement 03/12 " + ref(12, 13)],
    ["Bitcoin", "non relevé", "plus bas de 2 ans", "Titre du 03/12, niveau non lu " + ref(4)],
    ["Or, dollar", "non relevés", "—", "Aucune valeur du 03/12 trouvée"],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Actions : l’indice large tient, le Dow lâche", "sub"),
    P("Le Dow Jones perd 0,20 % et voit s’arrêter sa série de sept hausses ; Salesforce, en baisse de 4,93 %, pèse sur un indice pondéré "
      "par les cours. Le S&amp;P 500 et le Nasdaq gagnent peu, soutenus par la cybersécurité. " + ref(1, 2, 3) +
      " <i>Un Dow qui recule à cause d’une seule valeur ne dit rien de l’ensemble : c’est l’objet du concept de la page 9.</i> "
      + conf("probable")),
    P("Taux : le 5 % comme plafond psychologique", "sub"),
    P("Le 10 ans terminait mercredi près de 5,07 % et le 30 ans touchait 5,41 % en séance jeudi ; les contrats donnent environ "
      "92 % de chances à une hausse de 25 points de base de la Fed le 9 décembre. " + ref(5, 6) +
      " Nous n’avons pas la clôture du 10 ans du 3 décembre."),
    P("Pétrole : le stock gagne contre la peur", "sub"),
    P("Le Brent perd 2,5 % à 92,94 $ et le WTI 3 % à 84,36 $ : production américaine record, quatrième hausse hebdomadaire des "
      "stocks (+3,3 millions de barils contre une petite baisse attendue). " + ref(12, 13) + " Le Brent avait perdu près de "
      "19 % en novembre, après avoir dépassé 110 $ en octobre. " + ref(14) +
      " <i>La veille, le marché payait la prime de risque ; jeudi, il a payé le baril.</i> " + conf("probable")),
    P("Ce que nous ne savons pas", "sub"),
    P("Le niveau du bitcoin, de l’or, du dollar et la clôture du 10 ans du 3 décembre ne sont pas ressortis de nos recherches ; "
      "HUGINN laisse la case vide."),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Le Dow se replie, le pétrole cède 2,5 % : la veille de l’emploi, personne ne s’engage", "title"),
              Spacer(0, 2),
              P("Séance du jeudi 3 décembre. Chiffres issus de sources secondaires, avec des écarts que nous "
                "signalons.", "dek"), Spacer(0, 5), mk_table,
              P("Les niveaux « non relevés » n’ont pas été trouvés ; rien n’a été estimé.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Deux séances de suite, le marché a fait une chose et son contraire : le pétrole monte mercredi malgré des "
                       "stocks en hausse, baisse jeudi à cause d’eux. <b>Sans chiffre décisif sur l’emploi ni décision de la Fed, "
                       "les prix oscillent autour de récits.</b> Objection : l’écart entre S&amp;P 500 et Dow n’est peut-être que "
                       "le poids de Salesforce. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour son interprétation.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["4 déc.", "Emploi américain (novembre)", "Consensus 90 000 ; chômage 4,1 % (octobre : 165 000)"],
    ["9 déc.", "Fed", "Hausse de 25 pb à environ 92 % (contrats)"],
    ["11 déc.", "Nasdaq : résultats du rééquilibrage", "Un compte ; Russell : voir édition n° 011"],
    ["17 déc.", "BCE", "Hausse de 25 pb très attendue (édition n° 010)"],
    ["18-21 déc.", "Nasdaq-100 : effet de l’entrée d’Anthropic", "Dates contradictoires " + ref(24)],
    ["6 juin 2027", "OPEC+ : quotas 2027", "Décision renvoyée " + ref(10)],
], [44, 82, (FULLW - 16) / 2 - 126])

eco_cols = [
    P("États-Unis : l’emploi avant la Fed", "sub"),
    P("Le rapport officiel sur l’emploi de novembre est publié ce vendredi 4 décembre. Le consensus est de 90 000 créations après "
      "165 000 en octobre, chômage attendu à 4,1 %, dans une fourchette de 4,1 à 4,3 % depuis mars. " + ref(6, 8, 9) +
      " HUGINN n’a pas encore lu le chiffre ; cette édition est bouclée avant."),
    P("<i>Un chiffre bien au-dessus de 90 000 renforce la hausse du 9 ; un chiffre faible la met en doute, mais l’inflation "
      "reste ce que la Fed regarde.</i> " + conf("spéculatif"), "bodyi"),
    P("Énergie : l’OPEC+ gagne du temps", "sub"),
    P("Le 29 novembre, l’OPEC+ a gardé ses objectifs et renvoyé les quotas de 2027 au 6 juin, l’Irak contestant l’estimation de "
      "sa capacité à 4,9 millions de barils par jour. " + ref(10, 11) + " Les Émirats arabes unis ont quitté l’OPEC et l’OPEC+ "
      "le 1er mai 2026. " + ref(10) + " <i>Un cartel qui ne sait pas mesurer ses capacités ne peut pas défendre un prix.</i>"),
    P("Zone euro : le contexte", "sub"),
    P("L’estimation d’Eurostat de l’inflation de novembre (3,7 % contre 4,0 %) a été présentée dans l’édition n° 010. Un Brent "
      "sous 93 $ aide, mais il reste loin de ses niveaux d’avant-guerre."),
    cal,
    P("Les dates de la Fed et de la BCE proviennent de nos éditions précédentes ; les autres, des sources du jour.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Emploi, Fed, OPEC+ : tout dépend de ce que dira le chiffre de ce matin", "title"),
              Spacer(0, 2),
              P("Un rapport attendu, une décision presque jouée et un cartel qui repousse ses choix.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une Fed qui monte ses taux à 92 % de probabilité et un cartel qui repousse six mois : <b>les deux "
                       "grands décideurs de l’énergie et du crédit gagnent du temps, c’est le marché qui prend le risque.</b> "
                       "Objection : la hausse du 9 est déjà dans les prix, un chiffre moyen ne changerait rien. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la durée.")),
])

geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Ormuz", "Trafic à 53 % de son niveau d’avant-guerre (semaine au 1er déc.) ; attaques de pétroliers " + ref(12, 15),
     "Un retour du trafic au-dessus de 70 %, ou une attaque confirmée"],
    ["Blocus américain", "Téhéran vise « tous les moyens » contre le blocus ; ses efforts de contournement jugés insuffisants " + ref(15, 16),
     "Une réponse de Washington ou une reprise de pourparlers"],
    ["Puces et Chine", "Huang entendu au Sénat ; briefing classifié demandé à la Chambre la semaine prochaine " + ref(17, 19),
     "Une règle d’exportation plus dure ou une enquête pénale"],
    ["OPEC+", "Quotas 2027 renvoyés au 6 juin ; Irak conteste " + ref(10, 11),
     "Un retrait de plus ou une réunion extraordinaire"],
], [60, 196, FULLW - 256])

geo_cols = [
    P("Ormuz : le trafic comme thermomètre", "sub"),
    P("Selon Kpler, les passages d’Ormuz atteignaient 53 % de leur volume d’avant-guerre pendant la semaine close le 1er décembre. " +
      ref(12) + " Al Jazeera notait le 24 novembre un trafic pétrolier en baisse d’environ 40 % et une hausse du coût du blocus. " + ref(15) +
      " Les attaques de pétroliers se sont poursuivies jeudi mais ont limité la baisse du prix plutôt que de la renverser. " + ref(13)),
    P("Le blocus, des deux côtés", "sub"),
    P("Les efforts de l’Iran pour compenser le blocus naval américain « restent insuffisants », selon des économistes cités par "
      "Iran International. " + ref(16) + " <i>La pression économique et l’escalade navale progressent ensemble ; aucun camp ne "
      "montre qu’il veut parler avant l’autre.</i> " + conf("spéculatif")),
    P("Puces : le Congrès élargit l’enquête", "sub"),
    P("La commission du renseignement de la Chambre a demandé à Huang un briefing classifié la semaine prochaine ; le secrétaire "
      "au Commerce, Howard Lutnick, doit témoigner publiquement devant la commission bancaire du Sénat (date non lue). " + ref(19, 22)),
    P("Ce que nous n’avons pas trouvé", "sub"),
    P("Aucune réponse de Washington au blocus et aucun fait nouveau sur l’Espagne, l’Ukraine ou la Chine ne sont ressortis de "
      "nos recherches du jour."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Ormuz à 53 %, quotas reportés, puces sous enquête : l’énergie et la technologie suivent le même calendrier", "title"),
              Spacer(0, 2),
              P("Les mesures chiffrées (trafic, quotas) disent plus que les récits des camps.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros.", "note")]),
])

tech1 = []
tech1 += qa("1. Qu’a dit Huang au Sénat ?",
            "Au bout d’environ trois heures et demie, il a répondu « no sir » quand on lui demandait s’il croyait que Nvidia avait "
            "violé les lois sur l’exportation. Il a reconnu un cas de puces retrouvées en Chine et dit croire que des ordinateurs "
            "sont passés en contrebande avec des puces de Nvidia. " + ref(17, 19, 23))
tech1 += qa("2. Quelles mesures annonce Nvidia ?",
            "Un directeur de la conformité rendant compte à Huang et au conseil, un comité du conseil sur la sécurité nationale et "
            "les contrôles à l’exportation, et un travail avec le gouvernement pour « identifier les fuites ». " + ref(18, 22))
tech1 += qa("3. Que lui reprochent les élus ?",
            "Elizabeth Warren dit que Huang a menti à l’opinion, aux investisseurs et aux régulateurs ; Ruben Gallego dit croire qu’il a "
            "commis des délits ; une version révisée du témoignage omettrait la phrase affirmant une conformité totale. " + ref(17, 19) +
            " Nvidia répond que Huang a affirmé sa conformité. Ce sont des déclarations d’élus et d’entreprise ; HUGINN n’a lu "
            "aucun jugement.")
tech1 += qa("4. Comment le marché a-t-il réagi ?",
            "Nvidia finit à 150,49 $ (−0,81 %) selon deux comptes, après avoir brièvement effacé sa baisse ; un autre site cite "
            "−3 % vers 147 $. " + ref(2, 3, 6) + " <i>Après −3 % la veille, un marché qui n’ajoute rien à l’audition traite déjà "
            "ce risque comme connu.</i>")
tech1 += qa("5. Et la cybersécurité ?",
            "Les valeurs de la cybersécurité et du quantique montent jeudi, D-Wave de 13 %, après un avertissement de la NSA sur les "
            "découvertes des modèles d’IA de pointe et le chiffrement. " + ref(3, 26) +
            " HUGINN n’a pas lu l’avertissement lui-même.")
tech1 += qa("6. Que se passe-t-il pour Anthropic en Bourse ?",
            "Introduite à 83 $ le 18 novembre, l’action a été très volatile. JPMorgan estime à environ 12,7 Md$ les achats des fonds "
            "indiciels après une entrée au Nasdaq-100 ; la date varie (le 21 décembre selon Bloomberg, effet le 18 selon un autre "
            "compte). " + ref(24, 25))
tech1 += qa("7. Quelle est la fragilité du cycle ?",
            "Des valorisations qui reposent sur des puces rares, des règles d’exportation incertaines et un financement par "
            "les marchés ; le bitcoin à un plus bas de deux ans y a vu un signe de crainte. " + ref(4) +
            " <i>Ce n’est pas la demande d’IA qui est en cause, c’est tout ce qui doit tenir autour d’elle.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions sur Huang au Sénat, la conformité de Nvidia et une IA jugée par le Congrès", "title"), Spacer(0, 2),
              P("Après les huis clos, l’audition publique : Nvidia promet de la traçabilité plutôt que des aveux.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Huang nie la faute mais annonce un directeur de la conformité : <b>c’est la reconnaissance qu’un fabricant "
                       "de puces doit désormais prouver où vont ses produits.</b> Objection : l’audience est politique et les "
                       "élus de camps opposés tirent des conclusions contraires. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour son interprétation.")),
])

deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé "
      "par Anthropic. Anthropic est ici le sujet de l’analyse : le lien est direct. HUGINN s’en tient aux faits "
      "rapportés par les sources citées et ne porte aucun jugement sur la valeur du titre."),
    P("Ce que l’on sait", "sub"),
    P("Anthropic a fixé le prix de son introduction à 83 $ le 18 novembre et le titre a clôturé à 91,88 $ un vendredi, puis a "
      "reculé de 6,5 % un 24 novembre. " + ref(24, 25) + " Selon Bloomberg, relayé par StockAnalysis, la société entrerait au "
      "Nasdaq-100 à l’ouverture du 21 décembre en vertu d’une règle d’entrée rapide ; JPMorgan estime à 12,7 Md$ les achats "
      "des fonds indiciels et anticipe un poids limité par le petit flottant. " + ref(24, 25) +
      " Un autre compte donne les résultats du rééquilibrage le 11 et un effet le 18 ; Nasdaq n’avait rien confirmé à la dernière information."),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les banques qui chiffrent les flux ont intérêt à une estimation spectaculaire ; les fournisseurs d’ETF, à un récit "
      "d’entrée rapide. <i>Une estimation de flux est un argument de vente avant d’être un fait ; la règle de l’indice, "
      "elle, est publique et vérifiable.</i> " + conf("spéculatif")),
    P("Ce qui manque pour trancher", "sub"),
    P("Nous n’avons lu ni la règle d’entrée rapide du Nasdaq, ni l’annonce officielle, ni le flottant. HUGINN ne calcule pas "
      "l’effet de prix."),
]
deep_tbl = table([
    ["Date", "Événement", "Statut"],
    ["18 nov.", "Prix d’introduction : 83 $", "Rapporté " + ref(25)],
    ["11 déc.", "Résultats du rééquilibrage du Nasdaq", "Un compte " + ref(24)],
    ["18 déc.", "Effet selon un autre compte", "Contradictoire " + ref(24)],
    ["21 déc.", "Entrée rapide au Nasdaq-100", "Bloomberg, non confirmé " + ref(24)],
], [34, 104, (FULLW - 16) / 2 - 138])
deep2 = [deep_tbl,
         P("Dates rapportées par la presse ; aucune annonce officielle n’a été lue.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Absorption</b> : le flux de 12,7 Md$ est absorbé sans effet notable. " + conf("probable")),
         P("<b>B. Squeeze</b> : un flottant réduit fait monter le titre avant la date. " + conf("spéculatif")),
         P("<b>C. Report</b> : le Nasdaq ne confirme pas la date et le calendrier glisse. " + conf("spéculatif")),
         P("<i>Indicateurs à suivre : l’annonce du 11 décembre, les volumes du 18 au 21 décembre.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Anthropic et le Nasdaq-100 : quand le calendrier de l’indice devient une information", "title"),
              Spacer(0, 2),
              P("La date d’entrée dépend d’une règle plus que d’un jugement : c’est elle qu’il faut lire.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Les sources divergent sur la date, pas sur le principe. <b>Ce que l’on peut anticiper, c’est le "
                       "calendrier ; ce que l’on ne peut pas, c’est l’effet, qui dépend d’un flottant que nous ne connaissons "
                       "pas.</b> Objection : les gros gestionnaires achètent à l’avance, et le flux est alors déjà dans le prix. "
                       + conf("probable") + " pour le calendrier ; " + conf("spéculatif") + " pour l’effet de prix.")),
])

opp_rows = [
    opp("Verdict", "Une piste mérite un test à bas coût, aucune n’est encore une opportunité établie. HUGINN détaille ce qu’il a retenu et ce qu’il a écarté."),
    opp("Piste 1", "Suivi de localisation des puces d’IA. Nvidia annonce des « garde-fous supplémentaires » pour suivre ses puces à "
        "l’étranger et un directeur de la conformité. " + ref(22) + " C’est un acheteur identifié, ce qui change l’édition n° 011. "
        "Mais ce sont des fonctions internes : rien ne dit qu’elle achètera une solution externe. Retenue pour test."),
    opp("Piste 2", "Cryptographie résistante au quantique pour entreprises. L’avertissement de la NSA fait monter la thématique en "
        "Bourse. " + ref(26) + " Écartée : nous n’avons pas lu l’avertissement, le marché est occupé par des éditeurs établis."),
    opp("Piste 3", "Données de flottant pour indices (suite de l’analyse). " + ref(24, 25) + " Écartée : besoin de banques, "
        "avantage d’un nouvel entrant non identifiable."),
    opp("Ce qui changerait", "Une règle imposant la traçabilité des puces ; un appel d’offres de Nvidia ou d’un revendeur ; deux "
        "entretiens avec des acheteurs prêts à payer."),
    opp("Prochain test", "Interroger vingt revendeurs et cinq cabinets de conformité sur leur preuve de destination finale. "
        "Critère d’arrêt : moins de cinq acteurs prêts à payer."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Traçabilité des puces : un acheteur apparaît, une opportunité pas encore", "title"),
              Spacer(0, 2),
              P("Un acheteur qui annonce un besoin n’est pas un client qui paie : voici la différence, et le test pour la mesurer.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un besoin déclaré dans une audition n’est pas un budget. "
                       "<b>Tant qu’aucune règle ni aucun appel d’offres n’existe, la traçabilité des puces reste une option.</b> "
                       + conf("probable") + " pour cette lecture ; " + conf("spéculatif") +
                       " pour le marché des pistes écartées.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Un indice <b>pondéré par les cours</b>, comme le Dow Jones, additionne les prix des actions de ses valeurs, puis divise par un "
      "diviseur. Une valeur au cours élevé pèse davantage, quelle que soit la taille de l’entreprise. Un indice <b>pondéré par la "
      "capitalisation</b>, comme le S&amp;P 500, donne à chaque valeur un poids proportionnel à sa valeur de marché."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Jeudi, le Dow perd 0,20 % alors que le S&amp;P 500 gagne 0,06 % et le Nasdaq 0,34 % ; Salesforce, en baisse de 4,93 %, pèse "
      "sur le Dow. " + ref(1, 2) + " Le même mouvement n’a pas le même effet selon le mode de calcul."),
    P("Un exemple chiffré", "sub"),
    P("Si deux valeurs valent 400 $ et 40 $ et que chacune perd 1 %, la première retire 4 $ à la somme, la seconde 0,40 $ : "
      "dans un indice par les cours, la première pèse dix fois plus, même si les deux entreprises valent autant. Exemple pédagogique "
      "de HUGINN, non issu des marchés."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il n’explique ni la direction du marché ni le poids de Salesforce dans le Dow du jour, que nous n’avons pas lu. "
      "Il dit seulement de ne pas lire un indice comme un thermomètre de l’économie."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas l’effet d’indexation (concept du 3 décembre), qui concerne les flux vers un titre entrant, ni la prime de terme "
      "(1er décembre), ni le taux neutre (2 décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’écart entre Dow et S&amp;P 500 sur plusieurs séances, pas une.", "bodyl"),
    P("– Les valeurs au cours le plus élevé du Dow, qui font l’indice. ", "bodyl"),
    P("– Les indices à poids égal, qui neutralisent l’effet.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Indice pondéré par les cours, indice pondéré par la capitalisation", "title"),
              Spacer(0, 2),
              P("Pourquoi le Dow peut baisser un jour où le S&amp;P 500 monte.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un indice est une méthode de calcul avant d’être une opinion : "
                       "<b>le chiffre du jour dépend de la règle qui le produit.</b> C’est la grille de lecture pour les "
                       "titres du type « le Dow met fin à sa série ».", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Un indice peut reculer sans que le marché le fasse : Dow −0,2 %, S&amp;P 500 +0,06 %. " + ref(1, 2), "bodyl"),
    P("– Le pétrole se paie en stocks quand la peur se repose : Brent −2,5 %. " + ref(12, 13), "bodyl"),
    P("– Nvidia entre dans le monde de la conformité : directeur dédié, comité du conseil. " + ref(18, 22), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Vendredi 4 : emploi américain. Semaine prochaine : briefing classifié de Huang à la Chambre. " + ref(8, 19)),
    P("Moyen terme (décembre)", "sub"),
    P("Fed le 9, résultats du Nasdaq le 11, BCE le 17, Nasdaq-100 les 18-21. " + ref(5, 24)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi très solide qui porte la Fed à 50 pb. " + conf("spéculatif"), "bodyl"),
    P("– Un incident naval confirmé à Ormuz. " + ref(12, 15) + " " + conf("spéculatif"), "bodyl"),
    P("– Une règle d’exportation plus dure ou une enquête pénale. " + ref(17, 19) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Si le 10 ans se détend sous 5 %, la tech retrouve de la marge. " + ref(6), "bodyl"),
    P("– Une règle de traçabilité créerait un marché (page 8). " + ref(22), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Le trafic d’Ormuz (53 % de l’avant-guerre). " + ref(12), "bodyl"),
    P("– L’écart entre stocks de brut et prix. " + ref(13), "bodyl"),
    P("– La date d’entrée d’Anthropic au Nasdaq-100. " + ref(24, 25), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "Emploi proche de 90 000, pas d’incident à Ormuz, pas de règle nouvelle",
     "Fed +25 pb le 9 ; le 10 ans se stabilise vers 5 %"],
    ["B. Surchauffe", "Emploi nettement supérieur, Brent de retour au-dessus de 95 $",
     "Paris sur 50 pb ; taux plus hauts ; tech sous pression"],
    ["C. Rechute", "Incident naval, règle d’exportation brutale, ou 10 ans bien au-dessus de 5,1 %",
     "Vente de l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où l’emploi, la Fed et le Congrès décident de ce que vaut un marché qui hésite.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : le marché attend. "
               "<b>Le chiffre de l’emploi dira si la Fed monte avec raison ; le reste — Nvidia, Ormuz, indices — "
               "ne fait que déplacer les parts.</b> Objection : les marchés ont déjà intégré 92 % de la hausse. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "US stocks end mixed on Dec 3: S&amp;P edges up, Dow’s seven-day winning streak ends as cybersecurity shares jump",
        "N Globe News", "03/12/2026",
        "https://nglobenews.com/en/article/us-stocks-close-dec3-mixed-dow-streak-ends-2026-12-03", "secondaire"),
    src(2, "Stock Market Closing Report — December 3, 2026", "STL News", "03/12/2026",
        "https://www.stl.news/stock-market-closing-report-december-3-2026/", "secondaire", reconstructed=True),
    src(3, "Stock Market Today, Dec. 3: Wall Street’s AI Trade Takes a Turn as Cybersecurity Stocks Surge and Nvidia CEO Faces Congress",
        "The Motley Fool", "03/12/2026",
        "https://www.fool.com/coverage/stock-market-today/2026/12/03/stock-market-today-dec-3-wall-street-s-ai-trade-takes-a-turn-as-cybersecurity-stocks-surge-and-nvidia-ceo-faces-congress/",
        "secondaire"),
    src(4, "Bitcoin tumbles to a 2-year low as Wall Street zigzags with Nvidia’s stock", "BNN Bloomberg", "03/12/2026",
        "https://www.bnnbloomberg.ca/markets/2026/12/03/world-stocks-are-mostly-higher-as-the-nvidia-inquiry-widens-in-the-us/",
        "secondaire"),
    src(5, "Dow Futures Slip After Seven-Day Streak as Traders Brace for Payrolls, Fed Decision", "BigGo Finance",
        "03/12/2026 (date non lue)", "https://finance.biggo.com/news/f754711a-6ebf-455f-b1c8-c3d230c2a82c", "secondaire"),
    src(6, "Stock Market Today: Nvidia Falls, Dow Up 7th Day, ADP Slows", "Close to Close (Substack)", "03/12/2026 (date non lue)",
        "https://closetoclose.substack.com/p/nvidia-slips-on-capitol-hill-scrutiny", "secondaire"),
    src(12, "Brent falls 2.5% on Dec 3 as US oil output hits a record", "Nation Thailand", "03/12/2026",
        "https://www.nationthailand.com/news/world/40074244", "secondaire"),
    src(13, "Oil slides over 2% as U.S. crude buildup outweighs Hormuz fears", "Quartz", "03/12/2026",
        "https://qz.com/oil-slides-us-crude-buildup-hormuz-shipping-fears-120326", "secondaire"),
    src(14, "Brent falls nearly 19% in November as Gulf oil exports rise", "Nation Thailand", "30/11/2026 (date non lue)",
        "https://www.nationthailand.com/news/world/40074120", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(7, "Dow, S&amp;P 500, Nasdaq Futures Slip Amid Cybersecurity Risks Ahead Of Key Jobs Report", "Stocktwits",
        "03/12/2026 (date non lue)",
        "https://stocktwits.com/news-articles/markets/equity/dow-s-and-p-500-nasdaq-futures-slip-amid-cybersecurity-risks-ahead-of-key-jobs-report-qqq-spy-mu-sndk-in-focus/cN54lQAR9rE",
        "secondaire"),
    src(8, "November jobs data preview", "Axios", "30/11/2026",
        "https://www.axios.com/2026/11/30/november-jobs-economic-data-preview", "secondaire", reconstructed=True),
    src(9, "Preview: Due December 4 — U.S. November Employment (Non-Farm Payrolls) — Slower but far from weak",
        "Continuum Economics", "04/12/2026 (date non lue)",
        "https://continuumeconomics.com/a/13d43c4f/preview-due-december-4-us-november-employment-non-farm-payrolls-slower-but-far-from-weak",
        "secondaire"),
    src(10, "OPEC+ defers 2027 output decision amid production capacity disputes", "Oil &amp; Gas Journal", "30/11/2026 (date non lue)",
        "https://www.ogj.com/general-interest/economics-markets/news/55421942/opec-defers-2027-output-decision-amid-production-capacity-disputes",
        "secondaire"),
    src(11, "Iraq dispute derails OPEC+ production review, delays 2027 decisions", "Business Today Malaysia", "30/11/2026",
        "https://www.businesstoday.com.my/2026/11/30/iraq-dispute-derails-opec-production-review-delays-2027-decisions/",
        "secondaire"),
]))
G.append(("Géopolitique", [
    src(15, "Hormuz oil traffic is down 40 percent: Are Iran’s tanker attacks working?", "Al Jazeera", "24/11/2026",
        "https://aljazeera.com/news/2026/11/24/hormuz-oil-traffic-is-down-40-percent-are-irans-tanker-attacks-working",
        "secondaire"),
    src(16, "Iran’s efforts to offset US naval blockade fall short, economists warn", "Iran International", "26/11/2026",
        "https://iranintl.com/en/202611261427", "secondaire", reconstructed=True),
]))
G.append(("Technologie et IA", [
    src(17, "Jensen Huang hearing takeaways: Nvidia CEO grilled by Senate", "CNBC", "03/12/2026",
        "https://www.cnbc.com/2026/12/03/jensen-huang-senate-testimony-takeaways.html", "secondaire"),
    src(18, "Nvidia CEO Jensen Huang testifies before US Senate: Key takeaways", "Al Jazeera", "03/12/2026",
        "https://www.aljazeera.com/news/2026/12/3/nvidia-ceo-jensen-huang-testifies-before-us-senate-key-takeaways",
        "secondaire"),
    src(19, "5 takeaways as senators grill Nvidia CEO Jensen Huang over chip smuggling, affairs", "The Hill", "03/12/2026",
        "https://thehill.com/policy/technology/6258367-nvidia-ceo-huang-senate-hearing-takeaways/", "secondaire"),
    src(20, "Transcript of Nvidia CEO Jensen Huang’s Testimony Before the Senate Banking Committee", "Tech Policy Press",
        "03/12/2026", "https://www.techpolicy.press/transcript-of-nvidia-ceo-jensen-huangs-testimony-before-the-senate-banking-committee/",
        "secondaire"),
    src(21, "Protecting America’s AI Advantage: Oversight of U.S. Export Controls (audition)", "Commission bancaire du Sénat",
        "03/12/2026", "https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls",
        "primaire", reconstructed=True),
    src(22, "Jensen Huang Testifies Before Senate as Nvidia Creates New Chief Compliance Officer Role to Tighten Export Controls",
        "BigGo Finance", "03/12/2026 (date non lue)", "https://finance.biggo.com/news/bb2a79e4-c613-49ab-a9ee-72f209fb50d0",
        "secondaire"),
    src(23, "Nvidia CEO Jensen Huang Faces Congress, Denies Company Violated Export Laws", "TheWrap", "03/12/2026 (date non lue)",
        "https://www.thewrap.com/industry-news/public-policy-legal/jensen-huang-nvidia-congress-china-testimony/", "secondaire"),
    src(24, "Anthropic is on track to join the Nasdaq 100 on December 21, so index funds will have to buy its shares",
        "StockAnalysis", "nov.-déc. 2026 (date non lue)", "https://stockanalysis.com/news/anthropic-nasdaq-100-funds-december-21/",
        "secondaire"),
    src(25, "Anthropic seen joining Nasdaq 100 in annual reshuffle, J.P. Morgan says", "Zawya", "nov.-déc. 2026 (date non lue)",
        "https://www.zawya.com/en/capital-markets/anthropic-seen-joining-nasdaq-100-in-annual-reshuffle-j.p.-morgan-says-2669045",
        "secondaire", reconstructed=True),
    src(26, "Stock Market Today, Dec. 3: D-Wave Quantum Jumps 13% After NSA Cybersecurity Warning Lifts Quantum Stocks",
        "The Motley Fool", "03/12/2026",
        "https://fool.com/coverage/stock-market-today/2026/12/03/stock-market-today-dec-3-d-wave-quantum-jumps-13-after-nsa-cybersecurity-warning-lifts-quantum-stocks",
        "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 4 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : pages non ouvertes (accès réseau restreint), faits tirés d’extraits ; le rapport sur l’emploi du 4 décembre, "
             "la clôture du 10 ans, l’or, le dollar et le niveau du bitcoin du 3 n’ont pas été trouvés ; Nvidia : écart entre "
             "comptes signalé ; dates d’entrée d’Anthropic contradictoires. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
