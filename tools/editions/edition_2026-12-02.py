"""HUGINN Daily Brief — édition n° 010, mercredi 2 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-02.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mercredi 2 décembre 2026"
ED = "Édition n° 010"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "010")

HEADLINE = ("Le rendement à 10 ans repasse 5 %, le pétrole bondit de 5 % sur les mines d’Ormuz "
            "et l’inflation de la zone euro recule à 3,7 %")

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées aux clôtures du 01/12/2026 et au matin du 02/12 (heure de Paris)",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Mardi, Wall Street a monté malgré un Trésor à 10 ans à 5,05 % : les opérateurs voient une hausse de 25 points de "
         "base de la Fed le 9 décembre presque acquise. Le pétrole a pris près de 5 % après l’annonce par Téhéran de "
         "trois pétroliers sur des mines, alors que l’inflation de la zone euro a reculé à 3,7 %, sous le consensus. "
         "À Washington, Jensen Huang a été interrogé plus de onze heures à huis clos sur la diversion de puces vers la Chine."),
    chart=dict(
        title="Variation des marchés mardi 1er décembre 2026",
        note=("Clôtures et règlements du 01/12. Brent et WTI : règlements ; indices américains : clôtures. "
              "Les sources donnent des écarts de quelques centièmes ; valeurs arrondies au dixième. "
              "Même séance : or −0,56 %, Trésor à 10 ans +13 pb (non représentés). Pas de photographie."),
        bars=[("WTI", 4.9, RED), ("Brent", 4.8, RED), ("Nasdaq Composite", 1.3, RED), ("S&P 500", 0.8, RED),
              ("Dow Jones", 0.2, RED)],
        xmax=6, step=2),
    big=dict(value="5,05 %",
             label="rendement du Trésor américain à 10 ans à la clôture du 1er décembre, contre 4,92 % la veille",
             note=("Clôture 01/12, 15 h (New York) ; premier niveau au-dessus de 5 % depuis le 19 ou le 20/11 selon les "
                   "sources (Benzinga, mlq.ai).")),
    stories=[
        ("Un 10 ans à 5 %, des actions en hausse",
         "Le Nasdaq gagne 1,3 % et les semi-conducteurs bondissent, malgré une Fed attendue en hausse le 9."),
        ("Ormuz : le pétrole bondit de 5 %",
         "Téhéran dit que trois pétroliers ont heurté des mines ; Brent à 94,79 $ et WTI à 86,41 $."),
        ("Huang, onze heures devant le Congrès",
         "Les élus parlent de « cécité volontaire » ; Nvidia nie avoir vendu à des clients qu’elle savait détourner."),
    ],
    toc=("Résumé p. 2 · Marchés p. 3 · Économie p. 4 · Géopolitique p. 5 · Technologie et IA p. 6–7 · "
         "Opportunité p. 8 · Concept p. 9 · Perspectives p. 10 · Sources p. 11"),
    band_right=["Analyse éditoriale : ne constitue pas un conseil en investissement.",
                "Résumé exécutif : page 2 · Sources et références : page 11"],
)

# ------------------------------------------------------------------ 2. résumé exécutif
def item(n, title, rubric, level, text):
    t = Table([[P(f'<font color="#8E252B">{n}</font>{NB}{NB}{title}', "item_t"),
                [P(rubric, "tag"), P(level, "tag2")]]], colWidths=[FULLW - 62, 62])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, P(text, "bodyl", leftIndent=12, rightIndent=62, spaceAfter=5.5)]


items = []
items += item(1, "Wall Street monte avec un Trésor à 10 ans au-dessus de 5 %", "Marchés", "probable",
              "Mardi, le S&amp;P 500 gagne 0,81 %, à 7 404,20 points, le Nasdaq Composite 1,31 %, à 24 800,05, et le Dow Jones "
              "0,22 %, à 50 935,33 ; le rendement à 10 ans finit à 5,054 %, contre 4,923 % lundi. " + ref(2, 3, 4) +
              " <i>Les actions montent avec les taux : ce n’est pas la configuration d’un marché qui craint la Fed.</i>")
items += item(2, "La Fed devrait monter ses taux le 9 décembre", "Marchés", "probable",
              "Après des offres d’emploi à 7,739 millions en octobre (7,45 attendus), les opérateurs donnent 88 à 91 % de "
              "probabilité à une hausse de 25 pb, et environ 11 % à 50 pb ; l’indice dollar est à son plus haut depuis mars 2025. "
              + ref(8, 11) + " L’ISM manufacturier de novembre ressort à 55,4 (55,0 attendu). " + ref(3, 13))
items += item(3, "Pétrole : près de 5 % de hausse sur les mines d’Ormuz", "Marchés", "probable",
              "Les Gardiens de la révolution disent que trois pétroliers sont sur des mines ; le Brent règle à 94,79 $ "
              "(+4,8 %) et le WTI à 86,41 $ (+4,9 %). Aucun pétrolier n’a été identifié et la revendication n’est pas vérifiée. "
              + ref(5, 6))
items += item(4, "Zone euro : l’inflation recule à 3,7 % en novembre", "Économie", "confirmé",
              "Eurostat publie une estimation rapide à 3,7 %, contre 4,0 % en octobre et 3,9 % attendu ; l’énergie ralentit "
              "à 18,1 % (21,0 % en octobre) et l’inflation sous-jacente est à 2,4 % selon des relais de presse. "
              + ref(14, 15, 16) + " Une hausse de la BCE le 17 décembre reste donnée pour quasi certaine. " + ref(17))
items += item(5, "Jensen Huang interrogé plus de onze heures à huis clos", "Technologie", "confirmé",
              "Devant les commissions des affaires étrangères et de la Chine de la Chambre, il dit que Nvidia n’a pas vendu de "
              "puces à des clients qu’elle pensait relais vers la Chine ; le démocrate Gregory Meeks affirme qu’il a admis que "
              "des puces ont été détournées. " + ref(28, 29, 30))
items += item(6, "Espagne : PP et Vox ouvrent les négociations", "Géopolitique", "probable",
              "Vox exige « remigration » et « priorité nationale » ; Feijóo préférerait un gouvernement minoritaire soutenu "
              "de l’extérieur. Une investiture est attendue autour du 7-9 janvier. " + ref(19, 20, 21, 22))
items += item(7, "Iran : promesse de briser le blocus américain, flux au plus bas", "Géopolitique", "probable",
              "Le président du Parlement iranien dit que le détroit restera fermé tant que le blocus dure et qu’une opération "
              "viendra « dans un avenir proche » ; un suivi de trafic évoque 55 % des flux d’avant-guerre. "
              + ref(23, 24, 25, 5))
items += item(8, "Anthropic : cap sur l’indice Russell 1000 le 11 décembre", "Technologie", "spéculatif",
              "Finimize rapporte une inclusion possible au Russell 1000 après la clôture du 11 décembre, et un examen "
              "d’entrée au Nasdaq-100 ; ni l’une ni l’autre n’est confirmée. " + ref(34) +
              " <i>Voir page 6 pour la mention de conflit d’intérêts.</i>")

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> l’accès réseau de cette session n’a pas permis "
          "d’ouvrir les pages ; les faits reposent sur les titres, adresses et extraits renvoyés par un moteur de "
          "recherche, recoupés entre eux. Une seule source est primaire (Eurostat). Rien ici ne constitue "
          "un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour comprendre la journée", "title"),
              Spacer(0, 2),
              P("Les marchés américains ont clôturé mardi 1er décembre. Les chiffres sont des clôtures ou règlements du "
                "01/12, sauf mention ; le mercredi 2 est à peine entamé.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 404,20", "+0,81 %", "Clôture 01/12 " + ref(2, 4)],
    ["Nasdaq Composite", "24 800,05", "+1,31 %", "Clôture 01/12 ; un relais donne 24 824,65 (+1,41 %) " + ref(2, 3)],
    ["Dow Jones", "50 935,33", "+0,22 % (+111,60 pts)", "Clôture 01/12 " + ref(2, 4)],
    ["Indice des semi-conducteurs de Philadelphie", "non relevé", "+4,71 %", "Clôture 01/12 (titre seul) " + ref(12)],
    ["Rendement du Trésor 10 ans", "5,054 %", "+13 pb (lundi : 4,923 %)", "15 h, New York, 01/12 ; autres relais : 5,05-5,06 % " + ref(3, 4)],
    ["Rendement du Trésor 2 ans", "≈ 4,84 %", "non relevée", "01/12, source unique " + ref(3)],
    ["Indice dollar (DXY)", "≈ 104,75", "plus haut depuis mars 2025", "01/12, séance " + ref(8)],
    ["Or (once, comptant)", "3 606,41 $", "−0,56 %", "01/12 ; sous 3 600 $ le matin du 02/12 " + ref(9, 11)],
    ["WTI", "86,41 $", "+4,87 %", "Règlement 01/12 " + ref(5, 6)],
    ["Brent", "94,79 $", "+4,81 %", "Règlement 01/12 ; un relais : 94,28 $ " + ref(5, 6)],
    ["Bitcoin", "≈ 60 500 $", "non relevée", "Après-midi 01/12 (marché continu) " + ref(6, 7)],
], [112, 62, 92, FULLW - 266])

mk_cols = [
    P("Actions : le rebond tient, malgré un 10 ans à 5 %", "sub"),
    P("Le S&amp;P 500 aligne selon un relais une troisième séance de hausse, le Nasdaq Composite "
      "prenant 1,31 % et les semi-conducteurs de Philadelphie 4,71 %. " + ref(2, 12) + " Bloom Energy gagne près de "
      "18 % après un reportage de Bloomberg, non confirmé, sur le projet de centre de données de SpaceX au Texas. " + ref(1, 4) +
      " <i>Quand l’indice phare des semi-conducteurs gagne près de 5 % un jour où le taux sans risque dépasse 5 %, "
      "le marché dit surtout que le rendement exigé sur les actions ne bouge pas avec les taux.</i> " + conf("spéculatif")),
    P("Taux et dollar : la Fed s’annonce", "sub"),
    P("Le 10 ans repasse au-dessus de 5 % pour la première fois depuis le 19 ou le 20 novembre. " + ref(3, 4) +
      " Le rapport JOLTS d’octobre (7,739 millions d’offres d’emploi, +214 000) a relancé les paris : une hausse de "
      "25 pb est donnée à 88-91 % le 9 décembre, une de 50 pb à environ 11 %. " + ref(8, 11) +
      " Le yen est un point de désaccord : une source évoque un USD/JPY au-dessus de 160 et une autre autour de "
      "159,5, sous la menace d’une intervention ; HUGINN n’en retient aucun. " + ref(11)),
    P("Pétrole : la prime géopolitique revient", "sub"),
    P("Le Brent règle à 94,79 $ et le WTI à 86,41 $, pointe d’environ 5 % sur le jour, inversant en partie la chute "
      "de novembre. " + ref(5, 6, 27) + " <i>Le Brent de lundi, autour de 90,4 $ par le calcul, rejoint le niveau de 90,64 $ "
      "relevé dans notre édition n° 009 et confirme notre hypothèse : l’écart avec le contrat de 95,66 $ tenait à "
      "l’échéance du contrat de janvier.</i> " + conf("probable")),
    P("Or et bitcoin : l’argent cher pèse", "sub"),
    P("L’or perd 0,56 % à 3 606,41 $ avec un dollar fort et des taux réels élevés ; il passe sous 3 600 $ le matin du 2. "
      + ref(9, 11) + " Le bitcoin tient autour de 60 500 $ et l’indice « peur et cupidité » des cryptomonnaies est à 12 sur "
      "100, signe d’une peur extrême. " + ref(7, 10)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Les actions montent avec un 10 ans à 5 % : le marché parie que la Fed ne suffira pas", "title"),
              Spacer(0, 2),
              P("Séance du mardi 1er décembre. Chiffres issus de sources secondaires, avec des écarts que nous "
                "signalons.", "dek"), Spacer(0, 5), mk_table,
              P("Les niveaux « non relevés » n’ont pas été trouvés ; rien n’a été estimé, sauf mention « calcul HUGINN ».",
                "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un 10 ans à 5 % et des actions à leurs sommets forment un équilibre fragile. <b>Soit les "
                       "bénéfices de l’IA justifient ces taux, soit le marché attend que la Fed se trompe de sens.</b> "
                       "Objection : un jour de forte hausse des semi-conducteurs peut n’être qu’un rattrapage après "
                       "le recul de novembre. " + conf("probable") + " pour le constat ; " + conf("spéculatif") +
                       " pour son interprétation.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["2 déc.", "Audition des juristes de Nvidia (Chambre)", "9 h, New York"],
    ["4 déc.", "Emploi américain (novembre)", "Dernier grand chiffre avant la Fed"],
    ["8-9 déc.", "Fed", "Hausse de 25 pb : 88-91 %"],
    ["11 déc.", "Russell 1000 et Nasdaq-100", "Annonces possibles (ANT)"],
    ["17 déc.", "BCE ; inflation finale de novembre", "Hausse de 25 pb : ≈ 98 %"],
], [62, 118, (FULLW - 16) / 2 - 180])

eco_cols = [
    P("Zone euro : la décrue de l’énergie", "sub"),
    P("Eurostat publie le 1er décembre une estimation rapide de l’inflation de novembre à 3,7 %, contre 4,0 % en "
      "octobre. " + ref(14) + " Les relais de presse précisent : énergie à 18,1 % sur un an (21,0 % le mois précédent), "
      "inflation sous-jacente à 2,4 %, consensus Reuters à 3,9 %. " + ref(15, 16) + " Notre édition n° 009 donnait 20,8 % "
      "pour l’énergie en octobre ; l’écart avec les 21,0 % cités vient d’un chiffre révisé ou d’un arrondi que nous ne "
      "pouvons pas trancher. " + ref(18)),
    P("<i>L’inflation baisse parce que l’énergie baisse, pas parce que les prix de services se détendent : une "
      "hausse de la BCE le 17 décembre reste cohérente avec ce tableau, mais la trajectoire de janvier dépend du pétrole "
      "à 95 $.</i> " + conf("probable"), "bodyi"),
    P("Banque centrale : la BCE se prépare à monter", "sub"),
    P("Après ces chiffres, les opérateurs donnent environ 98 % de probabilité à une hausse de 25 pb le 17 décembre, "
      "selon des relais qui citent les prix du marché. " + ref(16, 17) + " HUGINN n’a pas consulté de communiqué de la "
      "BCE : cette lecture reste celle du marché."),
    P("États-Unis : l’industrie résiste, l’emploi tient", "sub"),
    P("L’ISM manufacturier de novembre est à 55,4 (octobre : 55,5 ; attendu : 55,0), avec des commandes à 56,9 et un "
      "indice d’emploi à 54,2. " + ref(3, 13) + " Ces valeurs sont issues d’extraits de recherche et n’ont pas été "
      "recoupées avec l’ISM. Le rapport JOLTS d’octobre (7,739 millions d’offres) va dans le même sens. " + ref(11)),
    P("<i>Industrie solide, offres d’emploi en hausse, 10 ans à 5 % : l’économie américaine ne montre pas le "
      "ralentissement que la hausse des taux devrait produire. C’est l’argument central de ceux qui voient 50 pb "
      "plutôt que 25.</i> " + conf("spéculatif"), "bodyi"),
    cal,
    P("Le calendrier reprend les dates données par les sources du jour ; la date de la Fed (9 décembre) figurait déjà "
      "dans l’édition n° 009.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("L’énergie recule en Europe, la demande ne faiblit pas aux États-Unis", "title"),
              Spacer(0, 2),
              P("Deux banques centrales, deux discours : la BCE profite de la décrue, la Fed n’en voit pas encore la "
                "trace.", "dek"), Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("La baisse de l’inflation européenne est une bonne nouvelle d’énergie, pas de prix "
                       "durables. <b>Si le Brent reste proche de 95 $, la décrue de novembre ne se prolongera pas en "
                       "décembre et la BCE aura monté ses taux au pire moment.</b> Objection : les hausses sont "
                       "déjà dans les prix de marché, et la BCE peut juger l’inflation sous-jacente à 2,4 % suffisante "
                       "pour s’arrêter. " + conf("probable") + " pour le diagnostic ; " + conf("spéculatif") +
                       " pour la décision.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "Ce qui s’est passé", "Ce qui ferait changer la lecture"],
    ["Espagne", "PP 132, Vox 52 ; négociations ouvertes ; investiture attendue vers le 7-9 janvier " + ref(19, 22),
     "Un accord d’investiture sans entrée de Vox au gouvernement, ou un blocage"],
    ["Ormuz", "Trois pétroliers sur des mines selon Téhéran ; flux à ≈ 55 % d’avant-guerre " + ref(5, 24),
     "Une opération iranienne annoncée, ou une réponse américaine au plan de réouverture"],
    ["Blocus américain", "CENTCOM : plus de 33 Md$ d’exportations iraniennes bloquées ; le WSJ évoque 1 Md$ passé " + ref(26),
     "La publication de données de la marine américaine"],
], [60, 196, FULLW - 256])

geo_cols = [
    P("Espagne : la droite fixe ses conditions", "sub"),
    P("Le décompte final est attendu entre le 4 et le 7 décembre et les nouvelles Cortes se constituent le 23. " + ref(22) +
      " Alberto Núñez Feijóo (132 sièges) préfère, selon la presse, un gouvernement minoritaire soutenu de l’extérieur "
      "par Vox (52), sans exclure une coalition. " + ref(21, 22) + " Santiago Abascal a confirmé l’ouverture des pourparlers "
      "et pose comme condition la « remigration », la « priorité nationale », la dérégulation et des baisses d’impôts. "
      + ref(20, 21) + " Notre source sur la confirmation d’Abascal est un média partisan ; les conditions sont aussi "
      "rapportées par un média espagnol. " + ref(20, 21)),
    P("<i>Le PP veut le pouvoir sans porter le programme de Vox, et Vox veut son programme sans porter la "
      "responsabilité de gouverner. L’investiture de janvier se jouera sur la forme de l’accord, pas sur son "
      "principe.</i> " + conf("spéculatif"), "bodyi"),
    P("Ormuz : deux récits qui se contredisent", "sub"),
    P("Mohammad Bagher Ghalibaf déclare que l’Iran ne rouvrira pas le détroit tant que le blocus américain dure et qu’il "
      "existe des moyens militaires de le briser, qui seront employés « dans un avenir proche ». " + ref(23, 24) +
      " Un commandant de la marine annonce une opération ; des responsables laissent entendre qu’elle pourrait viser "
      "des intérêts civils. " + ref(24, 25) + " Washington, par la voix du Commandement central, qualifie le blocus d’« inviolable » "
      "et chiffre à plus de 33 Md$ les exportations iraniennes empêchées. " + ref(26) + " Le ministère iranien des Affaires étrangères "
      "dit pourtant que la navigation est « normale ». " + ref(23)),
    P("Le blocus fuit", "sub"),
    P("Une enquête du <i>Wall Street Journal</i>, relayée par un site tiers que nous n’avons pas pu lire entièrement, "
      "compte plus de 180 cargaisons de produits pétroliers iraniens, environ 1 Md$, passées à travers le blocus par "
      "des navires sous pavillon de complaisance et des routes terrestres. " + ref(26) + " <i>Ces chiffres, ceux de "
      "Washington comme ceux du WSJ, viennent de camps qui ont intérêt à montrer que le blocus fonctionne ou qu’il "
      "échoue ; aucun n’est vérifiable ici.</i> " + conf("probable") + " pour l’existence de fuites ; " +
      conf("spéculatif") + " pour leur ampleur."),
    P("Ce qu’il faut observer", "sub"),
    P("Le Qatar appelle à revenir à des pourparlers américano-iraniens ; l’ambassadeur d’Iran au Pakistan dit que "
      "Téhéran rouvrirait le détroit si Washington levait le blocus. " + ref(23, 24) + " Aucune réponse américaine "
      "publique n’était lue à l’arrêt des données."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Madrid négocie, Téhéran menace, Washington serre le blocus", "title"),
              Spacer(0, 2),
              P("Trois acteurs qui parient sur le temps, au risque de voir un incident naval le leur reprendre.",
                "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros.", "note")]),
])

# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Qu’est-ce qui a tiré les semi-conducteurs mardi ?",
            "Les sources parlent d’un rebond de l’IA, avec les semi-conducteurs de Philadelphie à +4,71 %, Nvidia en hausse "
            "malgré l’audition et Bloom Energy à près de +18 %. " + ref(1, 12, 33) + " Aucune source lue ne désigne une cause "
            "unique ; HUGINN n’en retient pas.")
tech1 += qa("2. Que s’est-il passé à Washington ?",
            "Jensen Huang a été interrogé à huis clos plus de onze heures (douze selon un autre compte rendu) par les "
            "commissions de la Chambre sur les affaires étrangères et sur la concurrence avec la Chine. " + ref(28, 29, 30, 32) +
            " Des élus lui reprochent une « cécité volontaire ». " + ref(31))
tech1 += qa("3. Qu’a admis Huang ?",
            "Selon les élus : Meeks dit qu’il a reconnu que des puces avaient été détournées vers la Chine ; le président "
            "de la commission, Brian Mast, dit qu’un tiers soupçonné d’être lié à la Chine a eu accès sans surveillance à ses "
            "appareils. " + ref(30, 31) + " Selon Nvidia : l’entreprise « n’a pas vendu de puces restreintes à un client qu’elle "
            "pensait détourner » ou allait détourner des puces vers la Chine. " + ref(31) + " HUGINN n’a lu aucune "
            "transcription : ces versions sont des déclarations partisanes ou d’entreprise.")
tech1 += qa("4. Et au Sénat ?",
            "La commission bancaire du Sénat avait invité Huang et le secrétaire au Commerce, Howard Lutnick, pour le 3 décembre. "
            "Une source isole un témoignage public jeudi ; les dates exactes restent sujettes à discussion. " + ref(28, 29))
tech1 += qa("5. Pourquoi le titre Nvidia tient-il ?",
            "Les marchés semblent distinguer le risque politique du carnet de commandes : une audition à huis clos n’a "
            "pas de sanction immédiate, une restriction commerciale en aurait. " + ref(33) + " <i>Le jour où une règle "
            "d’exportation changera, la lecture sera différente.</i>")
tech1 += qa("6. Où en est Anthropic en Bourse ?",
            "Nous n’avons pas trouvé le cours du 1er décembre. Finimize évoque une inclusion possible au Russell 1000 après la clôture "
            "du 11 décembre et un examen au Nasdaq-100, tous deux non confirmés. " + ref(34))
tech1 += qa("7. Quelle est la fragilité du cycle ?",
            "Des puces rares vendues par un fournisseur dominant à un marché soumis à des règles d’exportation : la demande peut "
            "être mondiale, l’offre est politique. <i>Ce n’est pas l’IA qui est en cause, c’est la chaîne qui la fournit.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Sept questions sur Nvidia, la Chine et un marché des puces qui monte quand même", "title"), Spacer(0, 2),
              P("L’IA se juge à la fois sur ses cours, dans les commissions du Congrès et dans les règles d’exportation.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un patron entendu onze heures sur la diversion de puces vers la Chine, et un indice de "
                       "semi-conducteurs en hausse de 4,7 % le même jour : <b>le marché prend le risque réglementaire pour "
                       "un bruit tant qu’aucune règle ne change.</b> Objection : l’audition de mercredi et les "
                       "auditions du Sénat pourraient en révéler davantage. " + conf("probable") + " pour le constat ; " +
                       conf("spéculatif") + " pour sa durée.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Cette édition est préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont "
      "Claude, développé par Anthropic, qui apparaît brièvement dans cette édition (page 2, point 8). Ce lien technique est signalé "
      "par prudence ; l’analyse de cette page porte sur Nvidia."),
    P("Ce que l’on sait", "sub"),
    P("L’interrogatoire a duré plus de onze heures. " + ref(29, 30) + " Les parlementaires évoquent la diversion de puces et "
      "la sécurité nationale. " + ref(31) + " Le juriste en chef de Nvidia, Tim Teter, doit comparaître devant les mêmes "
      "commissions mercredi à 9 h (heure de New York). " + ref(31)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Les démocrates (Meeks) gagnent à présenter un aveu, les républicains (Mast) à montrer une administration "
      "ou un secteur trop laxistes, et Nvidia à tracer une ligne entre « vendre » et « savoir ». " + ref(30, 31) +
      " <i>Les trois récits sont compatibles avec les mêmes faits : des puces ont pu atteindre la Chine sans que "
      "l’entreprise les y ait envoyées.</i>"),
    P("Ce qui manque pour trancher", "sub"),
    P("Nous n’avons lu ni transcription, ni procès-verbal, ni règle d’exportation applicable, ni de données de "
      "douane. Nous ne tirons donc aucune conclusion sur la responsabilité de Nvidia. " + conf("spéculatif") +
      " pour toute extrapolation."),
]
deep_tbl = table([
    ["Acteur", "Position rapportée", "Source et nature"],
    ["Nvidia / Huang", "N’a pas vendu à un client qu’elle croyait relais vers la Chine", "Déclaration préparée " + ref(31)],
    ["Meeks (démocrate)", "Huang a admis un détournement de puces", "Déclaration d’élu " + ref(30)],
    ["Mast (président)", "« Cécité volontaire » ; accès non surveillé à des appareils", "Déclaration d’élu " + ref(31)],
    ["Sénat", "Audition invitée le 3/12 ; date non arrêtée", "Presse " + ref(28, 29)],
], [56, 108, (FULLW - 16) / 2 - 164])
deep2 = [deep_tbl,
         P("Positions rapportées par les protagonistes, non vérifiées par HUGINN.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Contenir</b> : les auditions se concluent sans nouvelle règle ; le marché ne réagit pas. "
           + conf("probable")),
         P("<b>B. Durcir</b> : le Congrès ou l’administration impose une vérification de la destination finale des "
           "puces ; les marges des revendeurs et des assembleurs sont touchées. " + conf("spéculatif")),
         P("<b>C. Rompre</b> : des sanctions visent des clients précis ou des routes de transit. "
           + conf("spéculatif")),
         P("<i>Indicateurs à suivre : les auditions du 2 et du 3 décembre, l’emploi du 4 décembre qui commande les taux, "
           "toute annonce de règle d’exportation.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Savoir où vont les puces : le point faible de l’IA mondiale", "title"), Spacer(0, 2),
              P("Onze heures d’audition ont rappelé que vendre une puce ne suffit pas : encore faut-il prouver "
                "où elle finit. Ce que disent les faits, et ce qu’ils taisent.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le marché récompense la demande en puces, la politique en demande la traçabilité. "
                       "<b>Tant qu’un accélérateur peut changer de pays sans laisser de trace, la contrainte "
                       "portera sur les vendeurs, pas sur les acheteurs.</b> Objection : la diversion est difficile à "
                       "prouver, et les élus n’ont pas la même vision de ce qui est « diversion ». " + conf("probable") +
                       " pour la lecture de court terme.")),
])

# ------------------------------------------------------------------ 8. opportunité
def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


opp_rows = [
    opp("Problème", "L’audition de Jensen Huang a posé la question de la destination finale des puces d’IA. " + ref(28, 30) +
        " Un revendeur ou un intégrateur qui expédie des accélérateurs à travers plusieurs pays doit pouvoir prouver où ils "
        "arrivent, à qui, et pour quel usage. Les sources lues ne disent pas comment cette preuve est fournie aujourd’hui."),
    opp("Client", "Des distributeurs, intégrateurs et exploitants de centres de données de taille moyenne, hors des "
        "grands groupes, qui achètent ou revendent du matériel de calcul et n’ont pas de service de conformité "
        "dédié."),
    opp("Solution", "Un service de traçabilité : numéro de série, certificat de destination, contrôle périodique à "
        "distance de la présence physique et de l’usage déclaré, avec un journal d’audit consultable par un "
        "auditeur ou une autorité."),
    opp("Marché", "Non chiffré dans nos sources. L’audition ne donne ni le volume de puces concernées, ni le coût d’une "
        "non-conformité. Toute taille de marché serait une invention."),
    opp("Concurrence", "Éditeurs de logiciels de conformité commerciale, cabinets de conseil, fabricants de puces "
        "et leurs propres systèmes de suivi. Nos sources n’en citent aucun ; ils existent probablement, et la "
        "différenciation devra venir de la preuve technique, pas de la déclaration."),
    opp("Modèle", "Abonnement par parc de machines suivi ; prestation d’audit ponctuelle ; à terme, certification "
        "reconnue par des assureurs ou des autorités."),
    opp("Obstacles", "Absence de règle précise ; dépendance à l’accès aux machines, que les fabricants ou les clients "
        "peuvent refuser ; risque juridique de se retrouver à garantir une conformité que personne n’a "
        "définie ; confidentialité des clients. Rien de ceci n’a été vérifié pays par pays."),
    opp("Premier test", "En six semaines : interroger vingt revendeurs et cinq cabinets de conformité sur leur "
        "façon actuelle de prouver une destination finale, et ce qu’ils paieraient pour un journal d’audit. Critère "
        "d’arrêt : moins de cinq acteurs prêts à payer, ou une règle qui impose une solution du fabricant."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Prouver où vont les puces : un service de traçabilité pour revendeurs d’IA", "title"),
              Spacer(0, 2),
              P("Quand l’IA devient un enjeu de sécurité nationale, le vendeur doit prouver la destination de ce qu’il vend. "
                "Un besoin possible, mais encore sans règle claire.", "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("L’idée est plausible mais fragile : elle dépend d’une règle qui n’existe pas encore. "
                       "<b>Sans obligation, la traçabilité reste une assurance que peu achètent ; avec une obligation, "
                       "elle devient un marché capté par les fabricants.</b> "
                       + conf("spéculatif") + " pour le marché ; " + conf("probable") + " pour l’existence du besoin.",
                       title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Le <b>taux neutre</b> (souvent noté r*) est le taux d’intérêt réel qui ne stimule ni ne freine l’économie quand elle "
      "est au plein emploi et que l’inflation est à sa cible. Une banque centrale qui fixe son taux au-dessus du taux "
      "neutre freine l’activité ; au-dessous, elle la soutient."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Quand les marchés attendent une hausse de la Fed le 9 décembre avec un 10 ans à 5,05 %, la question n’est pas "
      "seulement « combien ? », mais « par rapport à quoi ? ». Si le taux neutre est élevé, un taux directeur "
      "modeste n’est pas restrictif ; s’il est bas, la même hausse est lourde. " + ref(3, 8)),
    P("Pourquoi on ne le voit pas", "sub"),
    P("Le taux neutre ne s’observe pas. Il s’estime avec des modèles qui donnent des valeurs différentes, et la même "
      "économie peut paraître normale ou surchauffée selon le modèle retenu. HUGINN n’a consulté aucune estimation "
      "officielle pour cette édition."),
    P("Lire les chiffres de la semaine", "sub"),
    P("Un ISM à 55,4, des offres d’emploi à 7,74 millions et des actions à leurs sommets sont difficiles à "
      "concilier avec un taux restrictif. " + ref(3, 11, 13) + " <i>Si l’économie accélère malgré des taux qui montent, "
      "l’explication la plus simple est que le taux neutre est plus haut que ne le croient les modèles, et donc que "
      "la Fed n’est pas aussi restrictive qu’elle le dit.</i> " + conf("spéculatif")),
    P("À ne pas confondre", "sub"),
    P("Le taux neutre n’est pas la prime de terme (concept du 1er décembre), qui concerne les taux longs ; "
      "il n’est pas non plus la probabilité d’une décision de la Fed (28 novembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– L’emploi américain du 4 décembre : un chiffre fort renforcerait la thèse d’un taux neutre élevé. " + ref(11), "bodyl"),
    P("– La conférence de presse de la Fed le 9 : les mots employés sur le niveau de taux jugé « neutre ».", "bodyl"),
    P("– L’inflation sous-jacente de la zone euro à 2,4 %, qui change le niveau neutre de la BCE. " + ref(15), "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le taux neutre", "title"),
              Spacer(0, 2),
              P("Quand une banque centrale monte ses taux, freine-t-elle vraiment ?", "dek"), Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le taux neutre est la boussole que tout le monde utilise et que personne ne lit. "
                       "<b>Si l’économie américaine résiste à des taux qui montent, la Fed ne mesure peut-être "
                       "pas la même chose que le marché.</b> C’est la grille de lecture à garder pour la "
                       "semaine de la Fed.", title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Les actions n’ont pas peur des taux : le 10 ans passe 5 % et le Nasdaq gagne 1,3 %. " + ref(2, 3), "bodyl"),
    P("– L’énergie fait l’inflation : la zone euro recule à 3,7 % avec le pétrole, puis le pétrole remonte. "
      + ref(14, 5), "bodyl"),
    P("– Le risque de l’IA est devenu politique : onze heures d’audition, un marché qui monte quand même. "
      + ref(28, 30, 12), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mercredi 2 : audition du juriste de Nvidia. Jeudi 3 : audition possible au Sénat. Vendredi 4 : emploi américain, "
      "puis décompte final espagnol du 4 au 7. " + ref(22, 28, 31)),
    P("Moyen terme (décembre à janvier)", "sub"),
    P("Fed le 9, indices le 11, BCE le 17, Cortes le 23 décembre ; investiture espagnole vers le 7-9 janvier. "
      + ref(17, 22, 34)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Un emploi américain solide qui porte la Fed à 50 pb. " + conf("spéculatif"), "bodyl"),
    P("– Une opération iranienne contre le blocus ou le trafic. " + ref(23, 24) + " " + conf("spéculatif"), "bodyl"),
    P("– Une règle d’exportation de puces plus dure. " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Si le pétrole redescend, la BCE et les ménages européens gagnent de la marge. " + ref(5, 14), "bodyl"),
    P("– Les services de traçabilité de puces (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– L’écart entre actions et taux : sur plusieurs semaines, pas sur une séance. " + ref(2, 3), "bodyl"),
    P("– Le flux de pétroliers à travers Ormuz (55 % d’avant-guerre selon un suivi). " + ref(5), "bodyl"),
    P("– La forme d’un accord PP-Vox. " + ref(21, 22), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Consolidation", "Emploi proche des attentes, pas d’incident à Ormuz, auditions sans règle nouvelle",
     "Fed +25 pb le 9 ; le 10 ans se stabilise vers 5 %"],
    ["B. Surchauffe", "Emploi fort, JOLTS et ISM élevés, Brent au-dessus de 95 $",
     "Paris sur 50 pb ; dollar et taux plus haut ; or sous 3 600 $"],
    ["C. Rechute", "Opération iranienne, ou règle d’exportation brutale, ou 10 ans bien au-dessus de 5 %",
     "Retour de la vente sur l’IA ; le pétrole reprend sa prime"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où la Fed, l’Iran et le Congrès décident de ce que vaut un marché qui monte.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : les marchés prennent des risques de politique pour du bruit tant que rien ne "
               "change. <b>Le 9 décembre, la Fed dira si elle suit une économie qui ne ralentit pas ; le marché "
               "a déjà parié qu’elle suivra.</b> Objection : un marché qui n’a pas peur d’un 10 ans à 5 % "
               "peut avoir raison, si les bénéfices de l’IA suivent. "
               + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "Nvidia Rallies, Bloom Energy Soars 17%: Stock Market Today", "Benzinga", "01/12/2026",
        "https://www.benzinga.com/markets/equities/26/12/63760491/stock-market-today-nvidia-bloom-energy-spacex-oil-yields",
        "secondaire"),
    src(2, "Nasdaq rises 1.3% as AI stocks rally and the 10-year yield closes above 5%", "mlq.ai", "01/12/2026",
        "https://mlq.ai/news/nasdaq-rises-13-as-ai-stocks-rally-and-the-10-year-yield-closes-above-5/", "secondaire"),
    src(3, "The 10-Year Treasury Is Back Above 5%. Stocks Rallied Anyway", "Benzinga", "01/12/2026",
        "https://www.benzinga.com/markets/bonds/26/12/63774130/10-year-treasury-yield-breaks-5-percent-again-stocks-rally-growth",
        "secondaire"),
    src(4, "Dow Rises 112 Points to 50,935 as Oil Jumps 5% on Hormuz Attacks and the 10-Year Treasury Yield Breaks 5% Again",
        "cbnc.com (domaine à ne pas confondre avec CNBC ; identité de l’éditeur non vérifiée)", "01/12/2026",
        "https://cbnc.com/dow-rises-112-points-50935-oil-jumps-5-percent-hormuz-10-year-yield-breaks-5-percent/", "secondaire"),
    src(5, "Brent settles at $94.79 and WTI at $86.41 as Hormuz tanker attacks lift oil nearly 5%", "US News America",
        "01/12/2026 (date non lue)",
        "https://usnewsamerica.com/brent-settles-at-94-79-and-wti-at-86-41-as-hormuz-tanker-attacks-lift-oil-nearly-5/",
        "secondaire"),
    src(6, "Oil Settles 4.81% Higher at $94.79 as Bitcoin Slips Below $61K", "Altcoin Buzz", "01/12/2026 (date non lue)",
        "https://www.altcoinbuzz.io/oil-settles-4-81-higher-at-94-79-as-bitcoin-slips-below-61k", "secondaire"),
    src(7, "Bitcoin Price Holds Near $60,500 As Yields Top 5%", "Bitcoin Magazine", "01/12/2026 (date non lue)",
        "https://bitcoinmagazine.com/markets/bitcoin-price-60500-treasury-yields", "secondaire"),
    src(8, "US Dollar Index Holds Near 104.75 as Markets Price 88.4% Chance of Fed Hike", "FinScans", "02/12/2026",
        "https://finscans.com/news/2026/12/02/us-dollar-index-holds-near-10475-as-markets-price-884", "secondaire",
        reconstructed=True),
    src(9, "Gold Slips Below $3,600 as US Dollar Hits Highest Level Since March 2025", "FinScans", "02/12/2026",
        "https://finscans.com/news/2026/12/02/gold-slips-below-3600-as-us-dollar-hits-highest-level-since", "secondaire",
        reconstructed=True),
    src(10, "Gold, Bitcoin, and Oil: Navigating the December Fed gauntlet after a bruising November", "FXStreet",
        "01/12/2026",
        "https://www.fxstreet.com/analysis/gold-bitcoin-and-oil-navigating-the-december-fed-gauntlet-after-a-bruising-november-202612010924",
        "secondaire"),
    src(11, "Gold Price Forecast: XAU/USD Hovers Near $3,600 as Job Openings Revive Half-Point Hike Bets", "FX Leaders",
        "02/12/2026",
        "https://www.fxleaders.com/news/2026/12/02/gold-price-forecast-xau-usd-hovers-near-3600-as-job-openings-revive-half-point-hike-bets/",
        "secondaire"),
    src(12, "US Stock Market Trends (December 2): Philadelphia Semiconductor Index Surges 4.71%, S&P 500 Posts Third Consecutive Day…",
        "TechFlow", "02/12/2026 (heure de Pékin)",
        "https://www.techflowpost.com/en-US/article/35853/us-stocks-dec-2-phlx-semi-index-up-4-71-sp500-3-day-rally-buffett-dies",
        "secondaire"),
    src(13, "Nasdaq Defies 5% Yield Barrier as Cerebras-Nvidia Deal and Crypto Rebound Fuel Tech Rally", "Finexus",
        "01/12/2026 (date non lue)", "https://api.finexus.net/api/news/earnings/131105/html", "secondaire"),
]))
G.append(("Économie mondiale", [
    src(14, "Euro area annual inflation down to 3.7%", "Eurostat", "01/12/2026 (estimation rapide)",
        "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-01122026-ap", "primaire"),
    src(15, "Euro Area Inflation Slows to 3.7% in November in Eurostat Flash Estimate", "Edge Consultancy",
        "01/12/2026 (date non lue)", "https://edgeconsultancykw.com/euro-area-flash-inflation-november-2026/", "secondaire"),
    src(16, "Eurozone Inflation Slows to 3.7% in November as Energy Eases", "Trading and Investment News",
        "01/12/2026 (date non lue)", "https://www.tradingandinvestmentnews.co.uk/eurozone-inflation-3-7-november/",
        "secondaire"),
    src(17, "Eurozone Inflation Slows More Than Expected; ECB Rate Hike Remains on Track", "Morningstar",
        "01/12/2026 (date non lue)",
        "https://global.morningstar.com/en-nd/economy/eurozone-inflation-slows-more-than-expected-ecb-rate-hike-remains-track",
        "secondaire"),
    src(18, "Eurozone inflation rises to 4.0% in October, hitting highest level in 3 years", "StockAnalysis",
        "04/11/2026", "https://stockanalysis.com/news/eurozone-inflation-rises-october-2026/", "secondaire"),
]))
G.append(("Géopolitique", [
    src(19, "Spain’s Right-Wing Bloc Wins Parliamentary Majority as PP Opens Talks with Vox", "Particle",
        "01/12/2026 (date non lue)",
        "https://particle.news/story/spains-rightwing-bloc-wins-parliamentary-majority-as-pp-opens-talks-with-vox",
        "secondaire"),
    src(20, "VOX’s Abascal Confirms Coalition Talks Have Begun, Vows to Put ‘Spaniards First’", "Breitbart (média partisan)",
        "01/12/2026", "https://www.breitbart.com/politics/2026/12/01/vox-leader-abascal-confirms-coalition-talks-have-begun-vows-to-put-spaniards-first/",
        "secondaire"),
    src(21, "Feijóo paves the way to La Moncloa with Abascal’s votes and Vox demands “national priority” and “remigration”",
        "El Constitucional", "01-02/12/2026 (date non lue)",
        "https://www.elconstitucional.es/en/national/feijoo-paves-the-way-to-moncloa-with-abascal-votes-and-the-far-right-vox-already-demands-national-priority-and-remigration-before-negotiating-the-government_11003_102.html",
        "secondaire"),
    src(22, "The PP faces the negotiation with Vox without reservations and asks the PNV to stop giving lessons in governing",
        "Demócrata", "01-02/12/2026 (date non lue)",
        "https://www.democrata.es/en/politics/the-pp-faces-negotiations-with-vox-to-form-government/", "secondaire"),
    src(23, "Iran’s Hormuz missiles in focus as Tehran vows to break blockade", "The New Arab", "01-02/12/2026 (date non lue)",
        "https://www.newarab.com/analysis/irans-hormuz-missiles-focus-tehran-vows-break-blockade", "secondaire"),
    src(24, "Iran to Carry Out Plan to Break U.S. Blockade, Official Says. It Could Target Civilian Interests.", "IBTimes",
        "01-02/12/2026 (date non lue)", "https://www.ibtimes.com/iran-plans-break-us-blockade-strait-hormuz-3810347",
        "secondaire"),
    src(25, "Iran raises temperature in Strait of Hormuz, testing Trump’s strategic patience", "The Hill",
        "01-02/12/2026 (date non lue)",
        "https://thehill.com/policy/international/6249815-iran-threatens-break-hormuz-blockade-data-centers/", "secondaire"),
    src(26, "Iran Smuggles $1 Billion In Oil Through The US Blockade", "House of Saud (relais d’une enquête du WSJ)",
        "date non lue", "https://houseofsaud.com/iran-oil-products-blockade-leak-wsj/", "secondaire"),
    src(27, "Natural Gas and Oil Forecast: Brent Eyes $96.51 as Hormuz Mines Lift Oil", "FXEmpire",
        "01/12/2026 (date non lue)",
        "https://www.fxempire.com/forecasts/article/natural-gas-and-oil-forecast-brent-eyes-96-51-as-hormuz-mines-lift-oil-1649034",
        "secondaire"),
]))
G.append(("Technologie et IA", [
    src(28, "Nvidia’s Huang to defend China chip sales amid scandal", "Axios", "01/12/2026",
        "https://www.axios.com/2026/12/01/jensen-huang-hearing-capitol-hill", "secondaire"),
    src(29, "Lawmakers want more from Huang after daylong interview", "Roll Call", "01/12/2026",
        "http://www.rollcall.com/2026/12/01/lawmakers-want-more-from-huang-after-daylong-interview", "secondaire"),
    src(30, "Nvidia’s Huang was evasive, denied he shared secrets, say U.S. lawmakers who grilled him", "CBC",
        "01-02/12/2026 (date non lue)", "https://www.cbc.ca/news/world/jensen-huang-nvidia-congress-9.7442890",
        "secondaire"),
    src(31, "Jensen Huang Admitted To Leaving Devices Alone With Suspected Chinese Asset, House Foreign Affairs Chair Says",
        "HuffPost", "01-02/12/2026 (date non lue)",
        "https://www.huffpost.com/entry/jensen-huang-nvidia-house-interview_n_6b0f9000e4b0df7d9582f1f1", "secondaire"),
    src(32, "Nvidia CEO Jensen Huang begins a week of congressional testimony", "NBC News", "01/12/2026 (date non lue)",
        "https://www.nbcnews.com/business/corporations/nvidia-jensen-huang-congressional-testimony-rcna612061",
        "secondaire"),
    src(33, "Huang on Hill: Stocks Up as Nvidia CEO Testifies", "Charles Schwab", "01/12/2026 (date non lue)",
        "https://www.schwab.com/learn/story/stock-market-update-open", "secondaire"),
    src(34, "Anthropic’s IPO Debut Put Its AI Growth Story To The Test", "Finimize", "nov.-déc. 2026 (date non lue)",
        "https://finimize.com/content/ant-asset-snapshot", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 2 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : pages non ouvertes (accès réseau restreint), faits tirés d’extraits ; une seule source primaire "
             "(Eurostat) ; écarts entre sources signalés dans le texte ; ISM et JOLTS non recoupés avec les sites officiels ; "
             "sources 4, 20 et 26 d’éditeur secondaire ou partisan. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
