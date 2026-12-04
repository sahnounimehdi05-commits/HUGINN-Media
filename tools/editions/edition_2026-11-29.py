"""HUGINN Daily Brief — édition n° 007, dimanche 29 novembre 2026 (parue en différé le 30 novembre)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import huginn_tpl  # noqa
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-11-29.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Dimanche 29 novembre 2026"
ED = "Édition n° 007"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "007")

HEADLINE = ("Novembre s’achève en repli malgré le rebond, le bitcoin vit son pire mois depuis 2022 "
            "et l’Espagne vote en nombre")


# Graphique de couverture : variations négatives (le gabarit ne trace que des hausses).
def draw_bar_chart_signed(c, ytop, ch):
    c.setFillColor(INK)
    c.setFont("Spectral-Regular", 11.2)
    c.drawString(M, ytop - 13, fr(ch["title"], False))
    np_ = Paragraph(fr(ch["note"]), ParagraphStyle("cn", fontName="Spectral-Italic", fontSize=6.8, leading=8.2,
                                                    textColor=GREY))
    _, nh = np_.wrap(FULLW, 40)
    np_.drawOn(c, M, ytop - 17 - nh)
    y = ytop - 24 - nh
    lab_w = 120
    x0 = M + lab_w + 6
    xw = FULLW - lab_w - 60
    bh, gap = 9.5, 4.6
    bars = ch["bars"]
    total_h = len(bars) * (bh + gap)
    xmax, step = ch["xmax"], ch["step"]
    c.setStrokeColor(LIGHT); c.setLineWidth(0.4)
    v = 0
    while v <= xmax + 1e-9:
        xx = x0 + xw * v / xmax
        c.line(xx, y + 2, xx, y - total_h)
        c.setFont("Spectral-Regular", 6); c.setFillColor(GREY)
        c.drawCentredString(xx, y - total_h - 9, "0" if v == 0 else ("−" + f"{v:.0f}" + NB + "%"))
        v += step
    for i, (lab, val, col) in enumerate(bars):
        yy = y - (i + 1) * (bh + gap) + gap / 2
        c.setFillColor(INK); c.setFont("Spectral-Regular", 7.4)
        c.drawRightString(x0 - 6, yy + 2.6, fr(lab, False))
        c.setFillColor(col)
        c.rect(x0, yy, xw * abs(val) / xmax, bh, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont("Spectral-SemiBold", 7)
        c.drawString(x0 + xw * abs(val) / xmax + 4, yy + 2.6, fr(f"−{abs(val):.1f} %".replace(".", ",")))
    c.setStrokeColor(INK); c.setLineWidth(0.7)
    c.line(x0, y + 2, x0, y - total_h)
    return y - total_h - 16


huginn_tpl.draw_bar_chart = draw_bar_chart_signed

# ------------------------------------------------------------------ 1. couverture
cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Données arrêtées le 29/11/2026 à 20 h (heure de Paris) · paraît en différé le 30 novembre",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("La meilleure semaine de Wall Street depuis avril 2025 n’a pas suffi : le S&P 500 perd 3,7 % sur le mois, "
         "le Nasdaq environ 5 %. Le bitcoin recule de 22,7 % et ses fonds indiciels subissent des retraits records. "
         "Marchés fermés ce dimanche : l’Espagne vote avec une participation inédite et l’OPEP+ doit fixer 2027."),
    chart=dict(
        title="Recul sur le mois de novembre 2026, au 27 novembre",
        note=("Rouge : pétrole et cryptoactif · gris : indices américains. Bitcoin : du 31/10 au 29/11 "
              "(DigitalToday). Brent : calcul HUGINN sur un règlement « de près de 118 $ » le 30/10 (Admirals). "
              "Nasdaq : calcul HUGINN (Coinpaper, Live Trading News). Le mois boursier se termine lundi 30. "
              "Pas de photographie."),
        bars=[("Bitcoin", -22.7, RED), ("Brent (janvier), ≈", -19.1, RED),
              ("Nasdaq Composite", -5.1, GREY), ("S&P 500", -3.7, GREY)],
        xmax=25, step=5),
    big=dict(value="−11,6 %",
             label="Repli maximal du S&P 500 depuis son record, atteint le 20 novembre",
             note=("Calcul de History of Market, sur le record de clôture du 6 octobre (7 818,93). Au 27 novembre, "
                   "l’indice n’en est plus qu’à 6,67 % (Live Trading News). Voir le concept du jour, page 9.")),
    stories=[
        ("Un mois perdu, une semaine gagnée",
         "S&P 500 −3,7 % sur novembre malgré +5,6 % la dernière semaine ; le Nasdaq reste 12,6 % sous son record."),
        ("Bitcoin : −22,7 % en novembre",
         "Pire mois depuis juin 2022 si rien ne change lundi ; 5,78 Md$ sortis des fonds indiciels, un record."),
        ("Espagne : 45,74 % à 14 h",
         "Participation la plus haute jamais relevée à cette heure ; 68 % à 18 h, 15 points de plus qu’en 2023."),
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
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, P(text, "bodyl", leftIndent=12, rightIndent=62, spaceAfter=5.5)]


items = []
items += item(1, "Novembre finit en repli, malgré la meilleure semaine depuis avril 2025", "Marchés", "probable",
              "Le S&P 500 passe de 7 580,07 points le 30 octobre à 7 297,49 le 27 novembre, soit −3,7 %, après avoir "
              "gagné 5,6 % la dernière semaine. " + ref(2, 4) + " Le Nasdaq recule d’environ 5,1 % (calcul HUGINN). "
              + ref(3, 6) + " <i>Le mois boursier se termine lundi : une séance peut encore déplacer ces chiffres.</i>")
items += item(2, "Bitcoin : −22,7 % sur le mois, retraits records des fonds indiciels", "Marchés", "probable",
              "De 77 424 $ fin octobre à environ 59 846 $ le 29 novembre, le pire mois depuis juin 2022 se dessine. "
              + ref(7) + " Les fonds indiciels au comptant ont perdu 5,78 Md$ en novembre, contre un record "
              "précédent de 4,51 Md$ en juin ; dimanche à 19 h 16, le bitcoin cote 60 088 $. " + ref(8))
items += item(3, "Taux et pétrole : la semaine sauve les apparences, pas le mois", "Marchés", "probable",
              "Le rendement à 10 ans américain clôture à 4,936 % ; le Brent de janvier règle à 95,44 $ (+3,10 % sur "
              "la semaine). " + ref(6) + " Il cotait près de 118 $ le 30 octobre, soit un recul d’environ 19 % sur "
              "novembre (calcul HUGINN). " + ref(12))
items += item(4, "Black Friday : 13,1 Md$ en ligne aux États-Unis, un record", "Économie", "probable",
              "Selon Adobe, les achats en ligne progressent de 11 % sur un an, au-dessus de sa prévision de 12,9 Md$. "
              + ref(10, 9) + " Les visites en magasin reculent de 2,2 % selon PassBy, chiffre relayé et non vérifié à "
              "la source. " + ref(10) + " <i>En dollars courants : une partie de la hausse est de l’inflation.</i>")
items += item(5, "Inflation américaine : 3,8 % en octobre, la Fed attendue en hausse", "Économie", "probable",
              "L’indice des prix PCE progresse de 3,8 % sur un an ; " + ref(3, 5) + " hors énergie et alimentation, "
              "3,3 % pour 3,2 % attendus. " + ref(1) + " Les contrats à terme donnent 99 % de chances d’une hausse de "
              "taux le 9 décembre et environ 65,9 % d’une seconde en janvier. " + ref(5))
items += item(6, "Espagne : participation record à mi-journée", "Géopolitique", "confirmé",
              "Selon les données officielles, 45,74 % des électeurs avaient voté à 14 h, contre 40,48 % en 2023 à la "
              "même heure ; à 18 h, 68 %, quinze points de plus. " + ref(11) + " Les bureaux ferment à 20 h, heure "
              "d’arrêt de nos données : les résultats sont traités dans l’édition n° 008.")
items += item(7, "OPEP+ : réunion dimanche, aucun cadre de production au-delà du 31 décembre", "Géopolitique",
              "probable",
              "Les ministres doivent fixer 2027 à partir d’un audit des capacités. L’Irak réclame une référence de "
              "6 millions de barils par jour, plus de 35 % au-dessus de son quota de 4,431 millions. " + ref(13) +
              " Une autre source lui prête une capacité revendiquée de 5,2 millions. " + ref(12))
items += item(8, "Starlink : SpaceX dément un article du Washington Post sur l’Iran", "Technologie", "probable",
              "Le quotidien affirme que l’Iran a utilisé Starlink pour piloter des drones contre les forces "
              "américaines ; SpaceX parle d’un récit « patently false » et le Pentagone dit ne pas connaître le "
              "rapport cité. " + ref(15))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction ; elle paraît en différé le 30 novembre, les données restant celles connues "
          "le dimanche 29 à 20 h. Marchés fermés : les cours sont ceux de la clôture du vendredi 27 novembre, sauf "
          "le bitcoin. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour clore novembre", "title"),
              Spacer(0, 2),
              P("Un dimanche sans cotation : l’heure du bilan mensuel, d’un scrutin espagnol et d’une réunion de "
                "l’OPEP+ dont l’issue tombera après l’arrêt de nos données.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

# ------------------------------------------------------------------ 3. marchés
mk_table = table([
    ["Indicateur", "Dernier niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500", "7 297,49", "+1,60 % · mois −3,7 %", "Clôture 27/11 ; mois depuis le 30/10 " + ref(6, 2, 4)],
    ["Nasdaq Composite", "24 129,50", "+2,31 % · mois ≈ −5,1 %", "Clôture 27/11 ; mois : calcul HUGINN " + ref(6, 3)],
    ["Dow Jones", "50 774,94", "semaine +5,5 %", "Clôture 27/11 ; mois non relevé " + ref(5)],
    ["Russell 2000", "2 750,30", "semaine +6,5 %", "Clôture 27/11 " + ref(5)],
    ["CAC 40", "8 108,74", "+1,61 %", "Clôture du jeudi 26/11 ; celle du 27 non lue " + ref(5)],
    ["VIX (volatilité)", "23,81", "semaine −33,66 %", "Clôture 27/11 ; 35,9 au plus haut le 20/11 " + ref(6, 4)],
    ["Rendement du Trésor 10 ans", "4,936 %", "semaine +2,4 pb", "Clôture 27/11 " + ref(6)],
    ["OAT 10 ans", "4,70 %", "écart avec le Bund : 143 pb", "En séance, 27/11 " + ref(5)],
    ["EUR/USD", "1,0972", "non relevée", "Fin de semaine " + ref(6)],
    ["Or (once)", "≈ 3 635 $", "semaine +3,51 %", "Niveau indicatif 27/11 ; variation : contrat à terme " + ref(5, 6)],
    ["Brent (janvier)", "95,44 $", "semaine +3,10 % · mois ≈ −19 %", "Règlement 27/11 ; mois : calcul HUGINN " + ref(6, 12)],
    ["WTI (janvier)", "83,08 $", "−0,40 %", "Règlement 27/11 " + ref(6)],
    ["Bitcoin", "60 088 $", "mois −22,7 %", "29/11, 19 h 16 (marché continu) " + ref(8, 7)],
], [112, 70, 104, FULLW - 286])

mk_cols = [
    P("Un mois en trois temps", "sub"),
    P("Le S&P 500 culmine à 7 688,62 points le 4 novembre, tombe à 6 910,39 le 20, puis remonte à 7 297,49. "
      "Les semaines s’enchaînent ainsi : −2,7 %, +2,5 %, −8,6 % et +5,6 %. " + ref(2) + " Le 20 novembre, l’indice "
      "est 11,6 % sous son record d’octobre et le VIX, l’indice de la volatilité attendue, touche 35,9. " + ref(4)),
    P("Le lundi qui a tout changé", "sub"),
    P("Le rebond tient surtout en une séance : +4,7 % le lundi 23, meilleure journée depuis avril 2025, après la "
      "réintégration de Jensen Huang à la tête de Nvidia. " + ref(1, 4) + " <i>Le reste de la semaine a été plus "
      "laborieux : inflation, avertissements sur les marges de l’IA et propositions de droits de douane. Les "
      "actions ont gardé l’essentiel du gain de lundi, sans l’étendre.</i> " + ref(1)),
    P("Deux mesures pour une même semaine", "sub"),
    P("FinancialMarkets.com donne +5,7 % pour le S&P 500 sur la semaine, les autres sources +5,6 %. " + ref(1, 2, 6) +
      " Plus gênant, Coinpaper mesure le recul mensuel du Nasdaq à 7,28 % avant la séance de vendredi, à partir "
      "d’une clôture d’octobre à 25 437 points ; les seuils qu’il en déduit ne sont pas cohérents entre eux et "
      "nous ne les reprenons pas. " + ref(3)),
    P("Les taux montent avec les actions", "sub"),
    P("Le 10 ans finit à 4,936 %, 21,8 points de base sous sa clôture du 13 novembre mais en hausse sur la semaine. "
      "Selon Live Trading News, les obligations ont suivi les valeurs de l’IA plutôt que les statistiques. " + ref(6) +
      " En Europe, l’OAT à 10 ans rend 4,70 %, 143 points de base au-dessus du Bund. " + ref(5)),
    P("Bitcoin : le mois des sorties", "sub"),
    P("Sur 135 mois de données Coinbase depuis 2015, six seulement ont connu une baisse plus forte que les 22,7 % "
      "de novembre. " + ref(7) + " Les fonds indiciels au comptant ont perdu 1,64 Md$ sur les quatre séances de la "
      "semaine de Thanksgiving ; pour éviter un record mensuel de sorties, il faudrait 1,3 Md$ d’entrées lundi. "
      + ref(8) + " <i>Le bitcoin n’a pas profité du rebond des actions : +1,82 % seulement sur la semaine.</i> "
      + ref(6)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Novembre : un trou d’air, un rebond, et un bilan toujours négatif", "title"), Spacer(0, 2),
              P("Marchés fermés ce dimanche : bilan arrêté à la clôture du vendredi 27 novembre, à une séance de la "
                "fin du mois. Les écarts entre sources sont signalés.", "dek"), Spacer(0, 5), mk_table,
              P("Sources : voir numéros. Les niveaux « non relevés » n’ont pas été trouvés dans une source lue ; "
                "rien n’a été estimé. Les calculs HUGINN sont signalés comme tels.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Le mois de novembre a été une correction interrompue plutôt qu’une correction terminée. <b>Une "
                       "seule séance, celle du 23, porte l’essentiel du rebond ; tant qu’elle n’a pas de suite, le "
                       "bilan mensuel reste celui d’un marché qui doute de l’IA et attend une hausse de taux.</b> "
                       "Objection : les creux de marché se font souvent sur ce type de séance violente. "
                       + conf("probable") + " pour le constat.")),
])

# ------------------------------------------------------------------ 4. économie mondiale
bf = table([
    ["Indicateur (États-Unis)", "Valeur", "Source et nature"],
    ["Black Friday, en ligne", "13,1 Md$ (+11 %)", "Adobe, relayé " + ref(10)],
    ["Prévision d’Adobe (sept.)", "12,9 Md$ (+9,2 %)", "Adobe, relayé " + ref(9)],
    ["Black Friday, à 18 h 30 (ET)", "9,7 Md$ (+12,8 %)", "Pointage en cours de journée " + ref(9)],
    ["Visites en magasin", "≈ 930 M (−2,2 %)", "PassBy, relayé, non vérifié " + ref(10)],
    ["Thanksgiving–Cyber Monday", "47,5 Md$ (+7,4 %)", "Prévision Adobe " + ref(9)],
    ["Cyber Monday", "15,1 Md$ (+6,2 %)", "Prévision Adobe " + ref(9)],
], [92, 72, (FULLW - 16) / 2 - 164])

eco_cols = [
    P("Un Black Friday record, en dollars", "sub"),
    P("Les achats en ligne atteignent 13,1 Md$ selon Adobe Analytics, contre 11,8 Md$ un an plus tôt ; la société "
      "attendait 12,9 Md$. " + ref(10) + " Le pointage de 18 h 30 (heure de New York), 9,7 Md$ en hausse de 12,8 %, "
      "laissait déjà prévoir 13 à 13,4 Md$. Salesforce, qui mesure autrement, anticipait 18,7 Md$ aux États-Unis "
      "et 83 Md$ dans le monde. " + ref(9)),
    P("<i>Deux réserves. Ces montants sont en dollars courants, avec une inflation que la Company Chronicle situe à "
      "3,8 % ; et les visites en magasin reculent de 2,2 %, selon PassBy. Une partie de la croissance en ligne est "
      "donc un déplacement des achats plutôt qu’un surcroît de consommation.</i> " + ref(10) + " "
      + conf("spéculatif") + " pour l’interprétation.", "bodyi"),
    bf,
    P("Les montants relayés par la Company Chronicle n’ont pas été recoupés avec la dépêche Reuters lue [9].",
      "note"),
    P("Une inflation qui ne se détend pas", "sub"),
    P("L’indice des prix de la consommation des ménages (PCE), mesure préférée de la Fed, progresse de 3,8 % sur un "
      "an en octobre. " + ref(3, 5) + " Hors énergie et alimentation, il atteint 3,3 %, pour 3,2 % attendus, et la "
      "croissance du troisième trimestre est révisée à un rythme annualisé de 4,3 %. " + ref(1)),
    P("La Fed attendue en hausse le 9 décembre", "sub"),
    P("Les prix des contrats sur les fonds fédéraux (outil FedWatch du CME) donnent 99 % de chances d’une hausse de "
      "25 points de base le 9 décembre, pour une fourchette aujourd’hui de 3,75 % à 4,00 %, et environ 65,9 % "
      "d’une nouvelle hausse en janvier. " + ref(5) + " <i>Une économie qui croît à plus de 4 % avec une "
      "inflation proche de 4 % : le diagnostic de la Fed est simple, son exécution l’est moins pour les actifs "
      "qui ont prospéré sur des taux bas.</i>"),
    P("Europe : la France paie plus cher", "sub"),
    P("L’écart de 143 points de base entre les taux à 10 ans français et allemand rappelle que le coût de la dette "
      "reste un sujet hexagonal, quelle que soit la trajectoire de l’inflation. " + ref(5)),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Le consommateur américain dépense, l’inflation résiste, la Fed s’apprête à serrer", "title"),
              Spacer(0, 2),
              P("Un Black Friday record et un indice PCE à 3,8 % racontent la même histoire : une demande nominale "
                "solide, qui laisse peu de marge à la banque centrale.", "dek"), Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Le record du Black Friday n’est pas une bonne nouvelle pour tout le monde. <b>Une demande "
                       "nominale aussi ferme conforte la Fed dans une hausse de taux, ce qui pèse sur les actifs les "
                       "plus sensibles aux taux, à commencer par les valeurs de l’IA et le bitcoin.</b> Objection : la "
                       "baisse des visites en magasin suggère une consommation plus fragile que ne le disent les "
                       "chiffres en ligne. " + conf("probable") + " pour le lien avec la Fed.")),
])

# ------------------------------------------------------------------ 5. géopolitique
geo_table = table([
    ["Front", "État au 29/11, 20 h", "Ce qui ferait changer la lecture"],
    ["Espagne", "Participation de 68 % à 18 h, +15 points sur 2023 " + ref(11),
     "Une majorité absolue (176 sièges) pour un bloc, ou une impasse ; résultats dans l’édition n° 008"],
    ["OPEP+", "Réunion de dimanche, aucun cadre au-delà du 31/12 " + ref(13, 14),
     "Des références 2027 adoptées, ou un report ; Irak et Kazakhstan contestent l’audit"],
    ["Iran", "Article du Washington Post sur Starlink, démenti par SpaceX " + ref(15),
     "Une confirmation officielle, ou des auditions au Congrès"],
    ["Ormuz", "Flux du Golfe tombés vers 10 Mb/j à la mi-novembre " + ref(13),
     "Un retour vers 13,4 Mb/j, niveau du début du mois"],
], [52, 196, FULLW - 248])

geo_cols = [
    P("Espagne : le pays vote en masse", "sub"),
    P("Les données officielles relevées par Euronews font état de 45,74 % de participation à 14 h, contre 40,48 % "
      "à la même heure en 2023, le chiffre le plus élevé de la série historique à ce stade ; à 18 h, 68 %, soit "
      "quinze points de plus. Près de 36 millions d’électeurs sont inscrits ; en 2023, la participation finale avait "
      "dépassé 70 %. " + ref(11) + " <i>Une forte mobilisation dans un scrutin polarisé ne dit rien, à elle seule, du "
      "camp qui en profite.</i>"),
    P("OPEP+ : décider 2027 sans chiffres acceptés", "sub"),
    P("La réunion ministérielle de dimanche, la 42e, se tient avec le 69e comité de suivi ; l’accord du 1er "
      "novembre y avait renvoyé toutes les décisions sur 2027, et aucun cadre de production n’existe au-delà du "
      "31 décembre. " + ref(13) + " Le format diffère selon les sources : réunion virtuelle pour Wisevoter, à Vienne "
      "selon House of Saud ; Admirals indique qu’il n’était pas annoncé au 26 novembre. " + ref(14, 13, 12)),
    P("L’audit des capacités, nœud du différend", "sub"),
    P("L’Irak demanderait une référence de 6 millions de barils par jour, contre un quota de 4,431 millions et une "
      "capacité soutenable estimée à environ 4,9 millions par l’Agence internationale de l’énergie. La Russie, à "
      "l’inverse, a un quota (9,949 millions) supérieur à sa capacité estimée (9,3 millions). " + ref(13) + " Selon "
      "Admirals, citant Forbes, Bagdad revendique 5,2 millions et le Kazakhstan conteste aussi. " + ref(12) +
      " <i>Deux chiffres pour la même demande irakienne : l’écart n’est pas tranché.</i>"),
    P("Les prévisions de prix pour 2027", "sub"),
    P("Goldman Sachs attend un Brent à 88 $ en moyenne en 2027 et 78 $ en décembre 2027, Morgan Stanley 86,30 $, "
      "l’EIA 86 $ ; l’AIE prévoit un excédent d’offre d’environ 3,8 millions de barils par jour. " + ref(12, 13)),
    P("Iran : la question Starlink", "sub"),
    P("Le Washington Post rapporte qu’un rapport classifié, transmis l’été dernier au secrétaire à la Défense, "
      "décrit l’usage de Starlink par l’armée iranienne pour superviser des opérations de drones. SpaceX dément ; "
      "le Pentagone dit ne pas avoir connaissance d’un tel rapport. " + ref(15) + " Voir page 6."),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Madrid vote, Vienne délibère : deux décisions attendues dans la nuit", "title"),
              Spacer(0, 2),
              P("À l’heure où nos données s’arrêtent, ni le scrutin espagnol ni la réunion de l’OPEP+ n’ont livré "
                "leur verdict. Ce que l’on savait, et ce qui était en jeu.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Sources : voir numéros. Les issues du scrutin et de la réunion sont postérieures à "
                             "l’arrêt des données ; elles sont traitées dans l’édition n° 008.", "note")]),
])


# ------------------------------------------------------------------ 6. technologie 1/2
def qa(q, a):
    return [P(q, "h3", fontSize=10.6, leading=12.4, spaceBefore=4), P(a, "body")]


tech1 = []
tech1 += qa("1. Pourquoi Nvidia a-t-il bondi de 31 % lundi ?",
            "Son conseil d’administration a réintégré Jensen Huang comme directeur général ; l’action clôture lundi "
            "à 165,05 $ (+31,48 %). " + ref(1, 6) + " Les suites de cette réintégration sont traitées dans "
            "l’édition n° 008.")
tech1 += qa("2. Le rebond a-t-il tenu ?",
            "En partie : Nvidia finit la semaine à 150,49 $ (+19,88 %), encore 37,10 % sous son record de clôture "
            "de 239,24 $. " + ref(6) + " FinancialMarkets.com relève une clôture à 149,30 $ dès mercredi. " + ref(1))
tech1 += qa("3. Et les autres fabricants de puces ?",
            "L’indice PHLX des semi-conducteurs gagne 14,03 % lundi et 9,25 % sur la semaine. " + ref(6))
tech1 += qa("4. Qu’est-ce qui a freiné la suite ?",
            "Des chiffres d’inflation élevés, des avertissements sur les marges liées à l’IA, de nouvelles "
            "propositions de droits de douane et la hausse du coût du crédit des acteurs de l’IA. " + ref(1))
tech1 += qa("5. Les assistants d’IA font-ils vendre ?",
            "Selon Adobe, relayé, le trafic venu des assistants conversationnels et des navigateurs dotés d’IA a "
            "converti 68 % mieux qu’un an plus tôt pendant le Black Friday. " + ref(10) + " <i>Une conversion, pas "
            "un volume : on ignore la part de ces visites dans le total.</i>")
tech1 += qa("6. Que dit le Washington Post sur Starlink ?",
            "Que l’Iran a utilisé Starlink comme moyen de communication de secours pour superviser des attaques de "
            "drones, et qu’Elon Musk l’aurait appris en mars ; six militaires américains avaient été tués le 1er mars "
            "par une frappe de drone iranien au Koweït. " + ref(15))
tech1 += qa("7. Que répond SpaceX ?",
            "Que l’article est « patently false and grossly inaccurate », qu’aucun élément interne ni du Pentagone ne "
            "le corrobore, et réclame un rectificatif. L’heure du message n’a pas été lue ; la mise à jour de "
            "TechCrunch qui le rapporte date de 20 h 46, heure de Paris. " + ref(15))
tech1 += qa("8. Pourquoi l’affaire compte pour SpaceX ?",
            "Jim Himes, appelé à présider la commission du renseignement de la Chambre, l’inscrit sur la liste des "
            "questions auxquelles SpaceX devra répondre. " + ref(15) + " <i>Un fournisseur d’infrastructure civile "
            "devient un acteur de sécurité nationale, avec les contrôles qui vont avec.</i>")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Huit questions sur la fin de novembre : puces, assistants, satellites", "title"), Spacer(0, 2),
              P("Les semi-conducteurs ont porté le rebond de la semaine ; le week-end a ramené Starlink dans le "
                "débat sur la guerre avec l’Iran.", "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("La semaine rappelle que la valeur de l’IA en Bourse dépend encore de quelques personnes et "
                       "de quelques composants. <b>Un changement de dirigeant a suffi à faire gagner 31 % à Nvidia en "
                       "une séance ; c’est la mesure d’une concentration du risque, pas d’une solidité.</b> "
                       "Objection : la réaction mesure aussi l’importance réelle de l’entreprise pour le secteur. "
                       + conf("probable") + " pour le constat.")),
])

# ------------------------------------------------------------------ 7. technologie 2/2
deep = [
    P("Ce qui s’est passé", "sub"),
    P("Le 20 novembre, le S&P 500 touche 6 910,39 points, 11,6 % sous son record du 6 octobre, et le VIX monte à "
      "35,9. " + ref(4, 2) + " Les valeurs de semi-conducteurs mènent la baisse, sur fond de doutes quant au "
      "rendement des dépenses d’IA et de resserrement monétaire. " + ref(3)),
    P("Le déclencheur du rebond", "sub"),
    P("Lundi 23, la réintégration de Jensen Huang fait bondir Nvidia de 31,48 % et l’indice des semi-conducteurs "
      "de 14,03 % ; le S&P 500 gagne 4,73 %. " + ref(6) + " C’est la meilleure séance de l’indice depuis avril "
      "2025. " + ref(1, 4)),
    P("Ce que le rebond n’a pas réparé", "sub"),
    P("Au 27 novembre, le Nasdaq reste 12,57 % sous son record et Nvidia 37,10 % sous le sien. " + ref(6) +
      " Sur le mois, le Nasdaq recule d’environ 5,1 % (calcul HUGINN). " + ref(3, 6) + " <i>Le rebond a effacé "
      "moins de la moitié de la chute des valeurs de l’IA.</i>"),
    P("Le signal des taux", "sub"),
    P("Les obligations ont suivi les valeurs de l’IA plus que les statistiques : le 10 ans a baissé mercredi avec "
      "les puces, puis remonté d’environ 8 points de base vendredi. " + ref(6) + " <i>Quand les taux et les actions "
      "de l’IA évoluent ensemble, c’est que le marché voit dans l’IA un moteur de la croissance elle-même, pas un "
      "simple secteur.</i> " + conf("spéculatif") + " pour l’interprétation."),
]
deep_tbl = table([
    ["Mesure", "Valeur", "Source et nature"],
    ["Nvidia, lundi 23/11", "165,05 $ (+31,48 %)", "Clôture " + ref(6, 1)],
    ["Nvidia, semaine", "150,49 $ (+19,88 %)", "Clôture 27/11 " + ref(6)],
    ["Nvidia vs record", "−37,10 %", "Record de clôture 239,24 $ " + ref(6)],
    ["Semi-conducteurs (PHLX)", "+9,25 % (sem.)", "Dont +14,03 % lundi " + ref(6)],
    ["Nasdaq vs record", "−12,57 %", "Au 27/11 " + ref(6)],
    ["VIX", "23,81 (−33,66 %)", "Plus haut 35,9 le 20/11 " + ref(6, 4)],
], [92, 80, (FULLW - 16) / 2 - 172])
deep2 = [deep_tbl, P("Toutes les variations sont des clôtures, sauf mention. Le record de Nvidia est celui donné par "
                     "la source, sans date.", "note"),
         P("Analyse : trois scénarios pour décembre", "sub"),
         P("<b>A. Rebond confirmé</b> : les valeurs de l’IA prolongent leur hausse malgré la hausse de taux du 9 "
           "décembre, déjà attendue. " + conf("spéculatif")),
         P("<b>B. Rebond de soulagement</b> (le plus probable à court terme) : l’effet Huang s’épuise et les cours "
           "oscillent entre le creux du 20 novembre et le sommet de lundi. " + conf("probable")),
         P("<b>C. Rechute</b> : une inflation plus forte ou de nouveaux avertissements sur les marges ramènent les "
           "indices vers leurs plus bas. " + conf("spéculatif")),
         P("<i>Indicateur à suivre : la distance de Nvidia à son record, qui mesure ce qu’il reste à regagner (voir "
           "le concept du jour).</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Les puces en novembre : la chute, le sursaut, la distance qui reste", "title"), Spacer(0, 2),
              P("Un mois de baisse des semi-conducteurs, puis une séance à +14 % : ce que le rebond a regagné, et "
                "ce qu’il n’a pas regagné.", "dek"), Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Le marché des puces a réagi à une nouvelle de gouvernance comme à une révision de bénéfices. "
                       "<b>Tant que Nvidia reste plus d’un tiers sous son record, le rebond de lundi mesure surtout "
                       "un soulagement, pas un retour de la confiance.</b> Objection : un rebond de cette ampleur "
                       "après une capitulation, VIX à 35,9, marque parfois un vrai creux. " + conf("probable") +
                       " pour la lecture de court terme.")),
])


# ------------------------------------------------------------------ 8. opportunité
def opp(label, text):
    t = Table([[P(label, "tag", fontSize=9.4, leading=11), P(text, "body")]], colWidths=[78, FULLW - 78])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LIGHT)]))
    return t


opp_rows = [
    opp("Problème", "Depuis le 28 mai 2022, en France, une annonce de réduction de prix doit afficher comme prix "
        "antérieur le prix le plus bas pratiqué par le vendeur dans les 30 jours précédant la réduction ; en cas de "
        "réductions successives, celui d’avant la première. Les promotions trompeuses sont passibles de deux ans "
        "d’emprisonnement et de 300 000 € d’amende, et la DGCCRF annonce des contrôles notamment lors du Black "
        "Friday. " + ref(16) + " Pour un petit commerçant en ligne qui change ses prix souvent, retrouver ce prix "
        "de référence suppose un historique que beaucoup ne conservent pas."),
    opp("Client", "Les petites et moyennes boutiques en ligne, et les vendeurs tiers des places de marché, qui "
        "multiplient les opérations promotionnelles en fin d’année."),
    opp("Solution", "Un registre des prix : relevé quotidien et horodaté des prix de chaque produit, calcul "
        "automatique du prix de référence au sens de la règle des 30 jours, alerte avant toute publication d’un "
        "prix barré non conforme, et dossier exportable en cas de contrôle."),
    opp("Marché", "Non chiffré. Les volumes de l’e-commerce promotionnel sont importants (13,1 Md$ de ventes en ligne "
        "aux États-Unis le seul jour du Black Friday " + ref(10) + "), mais aucune source lue ne donne le nombre de "
        "vendeurs français concernés ni leur taux de non-conformité."),
    opp("Concurrence", "Fonctions intégrées aux plateformes de commerce, outils de suivi de prix et éditeurs de "
        "conformité. Aucun n’a été examiné dans nos sources : leur couverture de la règle des 30 jours reste à "
        "vérifier."),
    opp("Modèle", "Abonnement mensuel par boutique, indexé sur le nombre de références suivies ; module d’audit "
        "ponctuel avant les soldes et le Black Friday."),
    opp("Obstacles", "Une règle simple à intégrer pour les grandes plateformes, qui pourraient la proposer "
        "gratuitement ; des cas particuliers (produits périssables exclus de la règle " + ref(16) + ") ; une "
        "source officielle lue qui date de 2022 et que la page signale elle-même comme ancienne : le droit applicable "
        "est à vérifier sur Légifrance avant tout lancement."),
    opp("Premier test", "En quatre semaines : relever, pour cinquante boutiques en ligne françaises, les prix barrés "
        "des soldes d’hiver et les comparer à leur historique ; interroger vingt d’entre elles sur leur méthode. "
        "Critère d’arrêt : moins de dix boutiques sans méthode fiable, ou aucune prête à payer."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Un registre des prix de référence pour les promotions en ligne", "title"),
              Spacer(0, 2),
              P("Quand les ventes du Black Friday battent des records, la règle des 30 jours sur les prix barrés devient "
                "un risque juridique concret pour les petits vendeurs.", "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("L’opportunité tient à une contrainte réglementaire claire et à un usage saisonnier intense. "
                       "<b>Sa faiblesse est d’être une fonctionnalité plus qu’un produit : si les plateformes "
                       "l’intègrent, l’espace se referme.</b> " + conf("probable") + " pour l’existence du besoin ; "
                       + conf("spéculatif") + " pour la taille du marché.",
                       title="Niveau de confiance")),
])

# ------------------------------------------------------------------ 9. concept
concept = [
    P("Définition", "sub"),
    P("Le <b>repli depuis le sommet</b>, en anglais <i>drawdown</i>, mesure l’écart entre le niveau d’un actif et "
      "le plus haut qu’il a atteint auparavant. Il se calcule en pourcentage du sommet : un indice à 90 après un "
      "record à 100 est en repli de 10 %. Le <b>repli maximal</b> est le plus grand de ces écarts sur une période."),
    P("L’asymétrie de la remontée", "sub"),
    P("Une perte et le gain qui l’efface ne sont pas symétriques. Après un repli de d, il faut une hausse de "
      "d / (1 − d) pour retrouver le sommet : 10 % de baisse demandent 11,1 % de hausse, 50 % de baisse en demandent "
      "100 %. Plus la chute est profonde, plus l’écart se creuse."),
    P("Lire les chiffres du mois", "sub"),
    P("Le S&P 500 a connu un repli maximal de 11,6 % le 20 novembre " + ref(4) + " : il lui fallait alors 13,1 % "
      "de hausse pour revenir au record. Il a regagné 5,6 % en une semaine et reste 6,67 % sous son sommet, ce qui "
      "exige encore 7,1 %. Le Nasdaq, à 12,57 % du sien, doit gagner 14,4 % ; Nvidia, à 37,10 %, 59,0 %. "
      + ref(6) + " Le bitcoin, à plus de la moitié sous son record, devrait plus que doubler. " + ref(6)),
    P("Pourquoi le chiffre trompe", "sub"),
    P("Le repli dépend du sommet choisi : record historique, plus haut de l’année ou du mois. Il ignore les "
      "dividendes et l’inflation, et ne dit rien de la durée : un repli de 10 % effacé en un mois n’a pas la même "
      "portée qu’un repli qui dure trois ans."),
    P("À ne pas confondre", "sub"),
    P("Le repli n’est pas la volatilité, qui mesure l’amplitude des variations dans les deux sens, ni la variation "
      "sur une période fixe, comme le −3,7 % de novembre, qui dépend du point de départ. " + ref(2)),
    P("Ce qu’il faut observer", "sub"),
    P("– La distance du S&P 500 à 7 818,93 points, son record de clôture du 6 octobre. " + ref(4), "bodyl"),
    P("– Pour Nvidia, le retour au-dessus de 165,05 $, plus haut de la semaine : il réduirait le repli à environ "
      "31 % (calcul HUGINN). " + ref(6), "bodyl"),
    P("– Pour le bitcoin, la clôture mensuelle de lundi, qui fixera le rang de novembre parmi ses pires mois. "
      + ref(7), "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le repli depuis le sommet, et l’arithmétique de la remontée", "title"),
              Spacer(0, 2),
              P("« L’indice a regagné la moitié de sa baisse » : une phrase rassurante qui oublie qu’un pourcentage "
                "perdu ne se regagne jamais au même taux.", "dek"), Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le repli depuis le sommet est la mesure la plus intuitive du risque, et la plus sous-estimée. "
                       "<b>Un actif en baisse de 37 % ne « remonte » pas de 37 % : il doit gagner près de 60 %.</b> "
                       "C’est l’écart qu’il faut garder en tête quand on lit « rebond record » après un mois de "
                       "chute.", title="Pourquoi le retenir")),
])

# ------------------------------------------------------------------ 10. analyse stratégique
retenir = [
    P("Trois leçons", "sub"),
    P("– Une semaine de rebond ne fait pas un mois : le S&P 500 perd 3,7 % en novembre malgré +5,6 % la dernière "
      "semaine. " + ref(2), "bodyl"),
    P("– Les actifs les plus spéculatifs n’ont pas suivi : le bitcoin, −22,7 % sur le mois, et ses fonds indiciels "
      "en retraits records. " + ref(7, 8), "bodyl"),
    P("– La consommation américaine reste forte en dollars, ce qui conforte la hausse de taux attendue. "
      + ref(10, 5), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Dimanche soir : résultats espagnols et issue de l’OPEP+, puis réouverture des contrats sur le Brent à "
      "minuit, heure de Paris. " + ref(11, 12) + " Lundi 30 : dernière séance du mois, Cyber Monday (15,1 Md$ "
      "attendus) et verdict sur le record mensuel de sorties des fonds bitcoin. " + ref(9, 8)),
    P("Moyen terme (décembre)", "sub"),
    P("Fed le 9 décembre, hausse quasi certaine selon les prix de marché ; une deuxième est jugée probable en "
      "janvier. " + ref(5) + " Fin du cadre de production de l’OPEP+ le 31 décembre. " + ref(13)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une inflation qui reste proche de 4 % et pousse la Fed au-delà d’une hausse. " + conf("spéculatif"),
      "bodyl"),
    P("– Un échec de l’OPEP+ sur les références 2027, qui rouvrirait la concurrence sur les volumes. "
      + conf("spéculatif"), "bodyl"),
    P("– Un retour des ventes sur les valeurs de l’IA, encore loin de leurs records. " + conf("probable") +
      " que la volatilité reste élevée.", "bodyl"),
    P("Opportunités", "sub"),
    P("– Les outils de conformité pour le commerce en ligne promotionnel (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– L’écart entre ventes en ligne et visites en magasin. " + ref(10), "bodyl"),
    P("– Les flux des fonds indiciels bitcoin et ether, en sortie depuis octobre. " + ref(8), "bodyl"),
    P("– Les débits du Golfe, tombés vers 10 millions de barils par jour à la mi-novembre. " + ref(13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Stabilisation", "OPEP+ sans surprise, Fed conforme aux attentes, inflation stable",
     "Les indices oscillent sous leurs records ; le bitcoin reste vers 60 000 $"],
    ["B. Reprise élargie", "Inflation en recul, taux longs en baisse, IA rassurante",
     "Le Nasdaq réduit son repli ; les sorties des fonds bitcoin s’arrêtent"],
    ["C. Rechute", "Inflation plus forte, hausse de la Fed jugée insuffisante, choc pétrolier",
     "Retour vers les plus bas du 20 novembre"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Un mois de correction, une semaine de rebond, un dimanche de scrutins : décembre s’ouvre sur une "
                "hausse de taux annoncée.", "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : novembre a corrigé les excès de l’IA sans les purger. <b>Le rebond de fin de mois "
               "restera une respiration tant que les valeurs de l’IA ne réduisent pas nettement leur repli et que "
               "la Fed s’apprête à monter ses taux.</b> Objection : les marchés anticipent souvent la fin d’un cycle "
               "de hausse avant qu’il ne commence. " + conf("probable") + ".")),
])

# ------------------------------------------------------------------ 11. sources
G = []
G.append(("Marchés financiers", [
    src(1, "Saturday Review (Nov 28, 2026) — Huang Came Back. AI Stocks Still Had to Prove It.",
        "FinancialMarkets.com", "28/11/2026",
        "https://www.financialmarkets.com/article/financial-market-news-saturday-review-fbef", "secondaire"),
    src(2, "Stock Market November 2026: S&P 500 Performance and News Week by Week", "PreMarket Daily (données Cboe)",
        "29/11/2026", "https://premarketdaily.com/stock-market-november-2026/", "secondaire"),
    src(3, "S&P 500 and Nasdaq Head for Their Worst November Since 2008", "Coinpaper", "27/11/2026, 17 h 37",
        "https://coinpaper.com/39522/s-and-p-500-and-nasdaq-head-for-their-worst-november-since-2008", "secondaire",
        "Adrian Cole"),
    src(4, "The S&P 500 in 2026", "History of Market", "données au 27/11/2026",
        "https://historyofmarket.com/sp500/years/2026/", "secondaire"),
    src(5, "Bourse, la récap de la semaine (titre tel qu’affiché ; contenu : du 23 au 27 novembre)",
        "FranceTransactions.com", "28/11/2026",
        "https://www.francetransactions.com/actus/news-bourse/marches/cac40-bourse.html", "secondaire",
        "Denis Lapalus et Alain Imbert"),
    src(6, "The Week Ahead on Wall Street, 30 November 2026: The Bounce Is Under Way", "Live Trading News",
        "30/11/2026 (données au 27/11)",
        "https://www.livetradingnews.com/the-week-ahead-on-wall-street-30-november-2026-the-bounce-is-under-way",
        "secondaire", "Shayne Heffernan"),
    src(7, "Bitcoin down 22.7 percent in November, nears biggest monthly drop since June 2022", "DigitalToday",
        "30/11/2026",
        "https://www.digitaltoday.co.kr/en/view/132181/bitcoin-down-22-7-percent-in-november-nears-biggest-monthly-drop-since-june-2022",
        "secondaire", "Yoonseo Lee"),
    src(8, "Bitcoin ETFs Lose $1.64B in Week as Record Month Looms", "BitcoinWorld (données SoSoValue)",
        "30/11/2026, 9 h 20 (IST)", "https://bitcoinworld.co.in/bitcoin-etf-weekly-outflows-record-month/",
        "secondaire", "Keshav Aggarwal"),
]))
G.append(("Économie mondiale", [
    src(9, "US Black Friday online sales to cross $13 billion, Adobe says", "Reuters, via Investing.com",
        "27/11/2026",
        "https://www.investing.com/news/stock-market-news/us-black-friday-online-sales-to-cross-13-billion-adobe-says-5054031",
        "secondaire"),
    src(10, "Black Friday online sales hit a record $13.1 billion, up 11%, while store visits fell 2.2%",
        "The Company Chronicle", "28/11/2026, 12 h 45 (ET)",
        "https://thecompanychronicle.com/story/adobe-black-friday-online-13-1-billion-up-11-percent-november-28-2026",
        "secondaire"),
]))
G.append(("Géopolitique", [
    src(11, "Spain’s election sees voter turnout surge to 68%, up 15 percentage points from 2023", "Euronews",
        "29/11/2026, 16 h 34, mis à jour à 18 h 30",
        "https://www.euronews.com/2026/11/29/spanish-election-turnout-hits-4574-by-2-pm-highest-on-record-at-this-hour",
        "secondaire", "Jesús Maturana et Juan Carlos De Santos Pascual"),
    src(12, "OPEC+ Meeting 29 November 2026: What to Expect for 2027 Output and Oil Prices",
        "Admirals (communication commerciale)", "20/11/2026, mis à jour les 26 et 27/11",
        "https://admiralmarkets.com/analytics/traders-blog/opec-meeting-november-29-2026-preview", "secondaire"),
    src(13, "OPEC+ Meets Nov 29 to Set 2027 Quotas With No Plan Past December", "House of Saud",
        "23/11/2026, mis à jour le 27/11", "https://houseofsaud.com/opec-nov29-2027-quotas/", "secondaire",
        "Abdul Mohammed"),
    src(14, "OPEC+ Ministers Meet to Set 2027 Oil Output", "Wisevoter (d’après l’agence APA)", "29/11/2026",
        "https://wisevoter.com/world/2026/11/29/opec-ministers-meet-2027-oil-production-plans", "secondaire"),
    src(15, "SpaceX denies that Starlink was used by Iranian military against U.S.", "TechCrunch",
        "28/11/2026, mis à jour le 29/11 à 11 h 46 (PST)",
        "https://techcrunch.com/2026/11/29/iran-reportedly-used-starlink-in-military-operations-against-u-s/",
        "secondaire", "Anthony Ha"),
]))
G.append(("Entrepreneuriat et stratégie", [
    src(16, "Promotions trompeuses, faux avis, démarchage abusif : durcissement des sanctions",
        "Service-Public.fr (DILA)", "02/06/2022, page signalée comme ancienne",
        "https://www.service-public.gouv.fr/particuliers/actualites/A15721", "primaire"),
]))
NREFS = sum(len(g[1]) for g in G)


def sources_page_kept(doc, rubric, title, dek, groups, footer_note):
    """Comme sources_page, mais chaque titre de rubrique reste collé à sa première référence."""
    head = ParagraphStyle("sub_src", parent=ST["src_h"])
    flows = []
    for gt, its in groups:
        flows.append(Paragraph(fr(gt), head))
        for num, txt in its:
            flows.append(P(f"<b>[{num}]</b> {txt}", "src", spaceAfter=2.2))
    std_page(doc, rubric, [
        ("full", [P("Sources et références", "kicker"), P(title, "title"), Spacer(0, 2), P(dek, "dek")]),
        ("cols", flows, 14),
        ("bottom", [Rule(LIGHT, 0.5, 2, 3), P(footer_note, "small", fontSize=7, leading=9, textColor=GREY)]),
    ])


sources_page_kept(doc, "Sources et références", "Ce que nous avons réellement lu",
             "Toutes les sources ont été consultées le 30 novembre 2026 ; seuls les faits antérieurs au 29 novembre à "
             "20 h (heure de Paris) sont retenus. Primaire : émise par l’acteur concerné ; secondaire : média, "
             "agrégateur ou lettre.", G,
             "Limites : une seule source primaire, ancienne ; les chiffres d’Adobe, de Reuters, du Wall Street Journal "
             "et du Washington Post sont lus par l’intermédiaire de relais. Plusieurs pages officielles (DGCCRF) et "
             "articles (The Hill, US News) n’ont pas pu être ouverts et ne sont pas cités. Écarts signalés : S&P 500 "
             "sur la semaine (+5,6 % ou +5,7 %), demande irakienne (6 ou 5,2 millions de barils par jour), format de la "
             "réunion de l’OPEP+. Les variations mensuelles du Nasdaq et du Brent sont des calculs HUGINN.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
