"""HUGINN Daily Brief — édition n° 015, lundi 7 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-07.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Lundi 7 décembre 2026"
ED = "Édition n° 015"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "015")

HEADLINE = ("Fed, inflation, Broadcom, budget fédéral : quatre échéances en quatre jours, "
            "et une hausse de taux déjà dans les prix")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Séance du 7/12 non close : dernières clôtures du vendredi 04/12 ; contrats à terme du dimanche soir",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Les contrats à terme américains ouvraient la semaine en léger repli dimanche soir (−0,1 % pour le S&amp;P 500 et le Nasdaq 100 "
         "selon CNBC). La Fed devrait relever ses taux mercredi, Broadcom publie le même soir, l’inflation de novembre tombe jeudi "
         "et le financement fédéral expire vendredi 11 : le marché attend moins la décision que ce qui l’entoure."),
    chart=dict(
        title="Clôtures du vendredi 4 décembre et contrats à terme du dimanche 6 décembre au soir (variations)",
        note=("Clôtures du 04/12 : édition n° 013 (S&amp;P 500 −1,47 %, Nasdaq Composite −2,37 %, Dow −0,77 %). Contrats à terme du dimanche soir "
              "(CNBC ; StockTwits pour le Dow) : −0,1 %, −0,1 % (Nasdaq 100), −0,23 % ; ce ne sont pas des clôtures. Séance de lundi non close. Pas de photographie."),
        bars=[("Nasdaq Composite, clôture 04/12", -2.4, RED), ("S&P 500, clôture 04/12", -1.5, RED), ("Dow, clôture 04/12", -0.8, RED),
              ("Dow, contrats à terme, dim. soir", -0.2, GREY), ("S&P 500, contrats à terme, dim. soir", -0.1, GREY),
              ("Nasdaq 100, contrats à terme, dim. soir", -0.1, GREY)],
        xmin=-3, xmax=0, step=1),
    big=dict(value="95,6 %",
             label="probabilité d’une hausse de 25 pb de la Fed mercredi 9 décembre, selon CME FedWatch",
             note="Probabilité de marché rapportée par la presse, non une prévision de HUGINN ; décision non encore prise."),
    stories=[
        ("Fed : une hausse presque acquise",
         "Le marché pèse la trajectoire de 2027 et le ton de Kevin Warsh plus que le quart de point."),
        ("Broadcom et CPI : deux tests",
         "Résultats de Broadcom mercredi après la clôture ; inflation de novembre jeudi, attendue stable ou en léger recul."),
        ("Budget fédéral : échéance vendredi",
         "Faute de loi de finances, une paralysie partielle peut débuter le 12 ; les crédits de guerre contre l’Iran bloquent."),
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
items += item(1, "Fed : hausse de 25 pb quasi acquise mercredi", "Économie", "probable",
              "La Fed décide mercredi 9 décembre ; selon CME FedWatch, rapporté par un extrait de presse, la probabilité d’une hausse de 25 pb "
              "atteignait 95,6 % en fin de semaine. Les sources ne s’accordent pas sur le niveau de départ de la fourchette ; HUGINN reprend "
              "celui des éditions précédentes (4-4,25 % après hausse). " + ref(1, 2, 5))
items += item(2, "Contrats à terme : léger repli dimanche soir", "Marchés", "probable",
              "À l’ouverture dominicale, les contrats sur le S&amp;P 500 et le Nasdaq 100 perdaient 0,1 % selon CNBC ; le Dow, 0,23 % selon StockTwits "
              "(10 h 16 du soir, heure de New York). Il s’agit de contrats, non de clôtures. " + ref(1, 2))
items += item(3, "Broadcom : le test du mercredi soir", "Technologie", "probable",
              "Broadcom publie après la clôture du 9 décembre. Les consensus divergent : 3,82 $, 3,83 $ ou environ 3,89 $ par action ; "
              "le point de bascule est la hausse éventuelle de sa prévision de revenus de puces d’IA pour 2027. " + ref(3, 4, 7, 16))
items += item(4, "Inflation de novembre : jeudi 10", "Économie", "probable",
              "Les sources se contredisent : un CPI inchangé sur un mois pour l’une, en baisse de 0,1 % pour l’autre, après +0,4 % en octobre. " + ref(3, 6))
items += item(5, "Budget fédéral : échéance vendredi 11", "Économie", "probable",
              "Les crédits expirent le 11 décembre ; aucun des douze projets annuels n’était voté fin novembre. Le désaccord porte sur "
              "les limites au financement de la guerre en Iran. " + ref(8, 9, 10))
items += item(6, "Nvidia : dossier réglementaire et 10-Q", "Technologie", "spéculatif",
              "Un 10-Q de Nvidia est attendu cette semaine ; des titres, d’un jour et d’une source non établis, évoquent une enquête et un démenti du "
              "ministère de la Justice. HUGINN n’a pas pu les lire ni les dater ; aucune conclusion. " + ref(2, 17, 18))
items += item(7, "Bitcoin : pas de cours daté du week-end", "Marchés", "spéculatif",
              "Dernier repère daté : environ 52 000 $ le 3 décembre, plus bas pluriannuel selon les extraits. " + ref(11))
items += item(8, "Ormuz : rien de daté du week-end", "Géopolitique", "probable",
              "Dernières informations datées retrouvées : 21 novembre (deux tankers touchés). Les crédits militaires font du dossier un enjeu budgétaire. " + ref(12, 13, 9))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> source unique ou secondaire, ou déclaration d’un acteur ; <i>spéculatif</i> "
          "hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les pages n’ont pas pu être ouvertes (accès réseau restreint) ; "
          "les faits reposent sur des titres, adresses et extraits renvoyés par un moteur de recherche, aucune source primaire "
          "(Fed, Broadcom, Nvidia) n’a été lue. Aucune clôture du lundi 7 n’était disponible. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations pour aborder la semaine du 7 décembre", "title"),
              Spacer(0, 2),
              P("Lundi 7 décembre, la séance américaine n’a pas commencé à l’heure de la rédaction : cette édition décrit des attentes, "
                "pas des clôtures.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["S&P 500, contrats à terme", "—", "−0,1 % (−0,15 % selon StockTwits)", "Dim. 06/12 soir, contrats " + ref(1, 2)],
    ["Nasdaq 100, contrats à terme", "—", "−0,1 %", "Dim. 06/12 soir, contrats " + ref(1)],
    ["Dow, contrats à terme", "50 760 (titre)", "−0,23 %", "Dim. 06/12 soir " + ref(2, 6)],
    ["Hausse de 25 pb mercredi", "95,6 %", "probabilité", "CME FedWatch, fin de semaine " + ref(5)],
    ["BPA Broadcom attendu", "3,82-3,89 $", "croissance ≈ +95 %", "Consensus divers, 9/12 après clôture " + ref(3, 4, 7)],
    ["Bitcoin", "≈ 52 500 $", "plus bas pluriannuel", "03/12, sources crypto " + ref(11)],
    ["S&P 500, Nasdaq, Dow", "voir édition n° 014", "−1,47 % ; −2,37 % ; −0,77 %", "Clôtures 04/12, éd. n° 013"],
], [112, 78, 104, FULLW - 294])

mk_cols = [
    P("Une semaine concentrée", "sub"),
    P("CNBC et StockTwits décrivent une ouverture sans élan : les contrats reculent à peine, le marché attendant la Fed, l’inflation et Broadcom. "
      + ref(1, 2) + " Un extrait de FXEmpire parle de rebond à éprouver ; un autre de « super semaine » avec la perspective d’une paralysie budgétaire. " + ref(5, 7) +
      " <i>Quand la décision principale est déjà dans les prix, les marchés réagissent aux deux ou trois phrases qui entourent la décision.</i> " + conf("probable")),
    P("Taux : la hausse est déjà escomptée", "sub"),
    P("Avec 95,6 % de probabilité, la hausse de mercredi n’est plus une information ; la direction des contrats sur indices dépendrait surtout "
      "de Broadcom et du 10-Q de Nvidia, selon l’une des sources. " + ref(2, 5)),
    P("Crypto : plus bas pluriannuel", "sub"),
    P("Le bitcoin cédait environ 10 % le 3 décembre vers 52 500 $, après huit semaines de baisse ; HUGINN n’a trouvé aucun cours du week-end. " + ref(11)),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Avant la Fed, des contrats à terme à peine entamés : le marché attend sa semaine", "title"),
              Spacer(0, 2),
              P("Les contrats du dimanche soir ne sont pas des clôtures : ce sont les seuls chiffres de la matinée.", "dek"),
              Spacer(0, 5), mk_table,
              P("Les clôtures du 4 décembre sont reprises de l’édition précédente ; aucune séance du 7 n’était close.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("La semaine réunit un taux, un chiffre d’inflation, un résultat d’entreprise et une échéance politique. "
                       "<b>Quand tout est attendu, ce qui bouge les prix est ce qui ne l’était pas : le ton, les prévisions, la pente.</b> "
                       "Objection : le repli des contrats est trop faible pour conclure quoi que ce soit. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

cal = table([
    ["Date", "Publication ou décision", "Attendu ou connu"],
    ["9 déc.", "Fed + projections", "+25 pb, 95,6 % " + ref(5)],
    ["9 déc.", "Broadcom, après clôture", "BPA 3,82-3,89 $ " + ref(3, 4)],
    ["10 déc.", "CPI de novembre", "0 ou −0,1 % sur un mois " + ref(3, 6)],
    ["11 déc.", "Fin des crédits fédéraux", "Paralysie possible le 12 " + ref(8)],
    ["17 déc.", "BCE", "+25 pb (éd. n° 013)"],
], [44, 90, (FULLW - 16) / 2 - 134])

eco_cols = [
    P("États-Unis : une hausse, des signaux", "sub"),
    P("La Fed est attendue en hausse mercredi alors que l’inflation, tirée par l’essence liée au conflit iranien, a atteint selon une source un "
      "plus haut de trois ans à 4,2 % ; Kevin Warsh avait déjà fait de la communication un outil de politique monétaire. " + ref(5, 15) +
      " <i>La banque centrale doit rassurer sur sa détermination sans promettre trop de hausses.</i> " + conf("probable")),
    P("Contradiction sur le CPI", "sub"),
    P("Un extrait attend un CPI inchangé sur un mois, un autre un recul de 0,1 % ; octobre était à +0,4 %. " + ref(3, 6) +
      " HUGINN ne tranche pas : l’écart se règle jeudi."),
    P("Budget : l’autre échéance", "sub"),
    P("Les crédits fédéraux courent jusqu’au 11 décembre ; l’exercice 2026 a connu deux interruptions, dont la plus longue de 76 jours. " + ref(8, 10) +
      " Goldman Sachs table sur une prolongation provisoire plutôt qu’un accord complet. " + ref(8)),
    cal,
    P("Les attentes proviennent d’extraits de presse du week-end.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Trois chiffres, une loi de finances : la semaine où le calendrier gouverne le marché", "title"),
              Spacer(0, 2),
              P("La décision de taux, l’inflation et le budget se jouent entre mercredi et vendredi.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Un calendrier chargé crée l’illusion d’un risque calculable. "
                       "<b>Le véritable aléa de la semaine est celui qui n’a pas de consensus : le budget et le ton de Kevin Warsh.</b> "
                       "Objection : Goldman Sachs juge la prolongation provisoire probable, ce qui limiterait l’effet. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour la suite.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["21/11/2026", "Deux incidents près d’Oman ; Téhéran invoque une mine pour un pétrolier en feu", ref(12)],
    ["Date non lue", "Saisie du Talara par l’Iran, confirmée par Téhéran", ref(13)],
    ["Date non lue", "Brent à 100 $, WTI à 88,83 $ (titre) ; Ormuz et reprise des exportations du Golfe", ref(14)],
    ["Fin nov. 2026", "Budget : désaccord sur les limites au financement de la guerre en Iran", ref(9)],
], [64, FULLW - 104, 40])

geo_cols = [
    P("L’Iran entre au Congrès", "sub"),
    P("Le principal obstacle au financement fédéral serait le désaccord sur les crédits et les limites de la guerre contre l’Iran ; certains "
      "démocrates, sous la pression de militants, voudraient s’en servir comme levier. " + ref(9, 8) +
      " <i>La géopolitique revient par la loi de finances : un conflit qui coûte se vote.</i> " + conf("probable")),
    P("Ormuz : toujours rien de neuf", "sub"),
    P("Les derniers faits datés retrouvés remontent au 21 novembre ; aucune nouvelle du week-end sur le détroit. " + ref(12, 13) +
      " HUGINN ne reprend pas de prix du pétrole du jour, aucun n’ayant été trouvé : le titre cité dans le tableau n’est pas daté."),
    P("Pourquoi cela compte cette semaine", "sub"),
    P("Un pétrole élevé nourrit l’inflation jugée jeudi ; une paralysie budgétaire retarderait certaines statistiques officielles, "
      "ce qui compliquerait la lecture de la Fed. " + ref(14) + " <i>Hypothèse de HUGINN, non sourcée.</i> " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("La guerre d’Iran se joue aussi au Congrès", "title"),
              Spacer(0, 2),
              P("Le lien entre Ormuz, l’inflation et le budget fédéral passe par un seul vote.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Les dates sont celles des extraits ; aucune page n’a été ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Pourquoi Broadcom compte-t-il ?",
            "Parce que le marché cherche si les dépenses d’IA se confirment : la prévision de revenus de puces d’IA pour 2027 est le point de bascule "
            "selon Barchart, qui note aussi la prudence habituelle de l’entreprise sur ses prévisions. " + ref(16, 7))
tech1 += qa("2. Que dit le consensus ?",
            "Les sources divergent : bénéfice par action de 3,82 $ (CMC), 3,83 $ (Yahoo Finance) ou environ 3,89 $ pour un chiffre d’affaires "
            "proche de 35,6 Md$. " + ref(3, 4, 7) + " <i>Trois chiffres pour un même trimestre : le consensus n’est pas une mesure.</i>")
tech1 += qa("3. Quand ?",
            "Après la clôture du mercredi 9 décembre, le jour de la Fed. " + ref(3, 4))
tech1 += qa("4. Et Nvidia ?",
            "Son 10-Q est attendu cette semaine selon une source. " + ref(2) + " Des titres de presse mentionnent par ailleurs une enquête de la SEC et un "
            "démenti du ministère de la Justice ; HUGINN n’a ni lu ni daté ces pages et ne les rattache à aucun cours. " + ref(17, 18) + " " + conf("spéculatif"))
tech1 += qa("5. Où est le conflit d’intérêts ?",
            "Aucun dossier traité aujourd’hui ne concerne directement Anthropic ou OpenAI. Cette édition est préparée avec des outils numériques "
            "d’aide à la recherche, dont Claude (Anthropic) ; HUGINN le signale par précaution.")
tech1 += qa("6. Que faut-il retenir de l’IA cette semaine ?",
            "Que l’argent de l’IA est attendu au tournant : un résultat de fournisseur de puces vaut verdict sur la demande de ses clients. " + ref(16))

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Broadcom : un résultat qui vaut prévision sur 2027", "title"), Spacer(0, 2),
              P("Le marché lit les puces d’IA comme un baromètre de la dépense de ses clients.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Le résultat de Broadcom importe moins que sa prévision. "
                       "<b>Un fournisseur ne dit rien de l’IA ; il dit ce que ses clients ont commandé et pour quand.</b> "
                       "Objection : les consensus divergent et la prévision de revenus d’IA n’est pas un engagement des clients. "
                       + conf("probable") + " pour le constat ; " + conf("spéculatif") + " pour son interprétation.")),
])

deep = [
    P("Mention de conflit d’intérêts", "sub"),
    P("Édition préparée avec des outils numériques d’aide à la recherche et à la rédaction, dont Claude, développé par Anthropic. "
      "Aucun fait d’Anthropic n’est analysé ici."),
    P("Ce que l’on sait", "sub"),
    P("Broadcom publie le 9 décembre après la clôture. Pour son quatrième trimestre fiscal, les analystes attendent un bénéfice par action de "
      "3,82 à 3,89 $, soit environ +95 % sur un an selon CMC, et un chiffre d’affaires proche de 35,6 Md$ selon une autre source. " + ref(3, 4, 7) +
      " Le point suivi est sa prévision de revenus de puces d’IA pour 2027. " + ref(16)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("Broadcom a intérêt à maintenir une prévision prudente, que la presse décrit comme sa pratique ; ses clients, eux, ont intérêt à laisser croire "
      "que la demande de calcul est certaine. " + ref(16) + " <i>La prudence du fournisseur est une information : elle suggère que même "
      "lui ne veut pas s’engager sur le rythme des commandes.</i> " + conf("spéculatif")),
    P("Ce qui manque pour trancher", "sub"),
    P("Aucun document de l’entreprise n’a été lu ; les consensus divergent ; HUGINN ne calcule pas de prévision de résultat."),
]
deep_tbl = table([
    ["Date", "Épisode", "Source"],
    ["06/12", "Contrats à terme : −0,1 % (S&amp;P 500)", ref(1)],
    ["09/12", "Fed ; Broadcom après clôture", ref(3, 4)],
    ["10/12", "CPI de novembre", ref(3)],
    ["11/12", "Échéance des crédits fédéraux", ref(8)],
], [38, (FULLW - 16) / 2 - 76, 38])
deep2 = [deep_tbl,
         P("Chiffres de presse ; aucune page ouverte.", "note"),
         P("Analyse : trois scénarios", "sub"),
         P("<b>A. Confirmation</b> : Broadcom relève sa prévision d’IA, le thème de la demande se renforce. " + conf("spéculatif")),
         P("<b>B. Statu quo</b> : prévision maintenue, le marché la juge suffisante. " + conf("probable")),
         P("<b>C. Déception</b> : une prévision plus basse que le consensus fait douter des commandes de 2027. " + conf("spéculatif")),
         P("<i>À surveiller : prévision d’IA 2027, ton de Kevin Warsh, 10-Q de Nvidia, vote budgétaire.</i>", "bodyi")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Ce que la semaine apprendra de la demande d’IA", "title"),
              Spacer(0, 2),
              P("Un résultat, une prévision, un dépôt réglementaire : trois documents pour lire la dépense en puces.", "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Un seul trimestre ne tranche pas un cycle : <b>le marché demande à Broadcom une réponse que ses clients n’ont pas encore donnée.</b> "
                       "Objection : les consensus divergent ; une surprise ne dit pas la même chose selon la référence. "
                       + conf("probable") + " pour la chronologie ; " + conf("spéculatif") + " pour le fil.")),
])

opp_rows = [
    opp("Verdict", "Aucune piste n’est assez solide pour être présentée comme opportunité aujourd’hui. HUGINN détaille ce qu’il a examiné."),
    opp("Piste 1", "Avance de trésorerie pour sous-traitants fédéraux en cas de paralysie budgétaire. L’échéance du 11 décembre en fait un besoin "
        "possible. " + ref(8, 10) + " Écartée : produit financier réglementé, risque de crédit sur l’État, et rien ne prouve qu’une paralysie aura lieu "
        "(prolongation jugée probable par Goldman Sachs)."),
    opp("Piste 2", "Lettre d’information de lecture des consensus divergents (BPA, calendrier) pour investisseurs individuels. " + ref(3, 4, 7) +
      " Écartée : la divergence est réelle mais le marché est saturé de lettres ; aucune donnée sur le consentement à payer."),
    opp("Piste 3", "Veille sur les risques d’interruption de statistiques officielles pour entreprises dépendant de données publiques. " + ref(8) +
      " À tester seulement : hypothèse de HUGINN, non sourcée."),
    opp("Ce qui changerait", "Une paralysie effective, durable ; une demande écrite de clients ; deux contrats pilotes."),
    opp("Prochain test", "Interroger dix sous-traitants ou analystes sur leur gestion de la dernière paralysie, avant de construire quoi que ce soit. "
        "Critère d’arrêt : moins de trois besoins exprimés."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("La paralysie budgétaire : un risque, pas encore un marché", "title"),
              Spacer(0, 2),
              P("Une échéance politique crée des besoins ; elle ne suffit pas à créer un client. Trois pistes, aucune retenue.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Un risque datable attire les idées ; un risque évitable ne finance pas une entreprise. "
                       "<b>Tant qu’aucune paralysie n’a eu lieu, la piste reste un exercice d’analyse.</b> "
                       + conf("probable") + " pour cette lecture ; " + conf("spéculatif") +
                       " pour la taille de la niche.", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("L’<b>effet de base</b> est la distorsion d’un taux de variation annuel causée par le niveau, anormalement haut ou bas, de la période de comparaison. "
      "L’inflation « sur un an » compare un prix à celui d’il y a douze mois : si ce prix passé était exceptionnel, le taux annuel change sans que les prix actuels bougent."),
    P("Pourquoi il compte aujourd’hui", "sub"),
    P("Le CPI de novembre est attendu inchangé ou en baisse de 0,1 % sur un mois, après +0,4 % en octobre. " + ref(3, 6) +
      " Une hausse mensuelle faible peut cohabiter avec un taux annuel élevé si novembre 2025 avait été lui-même modéré, et inversement."),
    P("Un exemple chiffré", "sub"),
    P("Un panier coûte 100 il y a un an, 104 aujourd’hui : inflation annuelle de 4 %. Si le prix d’il y a un an avait été de 96 au lieu de 100, "
      "l’inflation annuelle serait de 8,3 %, avec le même prix actuel. Exemple pédagogique de HUGINN."),
    P("Ce que le concept n’explique pas", "sub"),
    P("Il ne dit pas si l’inflation sous-jacente accélère ; il avertit que le taux annuel mélange le présent et un passé particulier."),
    P("À ne pas confondre", "sub"),
    P("Ce n’est pas le spread de crédit (6 décembre), le revenu annualisé (5), l’indice pondéré (4), l’effet d’indexation (3), "
      "le taux neutre (2) ni la prime de terme (1er décembre)."),
    P("Ce qu’il faut observer", "sub"),
    P("– La variation mensuelle, plus parlante que l’annuelle.", "bodyl"),
    P("– La même période de l’an passé.", "bodyl"),
    P("– L’inflation sous-jacente, hors énergie et alimentation.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("L’effet de base : quand le passé fausse le taux", "title"),
              Spacer(0, 2),
              P("Pourquoi une inflation mensuelle faible et une inflation annuelle élevée peuvent coexister jeudi.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Un taux annuel est un souvenir autant qu’une mesure : "
                       "<b>lire d’abord le mois, puis demander à quoi il est comparé.</b> "
                       "C’est la grille de lecture pour le CPI de jeudi.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– La hausse de mercredi est dans les prix ; son ton ne l’est pas. " + ref(5), "bodyl"),
    P("– Les consensus divergent : Broadcom, CPI. " + ref(3, 4, 6), "bodyl"),
    P("– Le budget redevient un risque de marché. " + ref(8, 9), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("Mercredi 9 : Fed, Broadcom ; jeudi 10 : CPI ; vendredi 11 : crédits fédéraux. " + ref(3, 8)),
    P("Moyen terme (décembre)", "sub"),
    P("BCE le 17 (édition n° 013) ; suite budgétaire ; 10-Q de Nvidia."),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une Fed plus ferme sur 2027 que prévu. " + ref(5, 15) + " " + conf("spéculatif"), "bodyl"),
    P("– Une prévision de Broadcom sous le consensus. " + ref(16) + " " + conf("spéculatif"), "bodyl"),
    P("– Une paralysie budgétaire après le 11. " + ref(8, 9) + " " + conf("spéculatif"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Un ton de la Fed jugé moins dur que craint. " + ref(5), "bodyl"),
    P("– Un accord budgétaire provisoire. " + ref(8), "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– L’énergie comme composante de l’inflation. " + ref(14, 15), "bodyl"),
    P("– Le bitcoin sous 50 000 $ (éd. n° 013). " + ref(11), "bodyl"),
    P("– Ormuz, un risque devenu routine. " + ref(12, 13), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Apaisement", "Hausse conforme, ton mesuré, Broadcom au-dessus, accord provisoire",
     "Retour vers les plus hauts récents"],
    ["B. Surplace", "Hausse conforme, prévision d’IA maintenue",
     "Indices sans direction"],
    ["C. Durcissement", "Pente 2027 dure, CPI chaud, paralysie budgétaire",
     "Retour de la volatilité ; bitcoin sous 50 000 $"],
], [80, 216, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une semaine où quatre rendez-vous se jouent en quatre jours.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : la semaine jugera moins une décision que la capacité du marché à digérer plusieurs incertitudes à la fois. "
               "<b>Si la Fed, le CPI et le budget se superposent à une prévision d’IA décevante, le marché devra déterminer lequel de ces chocs compte le plus.</b> "
               "Objection : rien n’indique que les quatre se produiront ensemble. "
               + conf("probable") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Nasdaq futures fall as traders eye tech trade and wait for Fed rate decision: Live updates", "CNBC", "06/12/2026 (d’après l’adresse)",
        "https://cnbc.com/2026/12/06/stock-market-today-live-updates.html", "secondaire"),
    src(2, "Wall Street Is Entering A New Era Of 23-Hour Trading (Dow, Nasdaq, S&P 500 futures slip: Fed, Nvidia)", "StockTwits", "dimanche 06/12/2026 (date non lue)",
        "https://stocktwits.com/news-articles/markets/equity/dow-nasdaq-sp500-futures-slip-fed-nvidia-23-hour-trading/cN5WPeeR9tL", "secondaire", reconstructed=True),
    src(3, "The Week Ahead: Fed Meeting, US CPI, Broadcom Earnings", "CMC Markets", "date non lue",
        "https://www.cmcmarkets.com/en-nz/market-news/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings", "secondaire"),
    src(4, "What To Expect In Markets This Week: AVGO, GME, ADBE, LULU, COST Earnings, Fed Meeting, CPI And More", "Yahoo Finance", "date non lue",
        "https://finance.yahoo.com/markets/stocks/articles/expect-markets-week-avgo-gme-142118815.html", "secondaire"),
    src(5, "The Week Ahead: Fed Decision, CPI and Broadcom Test Stock Market Rebound", "FXEmpire", "date non lue",
        "https://www.fxempire.com/forecasts/article/the-week-ahead-fed-decision-cpi-and-broadcom-test-stock-market-rebound-1650084", "secondaire"),
    src(6, "Dow Jones 50,760: Futures Reopen Into Fed Hike Week", "FinanceFeeds", "date non lue",
        "https://financefeeds.com/dow-jones-50760-sunday-futures-reopen-into-fed-hike-week-bull-51257-bear-50183/", "secondaire", reconstructed=True),
    src(7, "US Stocks Super Week: Nvidia, Broadcom and 2027 Outlook Divide", "FX Broker Trust", "date non lue",
        "https://www.fxbrokertrust.com/insights/us-stocks-super-week-nvidia-broadcom-and-2027-outlook-divide", "secondaire", reconstructed=True),
]))
G.append(("Économie mondiale", [
    src(8, "Congress faces Dec. 11 deadline to avoid another government shutdown", "WJLA", "date non lue",
        "https://wjla.com/news/local/story/congress-government-shutdown-deadling-holidays-capitol-hill-extension-funding-gap-givernment-operations-defense-spending-iran-military-washington-dc-local-maryland", "secondaire", reconstructed=True),
    src(9, "Congress Faces Dec 11 Shutdown Deadline With Iran War Funding Limits Still in Dispute", "IBTimes UK", "date non lue",
        "https://www.ibtimes.co.uk/congress-shutdown-deadline-iran-war-funding-dispute-1836057", "secondaire", reconstructed=True),
    src(10, "Lame-Duck Congress Faced With Averting Another Shutdown", "NerdWallet", "date non lue",
        "https://www.nerdwallet.com/finance/news/government-shutdown-news", "secondaire", reconstructed=True),
    src(11, "Bitcoin falls 2.7% to $59,586 as eight-week losing streak bites", "CoinStats", "02-03/12/2026 (date non lue)",
        "https://coinstats.app/news/4f2ea209abfae4c45e0951577bd201959a6fbce6a596dc7d7e174e2eabebb500_Bitcoin-falls-27-to-59586-as-eightweek-losing-streak-bites/", "secondaire", reconstructed=True),
]))
G.append(("Géopolitique", [
    src(12, "Tankers hit in Strait of Hormuz as Iran tightens grip on shipping", "Al Jazeera", "21/11/2026",
        "https://www.aljazeera.com/news/2026/11/21/tankers-hit-in-strait-of-hormuz-as-iran-tightens-grip-on-shipping", "secondaire"),
    src(13, "Iran confirms seizure of oil tanker in the Strait of Hormuz (Talara)", "CBS News", "date non lue",
        "https://www.cbsnews.com/amp/news/iran-confirms-tanker-seizure-strait-of-hormuz-talara", "secondaire", reconstructed=True),
    src(14, "Oil prices remain volatile amid Hormuz risks, Gulf export recovery — Brent crude stays at $100", "Gulf News", "date non lue",
        "https://gulfnews.com/business/energy/oil-prices-remain-volatile-amid-hormuz-risks-gulf-export-recovery-brent-crude-stays-at-100-wti-at-8883-per-barrel-1.500702443", "secondaire", reconstructed=True),
]))
G.append(("Technologie et IA", [
    src(15, "What to expect from the Fed's meeting this week", "Axios", "27/10/2026 (d’après l’adresse)",
        "https://axios.com/2026/10/27/fed-warsh-inflation-energy-rates", "secondaire"),
    src(16, "Broadcom's earnings test comes with a higher bar after Nvidia's blowout", "Barchart", "date non lue",
        "https://www.barchart.com/story/news/4376182/broadcoms-earnings-test-comes-with-a-higher-bar-after-nvidias-blowout", "secondaire", reconstructed=True),
    src(17, "S&P 500 Drops Below 7,000 as Nvidia Faces Accounting Investigation", "BeInCrypto", "date non lue",
        "https://beincrypto.com/sp-500-price-six-month-low-nvidia-accounting-probe/", "secondaire", reconstructed=True),
    src(18, "S&P 500 Futures Set to Reopen at 7,300.25 After a 1.55% Drop as the DOJ Says It Has No Evidence Against Nvidia", "BBN Times", "date non lue",
        "https://www.bbntimes.com/financial/s-p-500-futures-set-to-reopen-at-7-300-25-after-a-1-55-drop-as-the-doj-says-it-has-no-evidence-against-nvidia-what-to-expect-when-trading-resumes-tonight", "secondaire", reconstructed=True),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées le 7 décembre 2026 sous forme d’extraits de recherche. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur.", G,
             "Limites : aucune page ouverte (accès réseau restreint), faits tirés d’extraits ; aucune clôture du 7 décembre ; les sources n° 17 et 18 "
             "sont des résultats de recherche, non lus ; les titres n° 17-18 (Nvidia) sont contradictoires entre eux et non datés ; "
             "consensus Broadcom et CPI divergents selon les sources. Conflit d’intérêts : page 7.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
