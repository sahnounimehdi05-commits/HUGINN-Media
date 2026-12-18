"""Gabarit HUGINN Daily Brief (reportlab).

Reproduit l'identité des éditions 001 à 005 : papier #F1EDE4, encre #171717,
rouge #8E252B, gris #777777 ; titres HuginnLF (Cormorant Garamond à chiffres
alignés), texte Newsreader 9 pt, données Spectral. Le logo du corbeau est
l'image officielle extraite des éditions publiées (assets/raven_*.png) :
ne jamais le redessiner.

Usage : un fichier d'édition (tools/editions/edition_AAAA-MM-JJ.py) décrit les
pages avec les fonctions de ce module, puis appelle build(...).
"""
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_RIGHT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Frame, Flowable, KeepTogether
from reportlab.lib.utils import ImageReader

ASSETS = Path(__file__).resolve().parent / "assets"
W, H = A4
M = 45  # marge latérale
RED = colors.HexColor("#8E252B")
INK = colors.HexColor("#171717")
PAPER = colors.HexColor("#F1EDE4")
GREY = colors.HexColor("#777777")
LIGHT = colors.HexColor("#D3CCBF")
MID = colors.HexColor("#A9A297")

for name in ["HuginnLF-SemiBold", "HuginnLF-Italic", "HuginnLF-SemiBoldItalic",
             "Newsreader9pt-Regular", "Newsreader9pt-Italic", "Newsreader9pt-SemiBold",
             "Newsreader9pt-SemiBoldItalic", "Spectral-Regular", "Spectral-Italic",
             "Spectral-SemiBold", "Spectral-SemiBoldItalic"]:
    pdfmetrics.registerFont(TTFont(name, str(ASSETS / f"{name}.ttf")))
pdfmetrics.registerFontFamily("Newsreader9pt-Regular", normal="Newsreader9pt-Regular",
                              bold="Newsreader9pt-SemiBold", italic="Newsreader9pt-Italic",
                              boldItalic="Newsreader9pt-SemiBoldItalic")
pdfmetrics.registerFontFamily("Spectral-Regular", normal="Spectral-Regular", bold="Spectral-SemiBold",
                              italic="Spectral-Italic", boldItalic="Spectral-SemiBoldItalic")
pdfmetrics.registerFontFamily("HuginnLF-SemiBold", normal="HuginnLF-SemiBold", bold="HuginnLF-SemiBold",
                              italic="HuginnLF-SemiBoldItalic", boldItalic="HuginnLF-SemiBoldItalic")
pdfmetrics.registerFontFamily("HuginnLF-Italic", normal="HuginnLF-Italic", bold="HuginnLF-SemiBoldItalic",
                              italic="HuginnLF-Italic", boldItalic="HuginnLF-SemiBoldItalic")

RAVEN_B = ImageReader(str(ASSETS / "raven_black.png"))
RAVEN_W = ImageReader(str(ASSETS / "raven_white.png"))
RAVEN_RATIO = 1488 / 1512

NB = " "


def fr(s, markup=True):
    """Typographie française : espaces insécables (et échappement de « S&P » pour les paragraphes)."""
    if markup:
        s = s.replace("S&P", "S&amp;P")
    s = re.sub(r" ([:;!?%»])", NB + r"\1", s)
    s = re.sub(r"« ", "«" + NB, s)
    s = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NB, s)
    s = re.sub(r"(\d) (\$|€|Md|M\$|pb|points|pt|h\b|bp)", r"\1" + NB + r"\2", s)
    s = s.replace("n° ", "n°" + NB)
    return s


def S(name, **kw):
    base = dict(fontName="Newsreader9pt-Regular", fontSize=9, leading=12, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)


ST = {
    "body": S("body", alignment=TA_JUSTIFY, fontSize=9.5, leading=12.8, hyphenationLang="fr_FR"),
    "bodyl": S("bodyl", fontSize=9.5, leading=12.8),
    "bodyi": S("bodyi", fontName="Newsreader9pt-Italic", alignment=TA_JUSTIFY, fontSize=9.5, leading=12.8,
               hyphenationLang="fr_FR"),
    "small": S("small", fontSize=7.6, leading=10, alignment=TA_JUSTIFY, hyphenationLang="fr_FR"),
    "kicker": S("kicker", fontName="HuginnLF-Italic", fontSize=10.5, leading=13, textColor=RED),
    "title": S("title", fontName="HuginnLF-SemiBold", fontSize=23, leading=25.5),
    "dek": S("dek", fontName="HuginnLF-Italic", fontSize=11.5, leading=14, textColor=colors.HexColor("#3a3a3a")),
    "sub": S("sub", fontName="Spectral-SemiBold", fontSize=7.6, leading=9.8, textColor=RED, spaceBefore=4),
    "h3": S("h3", fontName="HuginnLF-SemiBold", fontSize=12, leading=14),
    "lecture_t": S("lecture_t", fontName="HuginnLF-Italic", fontSize=12.5, leading=15, textColor=RED),
    "lecture": S("lecture", fontName="Newsreader9pt-Italic", fontSize=8.6, leading=11.4, alignment=TA_JUSTIFY,
                 textColor=colors.HexColor("#2b2b2b"), hyphenationLang="fr_FR"),
    "note": S("note", fontName="Spectral-Italic", fontSize=6.4, leading=8, textColor=GREY),
    "td": S("td", fontName="Spectral-Regular", fontSize=6.9, leading=8.4),
    "tdb": S("tdb", fontName="Spectral-SemiBold", fontSize=6.9, leading=8.4),
    "th": S("th", fontName="Spectral-Italic", fontSize=6.5, leading=8, textColor=GREY),
    "src": S("src", fontName="Spectral-Regular", fontSize=5.9, leading=7.3),
    "src_h": S("src_h", fontName="HuginnLF-Italic", fontSize=10, leading=12, textColor=RED, spaceBefore=4),
    "item_t": S("item_t", fontName="HuginnLF-SemiBold", fontSize=11.6, leading=13.4),
    "tag": S("tag", fontName="HuginnLF-Italic", fontSize=9, leading=10, textColor=RED),
    "tag2": S("tag2", fontName="Spectral-Italic", fontSize=6.4, leading=8, textColor=GREY),
}


def P(text, style="body", **kw):
    st = ST[style] if isinstance(style, str) else style
    if kw:
        st = ParagraphStyle(st.name + "x", parent=st, **kw)
    return Paragraph(fr(text), st)


def conf(level):
    """Niveau de confiance en ligne : confirmé / probable / spéculatif."""
    return f'<font name="Newsreader9pt-SemiBoldItalic" color="#8E252B">{level}</font>'


def ref(*n):
    return '<font name="Spectral-Regular" size="6.4" color="#777777">[' + "][".join(str(x) for x in n) + "]</font>"


class Rule(Flowable):
    def __init__(self, color=INK, width=0.6, space_before=2, space_after=4):
        super().__init__()
        self.color, self.lw, self.sb, self.sa = color, width, space_before, space_after

    def wrap(self, aw, ah):
        self.aw = aw
        return aw, self.sb + self.sa

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.lw)
        self.canv.line(0, self.sa, self.aw, self.sa)


def table(rows, widths, header=True, bold_first=True):
    data = []
    for i, r in enumerate(rows):
        line = []
        for j, cell in enumerate(r):
            if header and i == 0:
                line.append(P(cell, "th"))
            elif bold_first and j == 0:
                line.append(P(cell, "tdb"))
            else:
                line.append(P(cell, "td"))
        data.append(line)
    t = Table(data, colWidths=widths)
    style = [("FONT", (0, 0), (-1, -1), "Spectral-Regular", 7), ("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
             ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
             ("LINEBELOW", (0, 0), (-1, -2), 0.3, LIGHT)]
    if header:
        style += [("LINEABOVE", (0, 0), (-1, 0), 0.8, INK), ("LINEBELOW", (0, 0), (-1, 0), 0.5, INK)]
    style += [("LINEBELOW", (0, -1), (-1, -1), 0.8, INK)]
    t.setStyle(TableStyle(style))
    return t


def lecture(text, title="La lecture de HUGINN"):
    return [Rule(RED, 0.8, 4, 3), P(title, "lecture_t"), Spacer(0, 2), P(text, "lecture")]


# ---------------------------------------------------------------- pages

class Doc:
    def __init__(self, path, title, subject, date_line, edition):
        self.path = str(path)
        self.c = rl_canvas.Canvas(str(path), pagesize=A4, initialFontName="Spectral-Regular")
        self.c.setTitle(title)
        self.c.setAuthor("HUGINN")
        self.c.setSubject(subject)
        self.c.setCreator("HUGINN")
        self.date_line = date_line  # « Samedi 28 novembre 2026 · Édition n° 006 »
        self.edition = edition
        self.pages = []  # liste de callables (c, n, total)

    def add(self, fn):
        self.pages.append(fn)

    def save(self):
        total = len(self.pages)
        for i, fn in enumerate(self.pages, 1):
            c = self.c
            c.setFillColor(PAPER)
            c.rect(0, 0, W, H, stroke=0, fill=1)
            fn(c, i, total)
            c.showPage()
        self.c.save()
        _strip_unused_fonts(self.path)
        return total


def _strip_unused_fonts(path):
    """Retire la police Helvetica que reportlab déclare par défaut sans l'utiliser."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject
    r = PdfReader(path)
    w = PdfWriter(clone_from=r)
    alldata = b"".join(pg.get_contents().get_data() for pg in w.pages)
    for page in w.pages:
        fonts = page["/Resources"].get("/Font")
        if not fonts:
            continue
        fonts = fonts.get_object()
        for key in list(fonts.keys()):
            if fonts[key].get_object().get("/BaseFont") == "/Helvetica" and (key.encode() + b" ") not in alldata:
                del fonts[NameObject(key)]
    w.write(path)


def paper_header(c, rubric):
    y = H - 40
    rh = 12
    c.drawImage(RAVEN_B, M, y - 2, width=rh / RAVEN_RATIO, height=rh, mask="auto")
    c.setFillColor(INK)
    c.setFont("HuginnLF-SemiBold", 10.5)
    c.drawString(M + 16, y, "HUGINN")
    c.setFont("HuginnLF-Italic", 9)
    c.setFillColor(GREY)
    c.drawString(M + 16 + pdfmetrics.stringWidth("HUGINN", "HuginnLF-SemiBold", 10.5) + 9, y, "Daily Brief")
    c.setFillColor(RED)
    c.setFont("HuginnLF-Italic", 9)
    c.drawRightString(W - M, y, rubric)
    c.setStrokeColor(INK)
    c.setLineWidth(0.7)
    c.line(M, y - 7, W - M, y - 7)


def paper_footer(c, doc, n, total):
    y = 30
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.4)
    c.line(M, y + 10, W - M, y + 10)
    c.setFont("Spectral-Italic", 6.6)
    c.setFillColor(GREY)
    c.drawString(M, y, fr(doc.date_line, False))
    c.drawCentredString(W / 2 + 20, y, "Analyse éditoriale, sans valeur de conseil en investissement")
    c.setFillColor(INK)
    c.setFont("Spectral-SemiBold", 7)
    c.drawRightString(W - M, y, f"{n}{NB}/{NB}{total}")


TOP = H - 60
BOTTOM = 50
FULLW = W - 2 * M


def place(c, flows, x, ytop, w, h, label=""):
    """Place des flowables dans un cadre ; lève une erreur s'ils débordent."""
    f = Frame(x, ytop - h, w, h, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
    rest = list(flows)
    f.addFromList(rest, c)
    if rest:
        raise OverflowError(f"Débordement {label} : {len(rest)} élément(s) non placés")


def height_of(flows, w):
    h = 0
    for fl in flows:
        _, fh = fl.wrap(w, 10000)
        h += fh + fl.getSpaceBefore() + fl.getSpaceAfter()
    return h


def columns_fit(flows, w, h):
    """Vrai si flows tient dans deux colonnes de hauteur h (simulation)."""
    from reportlab.pdfgen.canvas import Canvas
    import io
    cv = Canvas(io.BytesIO())
    rest = keep_heads([_clone(f) for f in flows])
    for _ in range(2):
        fr_ = Frame(0, 0, w, h, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        fr_.addFromList(rest, cv)
    return not rest


def _clone(fl):
    import copy
    return copy.copy(fl)


class HeadGroup(Flowable):
    """Intertitre + paragraphe suivant : l'intertitre ne reste jamais seul en bas de colonne."""

    def __init__(self, head, body):
        super().__init__()
        self.head, self.body = head, body

    def wrap(self, aw, ah):
        self.aw = aw
        _, self.hh = self.head.wrap(aw, ah)
        _, self.bh = self.body.wrap(aw, ah)
        self.hsb = self.head.getSpaceBefore()
        return aw, self.hsb + self.hh + self.body.getSpaceBefore() + self.bh

    def getSpaceAfter(self):
        return self.body.getSpaceAfter()

    def draw(self):
        y = self.bh + self.body.getSpaceBefore()
        self.head.drawOn(self.canv, 0, y)
        self.body.drawOn(self.canv, 0, 0)

    def split(self, aw, ah):
        self.wrap(aw, ah)
        rest = ah - self.hsb - self.hh - self.body.getSpaceBefore()
        if rest < 26:
            return []
        parts = self.body.split(aw, rest)
        if not parts or len(parts) < 2:
            return []
        return [HeadGroup(self.head, parts[0])] + parts[1:]


def keep_heads(flows):
    """Colle chaque intertitre au paragraphe qui le suit."""
    out, i = [], 0
    while i < len(flows):
        f = flows[i]
        st = getattr(getattr(f, "style", None), "name", "")
        if (st.startswith("sub") or st.startswith("h3")) and i + 1 < len(flows):
            out.append(HeadGroup(f, flows[i + 1]))
            i += 2
        else:
            out.append(f)
            i += 1
    return out


def std_page(doc, rubric, blocks):
    """blocks : liste de ('full', [flowables]) / ('cols', [flowables], gap) / ('bottom', [flowables])."""
    def draw(c, n, total, blocks=blocks):
        paper_header(c, rubric)
        paper_footer(c, doc, n, total)
        y = TOP
        after = [b for b in blocks if b[0] == "bottom"]
        reserve = sum(height_of(b[1], FULLW) + 8 for b in after)
        for b in blocks:
            if b[0] == "full":
                h = height_of(b[1], FULLW) + 2
                place(c, b[1], M, y, FULLW, h, rubric)
                y -= h + 4
            elif b[0] == "cols":
                gap = b[2] if len(b) > 2 else 16
                cw = (FULLW - gap) / 2
                flows = list(b[1])
                avail = y - BOTTOM - reserve
                lo, hi = 20, avail
                if not columns_fit(flows, cw, hi):
                    need = hi
                    while not columns_fit(flows, cw, need) and need < 3000:
                        need += 10
                    raise OverflowError(f"Colonnes trop longues : {rubric} (disponible {hi:.0f} pt, "
                                        f"nécessaire ≈ {need:.0f} pt par colonne)")
                for _ in range(18):
                    mid = (lo + hi) / 2
                    if columns_fit(flows, cw, mid):
                        hi = mid
                    else:
                        lo = mid
                h = hi + 1
                rest = keep_heads(list(flows))
                for k in range(2):
                    f = Frame(M + k * (cw + gap), y - h, cw, h, leftPadding=0, rightPadding=0,
                              topPadding=0, bottomPadding=0)
                    f.addFromList(rest, c)
                y -= h + 6
            elif b[0] == "space":
                y -= b[1]
        for b in after:
            h = height_of(b[1], FULLW) + 2
            place(c, b[1], M, y, FULLW, h, rubric + " (bas)")
            y -= h + 6
        if y < BOTTOM - 1:
            raise OverflowError(f"Page trop pleine : {rubric}")
    doc.add(draw)


# ---------------------------------------------------------------- couverture

def cover(doc, *, date_long, edition_label, data_line, rubrics, headline, dek, chart, big, stories, toc,
          band_right):
    def draw(c, n, total):
        top = H - 48
        rh = 58
        c.drawImage(RAVEN_B, M, top - rh + 6, width=rh / RAVEN_RATIO, height=rh, mask="auto")
        c.setFillColor(INK)
        c.setFont("HuginnLF-SemiBold", 47)
        x0 = M + 68
        c.drawString(x0, top - 36, "HUGINN")
        c.setFillColor(RED)
        c.setFont("HuginnLF-Italic", 18)
        c.drawString(x0 + 2, top - 58, "Daily Brief")
        c.setFillColor(INK)
        c.setFont("HuginnLF-Italic", 15)
        c.drawRightString(W - M, top - 14, fr(date_long, False))
        c.setFont("HuginnLF-SemiBoldItalic", 15)
        c.drawRightString(W - M, top - 31, fr(edition_label, False))
        c.setFont("Spectral-Italic", 7.2)
        c.setFillColor(GREY)
        c.drawRightString(W - M, top - 47, fr(data_line, False))
        yr = top - 74
        c.setStrokeColor(INK); c.setLineWidth(0.8); c.line(M, yr, W - M, yr)
        c.setStrokeColor(RED); c.setLineWidth(0.8); c.line(M, yr - 3.5, W - M, yr - 3.5)
        y = yr - 22
        c.setFillColor(RED)
        c.setFont("HuginnLF-Italic", 12)
        c.drawString(M, y, f"{NB}{NB}·{NB}{NB}".join(rubrics))
        y -= 10
        hl = Paragraph(fr(headline), ParagraphStyle("hl", fontName="HuginnLF-SemiBold", fontSize=27,
                                                    leading=29.5, textColor=INK))
        _, hh = hl.wrap(FULLW, 400)
        hl.drawOn(c, M, y - hh)
        y -= hh + 4
        dk = Paragraph(fr(dek), ParagraphStyle("dk", fontName="HuginnLF-Italic", fontSize=12.3, leading=15,
                                               textColor=colors.HexColor("#2b2b2b")))
        _, dh = dk.wrap(FULLW, 300)
        dk.drawOn(c, M, y - dh)
        y -= dh + 10
        c.setStrokeColor(INK); c.setLineWidth(0.6); c.line(M, y, W - M, y)
        y = draw_bar_chart(c, y - 4, chart)
        # grand chiffre
        c.setStrokeColor(LIGHT); c.setLineWidth(0.5); c.line(M, y, W - M, y)
        y -= 6
        c.setFillColor(INK)
        c.setFont("HuginnLF-SemiBold", 40)
        c.drawString(M, y - 36, fr(big["value"], False))
        bx = M + 150
        t1 = Paragraph(fr(big["label"]), ParagraphStyle("bl", fontName="Spectral-Italic", fontSize=10.5,
                                                        leading=12.5, textColor=INK))
        _, h1 = t1.wrap(W - M - bx, 100)
        t1.drawOn(c, bx, y - 6 - h1)
        t2 = Paragraph(fr(big["note"]), ParagraphStyle("bn", fontName="Spectral-Italic", fontSize=7.2,
                                                       leading=9, textColor=GREY))
        _, h2 = t2.wrap(W - M - bx, 100)
        t2.drawOn(c, bx, y - 8 - h1 - h2)
        y -= max(46, 12 + h1 + h2)
        c.setStrokeColor(INK); c.setLineWidth(0.6); c.line(M, y, W - M, y)
        y -= 12
        # trois récits
        cw = (FULLW - 2 * 16) / 3
        maxh = 0
        for k, (tt, body) in enumerate(stories):
            x = M + k * (cw + 16)
            c.setFillColor(RED)
            c.setFont("HuginnLF-SemiBold", 30)
            c.drawString(x, y - 24, str(k + 1))
            tp = Paragraph(fr(tt), ParagraphStyle("st", fontName="HuginnLF-SemiBold", fontSize=12.6, leading=14,
                                                  textColor=INK))
            _, th = tp.wrap(cw - 20, 100)
            tp.drawOn(c, x + 20, y - 4 - th + 2)
            bp = Paragraph(fr(body), ParagraphStyle("sb", fontName="Newsreader9pt-Regular", fontSize=8.8,
                                                    leading=11.2, textColor=INK))
            _, bh = bp.wrap(cw, 200)
            yy = y - max(th, 26) - 8
            bp.drawOn(c, x, yy - bh)
            maxh = max(maxh, y - (yy - bh))
        # sommaire
        ty = 112
        c.setFillColor(RED)
        c.setFont("HuginnLF-Italic", 12.5)
        c.drawString(M, ty, "Dans cette édition")
        tp = Paragraph(fr(toc), ParagraphStyle("toc", fontName="Newsreader9pt-Regular", fontSize=7.3, leading=9,
                                               textColor=INK))
        _, h = tp.wrap(FULLW, 40)
        tp.drawOn(c, M, ty - 6 - h)
        if y - maxh < ty + 18:
            raise OverflowError("Couverture trop pleine")
        # bandeau noir
        bh_ = 70
        c.setFillColor(INK); c.rect(0, 0, W, bh_, stroke=0, fill=1)
        c.setFillColor(RED); c.rect(0, bh_, W, 2.2, stroke=0, fill=1)
        r = 30
        c.drawImage(RAVEN_W, M, 16, width=r / RAVEN_RATIO, height=r, mask="auto")
        c.setFillColor(PAPER)
        c.setFont("HuginnLF-SemiBold", 14)
        c.drawString(M + 40, 36, "HUGINN")
        c.setFont("Spectral-Italic", 7.6)
        c.drawString(M + 40, 23, "Publication éditoriale indépendante")
        c.setFont("Spectral-Italic", 7.4)
        c.drawRightString(W - M, 38, fr(band_right[0], False))
        c.drawRightString(W - M, 26, fr(band_right[1], False))
    doc.add(draw)


def draw_bar_chart(c, ytop, ch):
    """Barres horizontales : ch = dict(title, note, unit, bars=[(label, value, color)], xmax, step)."""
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
    n = len(bars)
    total_h = n * (bh + gap)
    xmax, step = ch["xmax"], ch["step"]
    xmin = ch.get("xmin", 0)
    span = xmax - xmin
    # grille
    c.setStrokeColor(LIGHT); c.setLineWidth(0.4)
    v = xmin
    while v <= xmax + 1e-9:
        xx = x0 + xw * (v - xmin) / span
        c.line(xx, y + 2, xx, y - total_h)
        c.setFont("Spectral-Regular", 6); c.setFillColor(GREY)
        lab = "0" if abs(v) < 1e-9 else ((("+" if v > 0 else "−") if ch.get("signed", True) else "") + f"{abs(v):.0f}" + NB + "%")
        c.drawCentredString(xx, y - total_h - 9, lab)
        v += step
    for i, (lab, val, col) in enumerate(bars):
        yy = y - (i + 1) * (bh + gap) + gap / 2
        xz = x0 + xw * (0 - xmin) / span
        c.setFillColor(INK); c.setFont("Spectral-Regular", 7.4)
        c.drawRightString(M + lab_w, yy + 2.6, fr(lab, False))
        c.setFillColor(col)
        xe = xz + xw * val / span
        c.rect(min(xz, xe), yy, abs(xe - xz), bh, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont("Spectral-SemiBold", 7)
        _d = ch.get("decimals", 1); _sg = ch.get("signed", True)
        txt = fr((("+" if val >= 0 else "−") if _sg else "") + f"{abs(val):.{_d}f} %".replace(".", ","))
        if val >= 0:
            c.drawString(xe + 4, yy + 2.6, txt)
        else:
            c.drawRightString(xe - 4, yy + 2.6, txt)
    c.setStrokeColor(INK); c.setLineWidth(0.7)
    xz = x0 + xw * (0 - xmin) / span
    c.line(xz, y + 2, xz, y - total_h)
    return y - total_h - 16


# ---------------------------------------------------------------- sources

def sources_page(doc, rubric, title, dek, groups, footer_note):
    """groups : [(titre de rubrique, [(num, texte_html)])] répartis sur deux colonnes."""
    flows = []
    for gt, items in groups:
        head = P(gt, "src_h")
        for k, (num, txt) in enumerate(items):
            para = P(f"<b>[{num}]</b> {txt}", "src", spaceAfter=2.2)
            flows.append(HeadGroup(head, para) if k == 0 else para)
    std_page(doc, rubric, [
        ("full", [P("Sources et références", "kicker"), P(title, "title"), Spacer(0, 2), P(dek, "dek")]),
        ("cols", flows, 14),
        ("bottom", [Rule(LIGHT, 0.5, 2, 3), P(footer_note, "small", fontSize=7, leading=9, textColor=GREY)]),
    ])


def src(num, title, media, date, url, kind, author=None, reconstructed=False):
    a = f"{author} · " if author else ""
    t = f"« {title} »" + (" (titre reconstitué d’après l’adresse de la page)" if reconstructed else "")
    return (num, f"{t}<br/>{media} · {a}{date} · <b>{kind}</b><br/>"
                 f'<a href="{url}" color="#8E252B"><font color="#8E252B">{url}</font></a>')
