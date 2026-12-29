"""HUGINN Daily Brief — édition n° 037, mardi 29 décembre 2026."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from huginn_tpl import *  # noqa

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/HUGINN_DAILY_BRIEF_2026-12-29.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

DATE = "Mardi 29 décembre 2026"
ED = "Édition n° 037"
doc = Doc(OUT, f"HUGINN Daily Brief — {DATE} — {ED}",
          "Marchés, économie, géopolitique, technologie et IA", f"{DATE} · {ED}", "037")

HEADLINE = ("Frappe américaine sur Cuba, loi sur les puces qui entrera en vigueur sans signature de Trump : Wall Street recule, le dollar monte, l’or cède plus de 1 %")

cover(
    doc,
    date_long=DATE,
    edition_label=ED,
    data_line="Mardi 29/12, tôt le matin à Paris : dernières clôtures américaines du lundi 28/12/2026 ; bitcoin : cotation continue, dernier cours lu le 24/12",
    rubrics=["Marchés", "Économie", "Géopolitique", "Technologie et IA"],
    headline=HEADLINE,
    dek=("Lundi, les indices américains ont reculé après une frappe américaine à La Havane, rapportée par Al Jazeera et CNBC ; le dollar a gagné du terrain, l’or a perdu plus de 1 % et les rendements ont monté après de faibles adjudications. "
         "Donald Trump a annoncé dimanche qu’il ne signerait pas la loi sur les contrôles des exportations de puces, qui deviendra loi le 1er janvier sans sa signature. "
         "Les minutes de la Fed sont attendues mercredi."),
    chart=dict(
        title="Séance du lundi 28/12/2026 : variation des indices américains et de l’or (%)",
        note=("Clôtures du 28/12 (Reuters, d’après des extraits) ; or : « plus de 1 % » de baisse, valeur exacte non lue, représentée par −1,0. "
              "Extraits de recherche, pages non ouvertes. Pas de photographie."),
        bars=[("Dow Jones", -0.11, INK), ("S&P 500", -0.16, INK), ("Nasdaq Comp.", -0.38, INK), ("Or (> 1 %)", -1.0, INK)],
        xmin=-1.5, xmax=0.5, step=0.5, decimals=2, signed=True),
    big=dict(value="01/01",
             label="Date à laquelle la loi sur les puces entre en vigueur sans la signature de Donald Trump (récit du 27/12)",
             note="Texte voté 331–0 à la Chambre et sans objection au Sénat."),
    stories=[
        ("Frappe sur Cuba",
         "Rapportée le 28/12 ; La Havane rompt ses relations avec Washington."),
        ("Puces : pas de signature",
         "Trump revient sur sa promesse de jeudi ; la loi passe sans lui."),
        ("Minutes de la Fed",
         "Attendues mercredi 30/12 ; au moins deux hausses pricées en 2027."),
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
items += item(1, "Cuba : une frappe américaine rapportée, La Havane rompt ses relations", "Géopolitique", "probable",
              "Selon Al Jazeera et CNBC (28/12), les forces américaines ont frappé à La Havane vers 3 h, heure locale, des entrepôts de drones et un chantier naval ; Donald Trump dit viser les programmes de drones et de missiles et ne pas chercher d’autres frappes, et Cuba a rompu ses relations diplomatiques. Un autre résultat de recherche ne trouvait que des menaces et un déploiement : les récits ne sont pas tous concordants. " + ref(10, 11, 12, 13))
items += item(2, "Puces : Trump ne signera pas, la loi entre en vigueur le 1er janvier", "Technologie", "probable",
              "Dimanche 27/12, Donald Trump a déclaré sur Truth Social qu’il ne signerait pas le texte, jugé inutile et dommageable aux relations avec la Chine, mais le laisserait devenir loi. Jeudi, il avait dit : « je vais le signer ». Cela corrige notre édition d’hier. " + ref(14, 15, 16))
items += item(3, "Wall Street : léger repli lundi", "Marchés", "probable",
              "Clôtures du 28/12 : Dow Jones 50 481,92 (−0,11 %), S&amp;P 500 7 418,97 (−0,16 %), Nasdaq Composite 25 090,63 (−0,38 %), après un Nasdaq à −1,2 % en séance. Dollar en hausse, or en baisse de plus de 1 %. " + ref(1, 2, 3))
items += item(4, "Taux : adjudications faibles, dix ans au-dessus de 5 %", "Économie", "probable",
              "Les rendements ont monté après une faible demande à deux adjudications de titres du Trésor ; le dix ans avait dépassé 5 % dès le 21/12. Aucun niveau du 28/12 n’a été lu. " + ref(2, 8))
items += item(5, "Fed : minutes mercredi, deux hausses pricées", "Économie", "probable",
              "Les minutes de la réunion des 8-9 décembre sont attendues mercredi 30/12. La Fed a relevé ses taux et laissé entendre d’autres hausses ; les marchés en pricent au moins deux en 2027. " + ref(3, 4))
items += item(6, "Pétrole : pic puis repli de plus d’un dollar", "Marchés", "probable",
              "Le baril a bondi à l’annonce de la frappe puis cédé plus de 1 $ sur l’espoir d’une détente au Moyen-Orient (Reuters, extrait). Le dernier niveau lu du Brent est ≈ 90,80 $ le 24/12 ; aucune clôture du 28/12 n’a été trouvée. " + ref(2, 6, 7))
items += item(7, "Or et bitcoin", "Marchés", "probable",
              "Or : 3 652,78 $ l’once le 24/12 (−15,4 % depuis janvier), puis baisse de plus de 1 % le 28/12. Bitcoin : environ 49 000 $ le 24/12, −45 % sur l’année ; aucun cours du 28/12 trouvé. " + ref(2, 5))
items += item(8, "Ukraine : deux trêves annoncées, prolongation en débat", "Géopolitique", "probable",
              "Pauses annoncées du 31/12 au 2/01 et du 6 au 8/01 (une source donne le 5 au 7). Kyiv propose de les prolonger ; Vladimir Poutine dit n’avoir reçu aucune demande. Aucun développement du 28/12 trouvé. " + ref(20, 21, 22, 23, 24))

conv = [Rule(LIGHT, 0.5, 2, 2), P("Conventions et limites", "sub", fontSize=8.5),
        P("Le romain porte les faits rattachés à une source ; l’italique porte la lecture de HUGINN ; les scénarios "
          "sont isolés. Niveaux de confiance : <i>confirmé</i> établi par une source primaire ou plusieurs sources "
          "concordantes ; <i>probable</i> sources secondaires concordantes ; <i>spéculatif</i> "
          "source unique ou hypothèse. Les numéros renvoient à la page 11. Édition préparée avec des outils numériques d’aide à la "
          "recherche et à la rédaction. <b>Limite importante :</b> les sites n’ont pu être ouverts (accès réseau restreint) ; "
          "les faits reposent sur des extraits de moteur de recherche, aucun document primaire n’a été lu. "
          "Édition arrêtée le mardi 29/12 à 7 h (Paris), avant l’ouverture des marchés européens : les valeurs sont les dernières clôtures disponibles, datées. Aucun conflit d’intérêts identifié sur les sujets traités. Rien ici ne constitue un conseil en investissement.", "small")]

std_page(doc, "Résumé exécutif", [
    ("full", [P("Résumé exécutif", "kicker"), P("Huit informations avant l’ouverture des marchés", "title"),
              Spacer(0, 2),
              P("Mardi 29 décembre : une frappe sur Cuba, une loi sur les puces sans signature, des taux qui mordent.", "dek"),
              Spacer(0, 6)] + items),
    ("bottom", conv),
])

mk_table = table([
    ["Repère", "Niveau", "Variation", "Date · nature de la donnée"],
    ["Dow Jones", "50 481,92", "−0,11 %", "Clôture lundi 28/12 " + ref(2, 3)],
    ["S&amp;P 500", "7 418,97", "−0,16 %", "Clôture lundi 28/12 " + ref(2, 3)],
    ["Nasdaq Composite", "25 090,63", "−0,38 %", "Clôture lundi 28/12 " + ref(2, 3)],
    ["Rendement 10 ans (É.-U.)", "n. d.", "en hausse", "Séance du 28/12 ; &gt; 5 % le 21/12 " + ref(2, 8)],
    ["Brent", "≈ 90,80 $", "n. d.", "Dernier niveau lu : 24/12 " + ref(6)],
    ["Or (spot)", "3 652,78 $", "−15,4 % sur 2026", "24/12 ; −1 % ou plus le 28/12 " + ref(2, 5)],
    ["Bitcoin", "≈ 49 000 $", "−45 % sur 2026", "Cours du 24/12 " + ref(5)],
], [96, 70, 100, FULLW - 266])

mk_cols = [
    P("Une séance marquée par la géopolitique", "sub"),
    P("Les indices ont ouvert en baisse, le Nasdaq cédant jusqu’à 1,2 % avant de réduire ses pertes, puis ont clos sur un recul modéré. Reuters lie la prudence à la frappe sur Cuba et à la fragilité du sentiment sur l’IA. Les volumes d’après-Noël étaient probablement faibles (hypothèse HUGINN). " + ref(1, 2) + " " + conf("probable")),
    P("Dollar, or et taux : un réflexe de repli", "sub"),
    P("Le dollar a progressé, l’or a perdu plus de 1 % et les rendements ont monté après une demande faible à deux adjudications. L’or ne joue donc pas son rôle de refuge : il souffre de taux réels élevés, comme le suggérait déjà la baisse du 21/12. " + ref(2, 8, 9) + " " + conf("probable")),
    P("Pétrole : l’annonce, puis l’oubli", "sub"),
    P("Le baril a bondi puis cédé plus de 1 $ : Cuba ne vend guère de pétrole, et le marché a vite jugé l’effet direct limité. La direction de la semaine dépendra de l’Iran et du Golfe. " + ref(2, 7) + " " + conf("spéculatif")),
]

std_page(doc, "Marchés financiers", [
    ("full", [P("Marchés financiers", "kicker"),
              P("Un repli sans panique : le marché pèse la frappe sur Cuba", "title"),
              Spacer(0, 2),
              P("Dernières clôtures : lundi 28 décembre. Marchés américains ouverts mardi.", "dek"),
              Spacer(0, 5), mk_table,
              P("Extraits de dépêches ; aucun prix n’a été vérifié sur une source primaire. « n. d. » : donnée non trouvée.", "note")]),
    ("cols", mk_cols),
    ("bottom", lecture("Un or qui baisse un jour de frappe militaire <b>montre que, fin 2026, les taux pèsent plus lourd que la peur : le marché n’achète plus la protection, il vend ce qui ne rapporte rien.</b> "
                       "Objection : un seul jour de séance creuse, interprété d’après des extraits. "
                       + conf("probable") + " pour les niveaux ; " + conf("spéculatif") + " pour la lecture.")),
])

cal = table([
    ["Date", "Événement", "Statut de la donnée"],
    ["Mer. 30/12", "Minutes de la Fed (réunion des 8-9/12)", "Récit " + ref(2)],
    ["31/12-2/01", "Première trêve, Ukraine", "Récit " + ref(22)],
    ["01/01/2027", "Entrée en vigueur de la loi sur les puces", "Récit " + ref(14)],
    ["6-8/01", "Seconde trêve (5-7 selon une source)", "Récit " + ref(20, 22)],
    ["26-27/01", "Réunion de la Fed (dates de l’édition précédente)", "Non relu"],
], [56, 112, (FULLW - 16) / 2 - 168])

eco_cols = [
    P("Des adjudications qui testent l’appétit", "sub"),
    P("Reuters relève une faible demande à deux adjudications de titres du Trésor lundi. Quand l’État américain emprunte à plus de 5 % sur dix ans et que les acheteurs hésitent, le coût du capital pour tout le reste de l’économie suit. Les chiffres détaillés des adjudications n’ont pas été trouvés. " + ref(2, 8) + " " + conf("probable")),
    P("Fed : le calendrier de la semaine", "sub"),
    P("Les minutes de la réunion des 8-9 décembre paraîtront mercredi. Elles diront à quel point les gouverneurs envisagent de poursuivre : les marchés pricent au moins deux hausses en 2027, dont une possible dès janvier. Il s’agit d’un compte rendu, non d’une décision. " + ref(3, 4) + " " + conf("probable")),
    P("L’énergie comme variable d’inflation", "sub"),
    P("Le Brent oscille autour de 90 $ après un bond d’environ 10 $ la semaine précédant Noël. Tant que cette prime pèse, la Fed juge l’inflation d’après des coûts d’énergie qu’elle ne contrôle pas. " + ref(6, 7) + " " + conf("probable")),
    cal,
    P("Aucune publication macroéconomique majeure identifiée ce mardi. Dates tirées d’extraits.", "note"),
]

std_page(doc, "Économie mondiale", [
    ("full", [P("Économie mondiale", "kicker"),
              P("Taux élevés, demande fragile : le Trésor sous observation", "title"),
              Spacer(0, 2),
              P("Fin d’année calme en données, mais la politique monétaire de janvier se prépare.", "dek"),
              Spacer(0, 4)]),
    ("cols", eco_cols),
    ("bottom", lecture("Une adjudication faible alors que la Fed laisse entendre des hausses <b>signale que le marché exige désormais une prime pour prêter à l’État, et pas seulement pour anticiper la banque centrale.</b> "
                       "Objection : deux adjudications ne font pas une tendance. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

geo_table = table([
    ["Date", "Événement retrouvé", "Source"],
    ["21/12/2026", "Le Congrès envoie la loi sur les puces au président", ref(14)],
    ["24/12/2026", "Trump : « je vais le signer » ; début de la trêve de Noël", ref(18, 21)],
    ["27/12/2026", "Trump annonce qu’il ne signera pas", ref(14, 15)],
    ["28/12/2026", "Frappe américaine sur La Havane ; Cuba rompt ses relations", ref(10, 12)],
    ["À venir", "01/01 : loi en vigueur ; trêves ukrainiennes ; réaction chinoise", ref(14, 22)],
], [76, FULLW - 116, 40])

geo_cols = [
    P("Cuba : une opération présentée comme limitée", "sub"),
    P("D’après Al Jazeera et CNBC, la frappe a visé des entrepôts de drones et un chantier naval de La Havane ; Washington parle d’une opération « limitée » et Donald Trump dit ne pas chercher d’autres frappes. Cuba a rompu ses relations. Les jours précédents, un navire de guerre avait été vu près de l’île. Les bilans humains et les dégâts n’ont pas été lus. " + ref(10, 11, 12, 13) + " " + conf("probable")),
    P("Puces : la loi passera sans lui", "sub"),
    P("Le texte, voté 331 à 0, est le plus important remaniement des contrôles américains depuis 2018, selon un récit : localisation des puces exportées et mise en œuvre par le département du Commerce. Pékin a promis des « contre-mesures résolues » et envisagerait des restrictions sur les terres rares. " + ref(14, 17, 19) + " " + conf("probable")),
    P("Ukraine : prolonger ou non les pauses", "sub"),
    P("Deux pauses sont annoncées. Kyiv propose de les prolonger ; Vladimir Poutine dit n’avoir reçu aucune demande. Les dates varient selon les sources, et les trêves précédentes ont été entachées de milliers de violations rapportées. " + ref(20, 22, 23, 24) + " " + conf("spéculatif")),
]

std_page(doc, "Géopolitique et stratégie", [
    ("full", [P("Géopolitique et stratégie", "kicker"),
              P("Cuba, puces, trêves : trois dossiers où l’annonce précède l’application", "title"),
              Spacer(0, 2),
              P("La frappe a eu lieu selon deux médias ; la loi est actée ; les pauses ukrainiennes restent fragiles.", "dek"), Spacer(0, 3)]),
    ("cols", geo_cols),
    ("bottom", [geo_table, P("Dates tirées d’extraits ; aucune page ouverte.", "note")]),
])

tech1 = []
tech1 += qa("1. Que s’est-il passé entre jeudi et dimanche ?",
            "Jeudi 24/12, Trump disait à NBC qu’il signerait ; dimanche 27/12, il annonçait sur Truth Social qu’il ne signerait pas, mais laisserait la loi entrer en vigueur. " + ref(14, 15, 18) + " " + conf("probable"))
tech1 += qa("2. Pourquoi le 1er janvier ?",
            "Le Congrès a transmis le texte le 21/12 ; le président dispose de dix jours, dimanches exclus, pour signer ou opposer son veto, faute de quoi le texte devient loi (calcul HUGINN d’après la règle générale). " + ref(14, 15) + " " + conf("probable"))
tech1 += qa("3. Que prévoit le texte ?",
            "Restrictions renforcées sur les puces d’IA avancées vers les pays préoccupants, exigence que les puces restent là où elles sont exportées, vérification de localisation, mise en œuvre confiée au Commerce. " + ref(14, 17) + " " + conf("probable"))
tech1 += qa("4. Qui s’inquiète ?",
            "Pékin menace de contre-mesures ; le ministre japonais du Commerce dit que le texte pourrait fragiliser la coopération sur les contrôles. La trêve commerciale a été prolongée de six mois sans couvrir ce volet. " + ref(17, 19) + " " + conf("probable"))
tech1 += qa("5. Que surveiller ?",
            "Les règles d’application du Commerce, la liste des puces visées, la réaction chinoise sur les terres rares, d’éventuelles exemptions pour les alliés.")

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 1/2", "kicker"),
              P("Loi sur les puces : la promesse retirée, le texte maintenu", "title"), Spacer(0, 2),
              P("Voté sans opposition, le texte deviendra loi malgré les réserves de celui qui devait le signer.",
                "dek"), Spacer(0, 3)]),
    ("cols", tech1),
    ("bottom", lecture("Un président qui laisse passer sans signer <b>garde la distance avec Pékin tout en laissant à son administration la maîtrise de l’application : le vrai pouvoir est dans les règles du Commerce.</b> "
                       "Objection : nous ne connaissons ni ses motifs ni la teneur des règles. "
                       + conf("spéculatif") + " pour la lecture ; " + conf("probable") + " pour les faits.")),
])

deep = [
    P("Ce que l’on sait", "sub"),
    P("Texte adopté par 331 voix contre 0 à la Chambre et sans objection au Sénat ; refus de signature annoncé le 27/12 ; entrée en vigueur le 1er janvier ; vérification de localisation ; menace chinoise. Ce texte serait le troisième à devenir loi sans signature présidentielle en deux mandats. " + ref(14, 15, 16)),
    P("Ce que chacun a intérêt à dire", "sub"),
    P("La Maison-Blanche gagne à dire que les pouvoirs existants suffisent et que le texte est superflu ; Pékin gagne à rendre ses menaces crédibles avant l’application ; les fabricants d’équipements alliés et Nvidia gagnent à plaider pour des licences souples. <i>Lecture HUGINN.</i> " + conf("spéculatif")),
    P("Contradiction à signaler", "sub"),
    P("Trump dit que la loi est « inutile » mais l’a d’abord promis signée : soit le jugement a changé en trois jours, soit l’annonce de jeudi visait un autre public. Aucune source ne tranche. " + ref(15, 18) + " " + conf("spéculatif")),
]
deep_tbl = table([
    ["Mécanisme", "Ce qu’il vise", "Incertitude"],
    ["Localisation des puces", "Contrebande", "Techniques non lues"],
    ["Mise en œuvre par le Commerce", "Calendrier réel", "Règles inconnues"],
    ["Entrée en vigueur au 01/01", "Effet juridique", "Date d’application ?"],
], [88, (FULLW - 16) / 2 - 156, 68])
deep2 = [deep_tbl,
         P("Sources : " + ref(14, 15, 17), "note"),
         P("Analyse : l’exécutif garde la main sur le tempo", "sub"),
         P("<i>Calcul HUGINN : une loi en vigueur sans que le président l’ait portée donne au Congrès une victoire de principe, mais le délai d’édiction des règles appartient au Commerce. Si ces règles tardent, la loi existe sans effet pratique ; si elles sont rapides, Pékin répondra, vraisemblablement par les terres rares. L’incertitude porte donc moins sur le texte que sur le calendrier de l’administration. Rien de cela n’est lu dans le texte.</i>"),
         P("Trois scénarios pour janvier", "sub"),
         P("<b>A. Application lente</b> : règles du Commerce tardives, riposte chinoise symbolique. " + conf("spéculatif")),
         P("<b>B. Escalade</b> : règles rapides, restrictions chinoises sur les terres rares. " + conf("spéculatif")),
         P("<b>C. Marchandage</b> : exemptions pour des alliés contre des licences chinoises. " + conf("spéculatif")),
         P("<i>À surveiller : textes d’application du Commerce, annonces du ministère chinois du Commerce.</i>")]

std_page(doc, "Technologie et IA", [
    ("full", [P("Technologie et IA · 2/2 · analyse approfondie", "kicker"),
              P("Une loi sans signature : qui tient le calendrier ?", "title"),
              Spacer(0, 2),
              P("Trois mécanismes rapportés, une contradiction, et une lecture sur le tempo de l’application.",
                "dek"),
              Spacer(0, 3)]),
    ("cols", deep + deep2),
    ("bottom", lecture("Une loi se juge moins à son vote qu’à <b>qui écrit les règles d’application, et à quelle vitesse.</b> "
                       "Objection : les mécanismes décrits viennent de résumés, pas du texte. "
                       + conf("spéculatif") + " pour les scénarios.")),
])

opp_rows = [
    opp("Verdict", "<b>Aucune opportunité assez solide aujourd’hui.</b> Deux pistes examinées, écartées."),
    opp("Piste 1", "Un service de vérification de localisation des puces exportées, pour fabricants et distributeurs soumis à la loi du 1er janvier. Le besoin est réel sur le papier, mais le texte d’application n’existe pas, la technique exigée n’est pas connue, et les fabricants de puces et d’équipements établis sont mieux placés. " + ref(14, 17)),
    opp("Piste 2", "Un approvisionnement en aimants et terres rares hors de Chine, en cas de restrictions de Pékin. Besoin plausible, mais aucun prix, client ni capacité disponible trouvé dans nos extraits, et les chaînes concernées exigent des capitaux lourds. " + ref(19, 25)),
    opp("Pourquoi n’en retenir aucune", "Aucun acheteur identifié, aucun prix, aucune donnée de demande ; la règle d’application manque."),
    opp("Prochain test", "Après publication des règles du Commerce, vérifier si des entreprises annoncent des dépenses de conformité chiffrées. Sans cela, abandonner."),
]

std_page(doc, "Entrepreneuriat", [
    ("full", [P("Entrepreneuriat et stratégie · opportunité du jour", "kicker"),
              P("Pas d’opportunité assez solide aujourd’hui : deux pistes écartées", "title"),
              Spacer(0, 2),
              P("Un cadre juridique qui arrive avant ses règles ne fait pas un marché.",
                "dek"),
              Spacer(0, 8)] + opp_rows),
    ("bottom", lecture("Dire qu’une opportunité n’existe pas est aussi une information : <b>mieux vaut constater un vide que bâtir une thèse sur un besoin supposé.</b> "
                       "L’appréciation de HUGINN n’est pas chiffrée. "
                       + conf("spéculatif") + ".", title="Niveau de confiance")),
])

concept = [
    P("Définition", "sub"),
    P("Le <b>ratio de couverture</b> (bid-to-cover) d’une adjudication mesure le montant total des offres reçues rapporté au montant émis. Un ratio de 2,5 signifie qu’il y a eu deux fois et demie plus de demande que de titres offerts. Plus il baisse, plus l’État doit accepter un rendement élevé pour placer sa dette. Définition générale, non tirée d’une source consultée aujourd’hui."),
    P("Pourquoi elle compte aujourd’hui", "sub"),
    P("Reuters rapporte une faible demande à deux adjudications de titres du Trésor lundi, alors que le dix ans dépasse 5 %. Les détails (ratios, rendements) n’ont pas été trouvés ; c’est donc le type d’indicateur à regarder dans les prochaines adjudications. " + ref(2, 8)),
    P("Ce que cela change, et ce que cela ne change pas", "sub"),
    P("Un ratio isolé bruite : il varie avec la taille de l’émission et la saison, et les fêtes réduisent la participation. Il vaut mieux le comparer à sa moyenne des douze derniers mois et regarder aussi l’écart entre le rendement obtenu et le rendement coté avant l’adjudication (la « queue »)."),
    P("Un exemple d’école", "sub"),
    P("Exemple hors données du jour : l’État émet 69 Md$ et reçoit 172,5 Md$ d’offres, soit un ratio de 2,5. Si, la fois suivante, les offres tombent à 138 Md$ pour le même montant, le ratio passe à 2,0 : la demande a reculé d’un cinquième."),
    P("Ce qu’il faut observer", "sub"),
    P("– Le ratio et la queue des prochaines adjudications.", "bodyl"),
    P("– La part des acheteurs étrangers et des courtiers.", "bodyl"),
    P("– Les rendements cotés avant et après chaque adjudication.", "bodyl"),
]

std_page(doc, "Concept du jour", [
    ("full", [P("Concept du jour", "kicker"), P("Le ratio de couverture : mesurer l’appétit pour la dette", "title"),
              Spacer(0, 2),
              P("Comment lire une adjudication faible.", "dek"),
              Spacer(0, 4)]),
    ("cols", concept),
    ("bottom", lecture("Le ratio de couverture rappelle que <b>le rendement d’un État est aussi le prix de la confiance de ses acheteurs, observable à chaque adjudication.</b> "
                       "L’exemple est un calcul d’école, non une mesure des adjudications du jour.", title="Pourquoi le retenir")),
])

retenir = [
    P("Trois leçons", "sub"),
    P("– Une promesse de signature n’est pas une signature : la réalité du pouvoir se lit dans l’application. " + ref(14, 15), "bodyl"),
    P("– Une opération militaire « limitée » se juge à la réponse de l’adversaire, ici la rupture diplomatique. " + ref(10, 12), "bodyl"),
    P("– Un or qui baisse et un dollar qui monte rappellent le poids des taux. " + ref(2, 9), "bodyl"),
    P("Court terme (cette semaine)", "sub"),
    P("30/12 : minutes de la Fed ; 31/12-2/01 : première trêve ; 01/01 : loi sur les puces en vigueur ; réaction de Cuba et de ses alliés. " + ref(2, 14, 22)),
    P("Moyen terme (janvier-mars)", "sub"),
    P("6-8/01 : seconde trêve ; règles du Commerce ; fin janvier : réunion de la Fed. " + ref(14, 20)),
]
surveiller = [
    P("Risques", "sub"),
    P("– Une escalade autour de Cuba, malgré le discours sur une opération limitée. " + ref(10, 12) + " " + conf("spéculatif"), "bodyl"),
    P("– Une restriction chinoise sur les terres rares. " + ref(17, 25) + " " + conf("spéculatif"), "bodyl"),
    P("– Une demande de dette américaine plus faible. " + ref(2, 8) + " " + conf("probable"), "bodyl"),
    P("Opportunités", "sub"),
    P("– Aucune assez solide (page 8).", "bodyl"),
    P("Tendances à surveiller", "sub"),
    P("– Les contrôles à l’exportation appliqués par le Commerce. " + ref(14, 17), "bodyl"),
    P("– Le pétrole comme variable d’inflation importée. " + ref(6, 7), "bodyl"),
]
scen = table([
    ["Scénario", "Ce qui le déclencherait", "Ce qui changerait"],
    ["A. Calme relatif", "Pas de nouvelle frappe, règles du Commerce lentes",
     "Marchés stables, Fed au centre"],
    ["B. Escalade", "Nouvelle opération ou riposte, restrictions sur les terres rares",
     "Dollar, pétrole et primes de risque en hausse"],
    ["C. Choc de taux", "Adjudications faibles, minutes de la Fed fermes",
     "Rendements plus hauts, actions sous pression"],
], [90, 206, FULLW - 296])

std_page(doc, "Analyse stratégique", [
    ("full", [P("Analyse stratégique", "kicker"), P("Ce qu’il faut retenir, ce qu’il faut surveiller", "title"),
              Spacer(0, 2),
              P("Une frappe, une loi sans signature, des taux sous tension : l’année finit par les marges.",
                "dek"), Spacer(0, 3)]),
    ("cols", retenir + surveiller),
    ("bottom", [scen, P("Les scénarios sont des hypothèses de travail, pas des prévisions ; ils ne sont pas pondérés. "
                        + conf("spéculatif") + ".", "note")]
     + lecture("Notre ligne : <b>la semaine se jouera sur les taux plus que sur Cuba</b> : si la frappe reste isolée, les adjudications et les minutes de la Fed pèseront davantage. "
               "La donnée à attendre est la prochaine adjudication de titres du Trésor. "
               "Objection : une réplique de Cuba ou de ses alliés ferait passer la géopolitique devant. "
               + conf("spéculatif") + ".")),
])

G = []
G.append(("Marchés financiers", [
    src(1, "Wall Street stocks fall amid Cuba strikes, tech losses", "The Business Journal", "28/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://thebusinessjournal.com/wall-street-stocks-cuba-strikes", "secondaire"),
    src(2, "World stocks under pressure, dollar gains after US strike on Cuba", "GMA News (dépêche Reuters)", "28/12/2026 (titre lu dans la recherche)",
        "https://www.gmanetwork.com/news/topstories/world/1013982/world-stocks-under-pressure-dollar-gains-after-us-strike-on-cuba/story/", "secondaire"),
    src(3, "World stocks under pressure, dollar gains after US strike on Cuba", "Yahoo Finance (dépêche Reuters)", "28/12/2026 (titre lu dans la recherche)",
        "https://finance.yahoo.com/markets/stocks/articles/stocks-hesitant-us-bill-curb-010655883.html", "secondaire"),
    src(4, "Wall Street week ahead: Investors eye Fed minutes to close out volatile US stocks year", "Business Recorder (Reuters)", "décembre 2026 (date non lue)",
        "https://www.brecorder.com/news/40455582/wall-street-week-ahead-investors-eye-fed-minutes-to-close-out-volatile-us-stocks-year", "secondaire"),
    src(5, "Bitcoin down about 45% in 2026 as gold slides roughly 14%", "Crypto Briefing", "fin décembre 2026 (date non lue)",
        "https://cryptobriefing.com/bitcoin-down-45-percent-2026-gold-14/", "secondaire"),
]))
G.append(("Économie mondiale et matières premières", [
    src(6, "Brent steadies at US$90.80 a barrel on Christmas Eve", "Nation Thailand", "24/12/2026",
        "https://www.nationthailand.com/news/world/40075037", "secondaire"),
    src(7, "Brent Surges to $94 in Pre-Christmas Rally", "OilPrice.com", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://oilprice.com/Energy/Crude-Oil/Brent-Surges-to-94-in-Pre-Christmas-Rally.html", "secondaire"),
    src(8, "Gold falls 1% as 10-year US Treasury yield tops 5% on Dec 21", "Nation Thailand", "21/12/2026",
        "https://www.nationthailand.com/business/40074902", "secondaire"),
    src(9, "Gold slips near three-week low as rate-hike bets lift yields", "Kitco (dépêche)", "21/12/2026",
        "https://www.kitco.com/news/off-the-wire/2026-12-21/gold-slips-near-three-week-low-rate-hike-bets-lift-yields", "secondaire"),
]))
G.append(("Géopolitique et stratégie", [
    src(10, "US launches military strike against Cuba", "Al Jazeera", "28/12/2026 (titre lu dans la recherche)",
        "https://www.aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba", "secondaire"),
    src(11, "US launches strike on Cuba: What we know", "Al Jazeera", "28/12/2026 (titre lu dans la recherche)",
        "https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know", "secondaire"),
    src(12, "Trump says U.S. launched a ‘precision strike’ against Cuba", "CNBC", "28/12/2026 (titre lu dans la recherche)",
        "https://www.cnbc.com/2026/12/28/cuba-precision-strike-trump-missile.html", "secondaire"),
    src(13, "US warship seen near Cuba after Trump’s latest threat: What we know so far", "Al Jazeera", "26/12/2026",
        "https://aljazeera.com/news/2026/12/26/us-warship-seen-near-cuba-after-trumps-latest-threat-what-we-know-so-far", "secondaire"),
    src(14, "Trump says he won’t sign chips export control bill but it can become law without him", "CTV News (dépêche AP)", "27/12/2026 (titre lu dans la recherche)",
        "https://www.ctvnews.ca/business/article/trump-says-he-wont-sign-chips-export-control-bill-but-it-can-become-law-without-him/", "secondaire"),
    src(15, "Trump rejects bipartisan bill on chip security for foreign adversaries", "The Philadelphia Inquirer", "27/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.inquirer.com/news/nation-world/trump-reject-bipartisan-bill-chip-security-foreign-adversaries-lutnick-20261227.html", "secondaire"),
    src(16, "Trump won’t sign China chip export bill but will let it become law", "StockAnalysis", "27/12/2026 (titre lu dans la recherche)",
        "https://stockanalysis.com/news/trump-lets-chip-export-bill-become-law/", "secondaire"),
    src(17, "Trump set to sign bill seeking AI chip curbs on China: What we know", "Al Jazeera", "25/12/2026",
        "https://aljazeera.com/news/2026/12/25/trump-set-to-sign-bill-seeking-ai-chip-curbs-on-china-what-we-know", "secondaire"),
    src(18, "Trump to sign bill restricting China’s access to AI chips; Beijing threatens retaliation", "Dawn (dépêche Reuters)", "24-25/12/2026 (titre lu dans la recherche)",
        "https://www.dawn.com/news/2053698/trump-to-sign-bill-restricting-chinas-access-to-ai-chips-beijing-threatens-retaliation", "secondaire"),
    src(19, "Trump to sign bill restricting China’s access to AI chips, Beijing warns of countermeasures", "Arab News", "25/12/2026 (titre reconstitué d’après l’adresse de la page)",
        "https://www.arabnews.com/world/trump-to-sign-bill-restricting-chinas-access-to-ai-chips-beijing-warns-of-countermeasures-3017718", "secondaire"),
    src(20, "Russia, Ukraine agree holiday ceasefire: Will it hold?", "Al Jazeera", "12/12/2026",
        "https://aljazeera.com/news/2026/12/12/russia-ukraine-agree-holiday-ceasefire-will-it-hold", "secondaire"),
    src(21, "Ukraine’s Zelenskyy calls for truce extension as Russia reports violations", "Al Jazeera", "24/12/2026",
        "https://www.aljazeera.com/amp/news/2026/12/24/russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes", "secondaire"),
    src(22, "Trump-Putin Ukraine Ceasefire: Russia Confirms New Year Truce as 25 December Pause Remains Unclear", "IBTimes UK", "décembre 2026 (date non lue)",
        "https://www.ibtimes.co.uk/kremlin-putin-proposed-ukraine-ceasefires-new-year-christmas-1838306", "secondaire"),
    src(23, "Ukraine proposes extending holiday ceasefires with Russia to prevent war from resuming, Zelensky says", "Kyiv Independent", "décembre 2026 (titre reconstitué d’après l’adresse de la page)",
        "https://kyivindependent.com/ukraine-proposes-extending-holiday-ceasefires-with-russia-to-prevent-war-from-resuming-zelensky-says/", "secondaire"),
    src(24, "Zelenskyy proposes extending ceasefire with Russia, Putin says no further requests received", "WION", "décembre 2026 (titre lu dans la recherche)",
        "https://www.wionews.com/world/zelenskyy-proposes-extending-ceasefire-with-russia-putin-says-no-further-requests-received-1798136523355/amp", "secondaire"),
    src(25, "China weighs broader rare earth export curbs in showdown over US chip bill, sources say", "Taipei Times (Reuters)", "24/12/2026",
        "https://www.taipeitimes.com/News/biz/archives/2026/12/24/2003869994", "secondaire"),
]))
NREFS = sum(len(g[1]) for g in G)

sources_page(doc, "Sources et références", "Ce que nous avons réellement consulté",
             "Consultées sous forme d’extraits de recherche le 29 décembre 2026. Primaire : émise par l’acteur "
             "concerné ; secondaire : média ou agrégateur. Aucune source primaire n’a été lue.", G,
             "Limites : les sites n’ont pu être ouverts (accès réseau restreint), faits tirés d’extraits ; pas de clôture du 28/12 pour le Brent, l’or, le bitcoin ni les taux ; les adjudications faibles viennent d’un seul récit sans chiffres ; la frappe sur Cuba est rapportée par Al Jazeera et CNBC, mais une recherche distincte n’a trouvé que des menaces, et les bilans ne sont pas lus ; "
             "la date du 1er janvier découle d’un récit et d’une règle générale de délai ; les dates de la seconde trêve varient (6-8 ou 5-7/01) ; la définition de la page 9 est générale. Aucun conflit d’intérêts identifié.")

total = doc.save()
print(f"OK {OUT} pages={total} refs={NREFS}")
