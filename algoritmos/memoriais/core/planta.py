# -*- coding: utf-8 -*-
"""Planta A4 retrato no layout da planta do SIGEF (mapa com grade geográfica,
quadros de dados, legenda de vértices e limites), desenhada com QPainter.
Sai como PNG (para o Word) e como PDF.
"""
import math
import re

try:
    from qgis.PyQt.QtCore import Qt, QPointF, QRectF, QBuffer, QByteArray, QIODevice, QMarginsF
    from qgis.PyQt.QtGui import (QImage, QPainter, QPen, QBrush, QColor, QFont, QPolygonF,
                                 QFontMetricsF, QPainterPath, QPdfWriter, QPageSize, QPageLayout)
except ImportError:  # testes fora do QGIS
    from PyQt5.QtCore import Qt, QPointF, QRectF, QBuffer, QByteArray, QIODevice, QMarginsF
    from PyQt5.QtGui import (QImage, QPainter, QPen, QBrush, QColor, QFont, QPolygonF,
                             QFontMetricsF, QPainterPath, QPdfWriter, QPageSize, QPageLayout)

from . import geodesia as g
from .memorial import grupos_confrontacao

try:
    from ....traducao import tr
    from ....compat import DICA_FONTE_SEM_SERIFA
except (ImportError, ValueError):  # testes fora do QGIS
    def tr(texto):
        return texto
    DICA_FONTE_SEM_SERIFA = getattr(QFont, "SansSerif")

ESCALAS = [250, 500, 750, 1000, 1250, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 7500, 10000,
           12500, 15000, 20000, 25000, 30000, 40000, 50000, 60000, 75000, 100000, 150000, 200000,
           250000, 500000]

PAG_W, PAG_H = 19.0, 27.7  # cm (A4 com margens de 1 cm)
FORMATOS = {"A4": (21.0, 29.7), "A3": (29.7, 42.0), "A2": (42.0, 59.4), "A1": (59.4, 84.1),
            "A0": (84.1, 118.9)}
BLOCO_INF = 10.1  # cm ocupados por cabeçalho, quadros e legenda (abaixo do mapa)


def area_util(formato):
    w, h = FORMATOS.get(formato, FORMATOS["A4"])
    return w - 2.0, h - 2.0


def formato_auto(dados):
    """Formato pelo número de vértices (para os códigos caberem)."""
    n = len(dados.get("ordem", []))
    for lim, f in ((150, "A4"), (400, "A3"), (800, "A2"), (1600, "A1")):
        if n <= lim:
            return f
    return "A0"

# ------------------------------------------------------------------ estilos
# Códigos de tipo de limite do SIGEF (confira com o seu banco; textos também são reconhecidos)
CODIGOS_LIMITE = {
    "LA1": "cerca", "LA2": "muro", "LA3": "estrada", "LA4": "vala", "LA5": "canal",
    "LA6": "ideal", "LA7": "art_nt",
    "LN1": "agua", "LN2": "cumeada", "LN3": "grota", "LN4": "crista", "LN5": "pe",
    "LN6": "nat_nt",
}
PALAVRAS_LIMITE = [
    ("cerca", "cerca"), ("muro", "muro"), ("vala", "vala"), ("canal", "canal"),
    ("estrada", "estrada"), ("rodovia", "estrada"), ("linha ideal", "ideal"), ("ideal", "ideal"),
    ("corpo", "agua"), ("curso", "agua"), ("rio", "agua"), ("igarap", "agua"), ("córrego", "agua"),
    ("corrego", "agua"), ("cumeada", "cumeada"), ("grota", "grota"), ("crista", "crista"),
    ("pé de", "pe"), ("pe de", "pe"), ("natural", "nat_nt"), ("artificial", "art_nt"),
]
ESTILOS = {  # chave: (rótulo, cor, largura px@300dpi, tracejado, extra)
    "ideal": ("Linha ideal", "#E06666", 3, [10, 3, 2, 3], None),
    "art_nt": ("Limite artificial não tipificado", "#E06666", 3, None, None),
    "agua": ("Corpo d'água ou curso d'água", "#45C7DC", 4, None, None),
    "cumeada": ("Linha de cumeada", "#A0522D", 3, [10, 3, 2, 3], None),
    "grota": ("Grota", "#6FA8DC", 3, [6, 4], None),
    "crista": ("Crista de encosta", "#555555", 3, [5, 4], None),
    "pe": ("Pé de encosta", "#555555", 3, [1, 3], None),
    "nat_nt": ("Limite natural não tipificado", "#6AA84F", 3, None, None),
    "muro": ("Muro", "#000000", 3, None, "tracos"),
    "estrada": ("Estrada", "#E69138", 4, None, None),
    "vala": ("Vala", "#8B5A2B", 3, [10, 3, 2, 3, 2, 3], None),
    "canal": ("Canal", "#3D5AFE", 4, None, None),
    "cerca": ("Cerca", "#000000", 3, None, "x"),
    "": ("Limite", "#000000", 4, None, None),
}


def chave_limite(valor):
    s = (valor or "").strip()
    if not s:
        return ""
    cod = s.upper().replace(" ", "")[:3]
    if cod in CODIGOS_LIMITE:
        return CODIGOS_LIMITE[cod]
    b = s.lower()
    for pal, k in PALAVRAS_LIMITE:
        if pal in b:
            return k
    return ""


def tipo_vertice(v):
    t = (v.get("tipo") or "").strip().upper()[:1]
    if t in "MPVO" and t:
        return t
    m = re.search(r"-([MPVO])-", (v.get("codigo") or "").upper())
    return m.group(1) if m else ""


# ------------------------------------------------------------------ utilidades
def _fonte(px, negrito=False, italico=False):
    f = QFont("Arial")
    f.setStyleHint(DICA_FONTE_SEM_SERIFA)  # sem Arial (Linux): outra sem serifa
    f.setPixelSize(max(5, int(round(px))))
    f.setBold(negrito)
    f.setItalic(italico)
    return f


def _milhar(v):
    return f"{int(round(v)):,}".replace(",", ".")


def _ajuste_afim(pares):
    """Ajusta y = c0 + c1*a + c2*b por mínimos quadrados (3x3, sem numpy)."""
    S = [[0.0] * 3 for _ in range(3)]
    t = [0.0] * 3
    for a, b, y in pares:
        r = (1.0, a, b)
        for i in range(3):
            t[i] += r[i] * y
            for j in range(3):
                S[i][j] += r[i] * r[j]
    # Gauss
    M = [S[i] + [t[i]] for i in range(3)]
    for c in range(3):
        piv = max(range(c, 3), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        if abs(M[c][c]) < 1e-18:
            return None
        for r in range(3):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, 4):
                    M[r][k] -= f * M[c][k]
    return [M[i][3] / M[i][i] for i in range(3)]


def _caixa(p, r, cor=QColor(0, 0, 0), larg=2):
    p.setPen(QPen(cor, larg))
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.drawRect(r)


def _campo(p, x, y, w, rotulo, valor, pt, alinh=Qt.AlignmentFlag.AlignLeft, tam_val=7.2):
    """Rótulo em negrito e valor embaixo. Devolve a altura usada."""
    h1 = 8 * pt * 1.15
    p.setFont(_fonte(7.6 * pt, negrito=True))
    p.setPen(QPen(QColor(0, 0, 0)))
    p.drawText(QRectF(x, y, w, h1), int(alinh | Qt.AlignmentFlag.AlignVCenter), rotulo)
    p.setFont(_fonte(tam_val * pt))
    p.drawText(QRectF(x, y + h1 * 0.92, w, h1), int(alinh | Qt.AlignmentFlag.AlignVCenter),
               valor or "")
    return h1 * 2


def _desenhar_limite(p, a, b, chave, escala_px=1.0):
    rot, cor, larg, tr, extra = ESTILOS.get(chave, ESTILOS[""])
    pen = QPen(QColor(cor), larg * escala_px)
    pen.setCapStyle(Qt.PenCapStyle.FlatCap)
    if tr:
        pen.setDashPattern(tr)
    p.setPen(pen)
    p.drawLine(a, b)
    comp = math.hypot(b.x() - a.x(), b.y() - a.y())
    if not extra or comp < 1:
        return
    ux, uy = (b.x() - a.x()) / comp, (b.y() - a.y()) / comp
    passo = 34 * escala_px
    p.setPen(QPen(QColor(cor), 2 * escala_px))
    d = passo / 2
    while d < comp:
        c = QPointF(a.x() + ux * d, a.y() + uy * d)
        s = 7 * escala_px
        if extra == "x":
            for ang in (45, -45):
                ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                vx, vy = ux * ca - uy * sa, ux * sa + uy * ca
                p.drawLine(QPointF(c.x() - vx * s, c.y() - vy * s), QPointF(c.x() + vx * s, c.y() + vy * s))
        else:  # traços perpendiculares
            p.drawLine(QPointF(c.x() - uy * s, c.y() + ux * s), QPointF(c.x() + uy * s, c.y() - ux * s))
        d += passo


def _desenhar_vertice(p, q, tipo, esc=1.0):
    esc *= 1.3
    r = 8 * esc
    if tipo == "M":
        p.setPen(QPen(QColor(0, 0, 0), 2 * esc))
        p.setBrush(QBrush(QColor(255, 255, 255)))
        p.drawEllipse(q, r, r)
        p.setBrush(QBrush(QColor(0, 0, 0)))
        p.drawEllipse(q, 2.2 * esc, 2.2 * esc)
    elif tipo == "P":
        p.setPen(QPen(QColor(0, 0, 0), 1.8 * esc))
        p.setBrush(QBrush(QColor(255, 255, 255)))
        p.drawEllipse(q, 5.5 * esc, 5.5 * esc)
    elif tipo == "O":
        p.setPen(QPen(QColor(0, 0, 0), 1.8 * esc))
        p.setBrush(QBrush(QColor(255, 230, 0)))
        p.drawEllipse(q, 6.5 * esc, 6.5 * esc)
    else:  # V ou desconhecido
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(QColor(0, 0, 0)))
        p.drawEllipse(q, 5 * esc, 5 * esc)


class _Ocupacao:
    """Retângulos já ocupados, com grade para consulta rápida (milhares de rótulos)."""

    def __init__(self, cel):
        self.cel = max(cel, 1.0)
        self.grade = {}

    def _celulas(self, r):
        c = self.cel
        for i in range(int(r.left() // c), int(r.right() // c) + 1):
            for j in range(int(r.top() // c), int(r.bottom() // c) + 1):
                yield (i, j)

    def add(self, r):
        for k in self._celulas(r):
            self.grade.setdefault(k, []).append(r)

    def _vizinhos(self, r):
        vistos = set()
        for k in self._celulas(r):
            for o in self.grade.get(k, ()):
                if id(o) not in vistos:
                    vistos.add(id(o))
                    yield o

    def hit(self, r):
        return any(r.intersects(o) for o in self._vizinhos(r))

    def conta(self, r):
        return sum(1 for o in self._vizinhos(r) if r.intersects(o))


# ------------------------------------------------------------------ página
def desenhar_pagina(p, pxcm, dados, info, logo=None, pw=PAG_W, ph=PAG_H):
    """Desenha a planta inteira num retângulo de PAG_W x PAG_H cm a partir de (0,0).

    info: dicionário de textos do carimbo (ver documento.info_planta).
    logo: QImage ou None.
    """
    pt = pxcm * 2.54 / 72.0  # px por ponto tipográfico
    W = pw * pxcm
    dy = (ph - PAG_H) * pxcm  # deslocamento dos quadros (o mapa cresce com a folha)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    p.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
    p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

    # ---------------------------------------------------------------- mapa
    externo = QRectF(0, 0, W, 17.6 * pxcm + dy)
    moldura = externo.adjusted(0.75 * pxcm, 0.55 * pxcm, -0.75 * pxcm, -0.55 * pxcm)
    p.fillRect(externo, QColor(255, 255, 255))
    p.fillRect(moldura, QColor(242, 242, 242))

    ordem = dados["ordem"]
    modo = dados["modo"]
    es = [v["e"] for v in ordem]
    ns = [v["n"] for v in ordem]
    emin, emax, nmin, nmax = min(es), max(es), min(ns), max(ns)
    bw, bh = max(emax - emin, 1.0), max(nmax - nmin, 1.0)
    fw_m = moldura.width() / pxcm / 100.0
    fh_m = moldura.height() / pxcm / 100.0
    s_min = max(bw / fw_m, bh / fh_m) * 1.30
    escala = next((s for s in ESCALAS if s >= s_min), int(math.ceil(s_min / 1000.0) * 1000))
    k = pxcm * 100.0 / escala
    ce, cn = (emin + emax) / 2, (nmin + nmax) / 2
    cx, cy = moldura.center().x(), moldura.center().y()

    def tela(e, n):
        return QPointF(cx + (e - ce) * k, cy - (n - cn) * k)

    def terreno(x, y):
        return ce + (x - cx) / k, cn - (y - cy) / k

    # relação geográfica <-> UTM local (afim; erro desprezível na escala do lote)
    cE = _ajuste_afim([(v["lon"], v["lat"], v["e"]) for v in ordem])
    cN = _ajuste_afim([(v["lon"], v["lat"], v["n"]) for v in ordem])

    def geo_tela(lon, lat):
        return tela(cE[0] + cE[1] * lon + cE[2] * lat, cN[0] + cN[1] * lon + cN[2] * lat)

    p.save()
    p.setClipRect(moldura)

    # vizinhos
    fonte_viz = _fonte(6.5 * pt, italico=True)
    partes = dados.get("partes") or [dados]
    principal = QPainterPath()
    principal.setFillRule(Qt.FillRule.OddEvenFill)
    for parte_ in partes:
        principal.addPolygon(QPolygonF([tela(v["e"], v["n"]) for v in parte_["ordem"]]))
        principal.closeSubpath()

    def dentro(q):
        return principal.contains(q)
    for viz in dados.get("vizinhos", []):
        for anel in viz["aneis"]:
            p.setPen(QPen(QColor(150, 150, 150), 1.5))
            p.setBrush(QBrush(QColor(255, 255, 255)))
            p.drawPolygon(QPolygonF([tela(e, n) for e, n in anel]))

    # parcela
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QBrush(QColor(200, 200, 200)))
    p.drawPath(principal)
    for s in dados["segmentos"]:
        _desenhar_limite(p, tela(s["de"]["e"], s["de"]["n"]), tela(s["para"]["e"], s["para"]["n"]),
                         chave_limite(s.get("tipo", "")))

    # cruzetas da grade
    linhas_x, linhas_y = [], []  # (valor, posição) para rótulos
    lado_terreno = moldura.width() / k
    if modo == "sigef" and cE and cN:
        lon_a, lat_a = _inv(cE, cN, *terreno(moldura.left(), moldura.bottom()))
        lon_b, lat_b = _inv(cE, cN, *terreno(moldura.right(), moldura.top()))
        dlon = abs(lon_b - lon_a)
        passo = _passo_geo(dlon)
        lon = math.ceil(min(lon_a, lon_b) / passo) * passo
        lons = []
        while lon <= max(lon_a, lon_b):
            lons.append(lon)
            lon += passo
        lat = math.ceil(min(lat_a, lat_b) / passo) * passo
        lats = []
        while lat <= max(lat_a, lat_b):
            lats.append(lat)
            lat += passo
        latc = (lat_a + lat_b) / 2
        lonc = (lon_a + lon_b) / 2
        for lo in lons:
            linhas_x.append((g.dms(lo, 3), geo_tela(lo, latc).x()))
        for la in lats:
            linhas_y.append((g.dms(la, 3), geo_tela(lonc, la).y()))
        cruz = [(geo_tela(lo, la)) for lo in lons for la in lats]
    else:
        gi = next((v for v in (10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000)
                   if lado_terreno / v <= 4.5), 10000)
        e_ini, n_top = terreno(moldura.left(), moldura.top())
        e_fim, n_bot = terreno(moldura.right(), moldura.bottom())
        ee = math.ceil(e_ini / gi) * gi
        while ee <= e_fim:
            linhas_x.append(("E " + _milhar(ee), tela(ee, cn).x()))
            ee += gi
        nn = math.ceil(n_bot / gi) * gi
        while nn <= n_top:
            linhas_y.append(("N " + _milhar(nn), tela(ce, nn).y()))
            nn += gi
        cruz = [QPointF(x, y) for _, x in linhas_x for _, y in linhas_y]
    p.setPen(QPen(QColor(90, 90, 90), 1.6))
    cz = 0.22 * pxcm
    for c in cruz:
        p.drawLine(QPointF(c.x() - cz, c.y()), QPointF(c.x() + cz, c.y()))
        p.drawLine(QPointF(c.x(), c.y() - cz), QPointF(c.x(), c.y() + cz))

    # ---------------------------------------------------- rótulos no mapa
    ocupados = _Ocupacao(0.6 * pxcm)
    telas = [tela(v["e"], v["n"]) for v in ordem]
    for q in telas:
        ocupados.add(QRectF(q.x() - 12, q.y() - 12, 24, 24))
    cxp = sum(q.x() for q in telas) / len(telas)
    cyp = sum(q.y() for q in telas) / len(telas)

    # nomes dos vizinhos
    p.setFont(fonte_viz)
    fmv = QFontMetricsF(p.font())
    pts_princ = telas
    for viz in dados.get("vizinhos", []):
        if not (viz.get("nome") and viz["aneis"]):
            continue
        anel = max(viz["aneis"], key=len)
        vis = QPolygonF([tela(e, n) for e, n in anel]).intersected(QPolygonF(moldura))
        if vis.count() < 3:
            continue
        txt = str(viz["nome"])
        w, h = fmv.horizontalAdvance(txt) + 10, fmv.height()
        bb = vis.boundingRect()
        melhor, nota = None, -1
        for i in range(1, 14):
            for j in range(1, 14):
                c = QPointF(bb.left() + bb.width() * i / 14, bb.top() + bb.height() * j / 14)
                r = QRectF(c.x() - w / 2, c.y() - h / 2, w, h)
                cantos = [r.topLeft(), r.topRight(), r.bottomLeft(), r.bottomRight()]
                if not all(vis.containsPoint(q, Qt.FillRule.OddEvenFill) for q in cantos):
                    continue
                if any(dentro(q) for q in cantos):
                    continue
                if ocupados.hit(r):
                    continue
                d = min(min(math.hypot(c.x() - q.x(), c.y() - q.y()) for q in pts_princ), 2.0 * pxcm)
                if d > nota:
                    melhor, nota = r, d
        if melhor is not None:
            p.setPen(QPen(QColor(110, 110, 110)))
            p.drawText(melhor, int(Qt.AlignmentFlag.AlignCenter), txt)
            ocupados.add(melhor)

    # confrontantes (fora da parcela)
    p.setFont(_fonte(6 * pt, italico=True))
    fm = QFontMetricsF(p.font())
    grupos = []
    for parte_ in partes:
        gp = grupos_confrontacao(parte_["segmentos"])
        if len(gp) > 1 and gp[0]["conf"] == gp[-1]["conf"]:
            gp[0]["segs"] = gp[-1]["segs"] + gp[0]["segs"]
            gp.pop()
        grupos.extend(gp)
    for gr in grupos:
        nome = (gr["conf"] or "").strip()
        if not nome:
            continue
        if len(nome) > 50:
            nome = nome[:48] + "…"
        larg = fm.horizontalAdvance(nome) + 10
        feito = False
        for s in sorted(gr["segs"], key=lambda q: -q["dist"])[:4]:
            a, b = tela(s["de"]["e"], s["de"]["n"]), tela(s["para"]["e"], s["para"]["n"])
            comp = max(math.hypot(b.x() - a.x(), b.y() - a.y()), 1)
            if comp < larg * 0.6:
                continue
            ang = math.degrees(math.atan2(b.y() - a.y(), b.x() - a.x()))
            if ang > 90 or ang < -90:
                ang += 180
            nx, ny = -(b.y() - a.y()) / comp, (b.x() - a.x()) / comp
            mm = QPointF((a.x() + b.x()) / 2, (a.y() + b.y()) / 2)
            if (cxp - mm.x()) * nx + (cyp - mm.y()) * ny > 0:
                nx, ny = -nx, -ny
            for frac in (0.5, 0.35, 0.65, 0.2, 0.8):
                m = QPointF(a.x() + (b.x() - a.x()) * frac, a.y() + (b.y() - a.y()) * frac)
                for off in (0.3, 0.55, 0.85):
                    c = QPointF(m.x() + nx * off * pxcm, m.y() + ny * off * pxcm)
                    p.save()
                    p.translate(c)
                    p.rotate(ang)
                    r = QRectF(-larg / 2, -0.2 * pxcm, larg, 0.4 * pxcm)
                    caixa = p.transform().mapRect(r)
                    if moldura.contains(caixa) and not ocupados.hit(caixa):
                        p.setPen(QPen(QColor(30, 30, 30)))
                        p.drawText(r, int(Qt.AlignmentFlag.AlignCenter), nome)
                        ocupados.add(caixa)
                        feito = True
                    p.restore()
                    if feito:
                        break
                if feito:
                    break
            if feito:
                break

    # vértices + códigos (fuga de sobreposição e linha de chamada)
    p.setFont(_fonte(6.2 * pt))
    fm = QFontMetricsF(p.font())

    # centro da parte de cada vértice (para empurrar o rótulo para fora da parte certa)
    centro_v = []
    for parte_ in partes:
        qs = [tela(v["e"], v["n"]) for v in parte_["ordem"]]
        cx_, cy_ = sum(q.x() for q in qs) / len(qs), sum(q.y() for q in qs) / len(qs)
        centro_v.extend([(cx_, cy_)] * len(qs))

    raio_lot = 1.2 * pxcm
    grade_v = {}
    for iv, q in enumerate(telas):
        grade_v.setdefault((int(q.x() // raio_lot), int(q.y() // raio_lot)), []).append(iv)

    def lotacao(iv):
        q = telas[iv]
        gi, gj = int(q.x() // raio_lot), int(q.y() // raio_lot)
        n_ = 0
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for o in grade_v.get((gi + di, gj + dj), ()):
                    if math.hypot(telas[o].x() - q.x(), telas[o].y() - q.y()) < raio_lot:
                        n_ += 1
        return n_

    denso = len(ordem) > 60
    ordem_tipo = {"M": 0, "P": 1, "O": 2, "V": 3}
    if denso:  # marcos primeiro; depois os menos apertados (cabem mais rótulos)
        seq = sorted(range(len(ordem)), key=lambda iv: (ordem_tipo.get(tipo_vertice(ordem[iv]), 3), lotacao(iv)))
        distancias = (0.1, 0.25, 0.45, 0.7)
    else:
        seq = sorted(range(len(ordem)), key=lotacao, reverse=True)
        distancias = (0.12, 0.3, 0.5, 0.75, 1.0, 1.35, 1.75, 2.2, 2.8)
    area_util = moldura.adjusted(4, 4, -4, -4)
    rotulos = []
    sem_rotulo = 0
    for iv in seq:
        q = telas[iv]
        cod = (ordem[iv].get("codigo") or "").strip() or "?"
        w, h = fm.horizontalAdvance(cod) + 8, fm.height()
        cxv, cyv = centro_v[iv]
        base = math.atan2(q.y() - cyv, q.x() - cxv)
        cands = []
        for dist in distancias:
            for da in range(0, 360, 15 if not denso else 30):
                d = da if da <= 180 else da - 360
                ang = base + math.radians(d)
                ox = q.x() + math.cos(ang) * (dist * pxcm + abs(math.cos(ang)) * w / 2)
                oy = q.y() + math.sin(ang) * (dist * pxcm + abs(math.sin(ang)) * h / 2)
                r = QRectF(ox - w / 2, oy - h / 2, w, h)
                cantos = [r.topLeft(), r.topRight(), r.bottomLeft(), r.bottomRight(), r.center()]
                ndentro = sum(1 for c in cantos if dentro(c))
                pen = 0 if ndentro == 0 else (5 if ndentro == 5 else 9)
                cands.append((dist * 10 + abs(d) / 25.0 + pen, r))
        cands.sort(key=lambda c: c[0])
        escolhido = next((r for _, r in cands if area_util.contains(r) and not ocupados.hit(r)), None)
        if escolhido is None:
            if denso:  # sem espaço: fica só o símbolo (o código está na tabela)
                sem_rotulo += 1
                continue
            escolhido = min((c[1] for c in cands if area_util.contains(c[1])),
                            key=lambda r: ocupados.conta(r),
                            default=QRectF(q.x() + 10, q.y() - h, w, h))
        ocupados.add(escolhido)
        rotulos.append((q, escolhido, cod))
    dados["_sem_rotulo"] = sem_rotulo
    for q, r, _ in rotulos:
        c = r.center()
        if math.hypot(c.x() - q.x(), c.y() - q.y()) > 0.5 * pxcm:
            alvo = QPointF(min(max(q.x(), r.left()), r.right()), min(max(q.y(), r.top()), r.bottom()))
            p.setPen(QPen(QColor(80, 80, 80), 1.2))
            p.drawLine(q, alvo)
    for v, q in zip(ordem, telas):
        _desenhar_vertice(p, q, tipo_vertice(v))
    p.setPen(QPen(QColor(0, 0, 0)))
    for q, r, cod in rotulos:
        p.drawText(r, int(Qt.AlignmentFlag.AlignCenter), cod)

    # norte
    nx0, ny0 = moldura.right() - 0.8 * pxcm, moldura.top() + 0.25 * pxcm
    seta = QPainterPath()
    seta.moveTo(nx0, ny0 + 0.45 * pxcm)
    seta.lineTo(nx0 + 0.25 * pxcm, ny0 + 1.3 * pxcm)
    seta.lineTo(nx0, ny0 + 1.1 * pxcm)
    seta.lineTo(nx0 - 0.25 * pxcm, ny0 + 1.3 * pxcm)
    seta.closeSubpath()
    p.setPen(QPen(QColor(0, 0, 0), 1.5))
    p.setBrush(QBrush(QColor(0, 0, 0)))
    p.drawPath(seta)
    p.setFont(_fonte(9 * pt, negrito=True))
    p.drawText(QRectF(nx0 - 0.5 * pxcm, ny0, 1.0 * pxcm, 0.45 * pxcm), int(Qt.AlignmentFlag.AlignCenter), "N")

    # escala gráfica
    alvo = moldura.width() / k / 5
    passos = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000, 20000]
    seg_m = max((s for s in passos if s * 4 <= alvo * 1.2), default=passos[0])
    bl = seg_m * k
    bx, by = moldura.left() + 0.35 * pxcm, moldura.bottom() - 0.45 * pxcm
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QBrush(QColor(255, 255, 255, 230)))
    p.drawRect(QRectF(bx - 0.2 * pxcm, by - 0.5 * pxcm, bl * 4 + 1.5 * pxcm, 0.8 * pxcm))
    for i in range(4):
        p.setPen(QPen(QColor(0, 0, 0), 1.5))
        p.setBrush(QBrush(QColor(0, 0, 0) if i % 2 == 0 else QColor(255, 255, 255)))
        p.drawRect(QRectF(bx + i * bl, by, bl, 0.12 * pxcm))
    p.setFont(_fonte(5.5 * pt))
    p.setPen(QPen(QColor(0, 0, 0)))
    for i in range(5):
        p.drawText(QRectF(bx + i * bl - pxcm, by - 0.42 * pxcm, 2 * pxcm, 0.38 * pxcm),
                   int(Qt.AlignmentFlag.AlignCenter), _milhar(seg_m * i) + (" m" if i == 4 else ""))
    p.restore()

    # moldura e rótulos da grade nos quatro lados
    _caixa(p, moldura, larg=2)
    _caixa(p, externo, larg=2)
    p.setFont(_fonte(6 * pt))
    p.setPen(QPen(QColor(0, 0, 0)))
    for txt, x in linhas_x:
        for y0, y1, yt in ((moldura.top(), moldura.top() - 0.15 * pxcm, externo.top() + 0.05 * pxcm),
                           (moldura.bottom(), moldura.bottom() + 0.15 * pxcm, moldura.bottom() + 0.12 * pxcm)):
            p.drawLine(QPointF(x, y0), QPointF(x, y1))
            p.drawText(QRectF(x - 1.5 * pxcm, yt, 3 * pxcm, 0.38 * pxcm), int(Qt.AlignmentFlag.AlignCenter), txt)
    for txt, y in linhas_y:
        for x0, x1, xt in ((moldura.left(), moldura.left() - 0.15 * pxcm, externo.left() + 0.4 * pxcm),
                           (moldura.right(), moldura.right() + 0.15 * pxcm, moldura.right() + 0.35 * pxcm)):
            p.drawLine(QPointF(x0, y), QPointF(x1, y))
            p.save()
            p.translate(xt, y)
            p.rotate(-90)
            p.drawText(QRectF(-1.6 * pxcm, -0.19 * pxcm, 3.2 * pxcm, 0.38 * pxcm),
                       int(Qt.AlignmentFlag.AlignCenter), txt)
            p.restore()

    # ---------------------------------------------------------------- cabeçalho
    y = 17.8 * pxcm + dy
    cab = QRectF(0, y, W, 1.85 * pxcm)
    x_txt = 0.2 * pxcm
    if logo is not None and not logo.isNull():
        alt = cab.height() - 0.2 * pxcm
        lw = alt * logo.width() / logo.height()
        if lw > 4.2 * pxcm:
            lw = 4.2 * pxcm
            alt = lw * logo.height() / logo.width()
        p.drawImage(QRectF(0.1 * pxcm, y + (cab.height() - alt) / 2, lw, alt), logo)
        x_txt = 0.1 * pxcm + lw + 0.3 * pxcm
    p.setPen(QPen(QColor(0, 0, 0)))
    p.setFont(_fonte(15 * pt))
    area_tit = QRectF(x_txt, y + 0.1 * pxcm, W - x_txt, 0.9 * pxcm)
    p.drawText(area_tit, int(Qt.AlignmentFlag.AlignCenter), info.get("titulo", "PLANTA DO IMÓVEL RURAL"))
    p.setFont(_fonte(10 * pt, negrito=True))
    p.drawText(QRectF(x_txt, y + 0.95 * pxcm, W - x_txt, 0.7 * pxcm), int(Qt.AlignmentFlag.AlignCenter),
               info.get("subtitulo", ""))

    # ---------------------------------------------------------------- quadro 1
    y = 19.8 * pxcm + dy
    q1 = QRectF(0, y, W, 2.75 * pxcm)
    _caixa(p, q1)
    meio = W * 0.5
    p.drawLine(QPointF(meio, q1.top()), QPointF(meio, q1.bottom()))
    pad = 0.15 * pxcm
    cw = meio - 2 * pad
    lh = 0.66 * pxcm
    xl = pad
    yy = y + 0.05 * pxcm
    _campo(p, xl, yy, cw, "Denominação:", info.get("denominacao"), pt)
    yy += lh
    _campo(p, xl, yy, cw * 0.55, "Proprietário(a):", info.get("proprietario"), pt)
    _campo(p, xl + cw * 0.57, yy, cw * 0.43, "CPF/CNPJ:", info.get("cpf_cnpj"), pt)
    yy += lh
    _campo(p, xl, yy, cw * 0.4, "Matrícula do imóvel:", info.get("matricula"), pt)
    _campo(p, xl + cw * 0.42, yy, cw * 0.58, "Cartório de Registro de Imóveis:", info.get("cns"), pt)
    yy += lh
    _campo(p, xl, yy, cw * 0.4, "Código INCRA/SNCR:", info.get("sncr"), pt)
    _campo(p, xl + cw * 0.42, yy, cw * 0.58, "Município:", info.get("municipio"), pt)

    xr = meio + pad
    yy = y + 0.05 * pxcm
    _campo(p, xr, yy, cw, "Natureza da Área:", info.get("natureza"), pt)
    yy += lh
    _campo(p, xr, yy, cw, "Responsável Técnico(a):", info.get("rt"), pt)
    yy += lh
    _campo(p, xr, yy, cw * 0.55, "Formação:", info.get("formacao"), pt)
    _campo(p, xr + cw * 0.55, yy, cw * 0.45, "Conselho Profissional:", info.get("conselho"), pt,
           Qt.AlignmentFlag.AlignRight)
    yy += lh
    _campo(p, xr, yy, cw * 0.5, "Cód. Credenciado(a):", info.get("credenciamento"), pt)
    _campo(p, xr + cw * 0.5, yy, cw * 0.5, "Documento de RT:", info.get("art"), pt,
           Qt.AlignmentFlag.AlignRight)

    # ---------------------------------------------------------------- quadro 2
    y = 22.65 * pxcm + dy
    q2 = QRectF(0, y, W, 0.85 * pxcm)
    _caixa(p, q2)
    cols = [
        ("Área (Sistema Geodésico Local):" if modo == "sigef" else "Área (plano UTM):",
         info.get("area", ""), 0.0, 0.22, Qt.AlignmentFlag.AlignLeft),
        ("Perímetro:", info.get("perimetro", ""), 0.24, 0.13, Qt.AlignmentFlag.AlignHCenter),
        ("Sistema Geodésico:", "SIRGAS 2000", 0.37, 0.15, Qt.AlignmentFlag.AlignHCenter),
        ("Sistema de Coordenadas:", info.get("sist_coord", ""), 0.53, 0.22, Qt.AlignmentFlag.AlignHCenter),
        ("Escala:", f"1:{_milhar(escala)}", 0.76, 0.11, Qt.AlignmentFlag.AlignHCenter),
        ("Formato:", info.get("formato", "A4"), 0.88, 0.12, Qt.AlignmentFlag.AlignRight),
    ]
    for rot, val, x0, cwf, al in cols:
        _campo(p, pad + x0 * (W - 2 * pad), y + 0.05 * pxcm, cwf * (W - 2 * pad), rot, val, pt, al)
    p.drawLine(QPointF(meio, q2.top()), QPointF(meio, q2.top()))

    # ---------------------------------------------------------------- quadro 3 (legenda + data)
    y = 23.6 * pxcm + dy
    q3 = QRectF(0, y, W, 3.55 * pxcm)
    _caixa(p, q3)
    p.drawLine(QPointF(meio, q3.top()), QPointF(meio, q3.bottom()))
    p.setFont(_fonte(6 * pt))
    lin = 0.36 * pxcm
    # coluna 1: vértices + limites artificiais
    itens_c1 = [("vM", "Vértice tipo M"), ("vP", "Vértice tipo P"), ("vV", "Vértice tipo V"),
                ("vO", "Vértice tipo O"), ("cerca", None), ("muro", None), ("estrada", None),
                ("vala", None), ("canal", None)]
    itens_c2 = [("ideal", None), ("art_nt", None), ("agua", None), ("cumeada", None), ("grota", None),
                ("crista", None), ("pe", None), ("nat_nt", None), ("imovel", "Imóvel em estudo"),
                ("confr", "Imóveis confrontantes")]
    lin = 0.335 * pxcm

    def item(x, yy, chave, rot):
        sx0, sx1 = x, x + 0.75 * pxcm
        yc = yy + lin / 2
        if chave in ("vM", "vP", "vV", "vO"):
            _desenhar_vertice(p, QPointF((sx0 + sx1) / 2, yc), chave[1], 0.9)
        elif chave in ("imovel", "confr"):
            p.setPen(QPen(QColor(150, 150, 150), 1))
            p.setBrush(QBrush(QColor(200, 200, 200) if chave == "imovel" else QColor(255, 255, 255)))
            p.drawRect(QRectF(sx0, yc - 0.09 * pxcm, sx1 - sx0, 0.18 * pxcm))
        else:
            _desenhar_limite(p, QPointF(sx0, yc), QPointF(sx1, yc), chave, 0.6)
        p.setPen(QPen(QColor(0, 0, 0)))
        txt = rot or ESTILOS[chave][0]
        p.drawText(QRectF(sx1 + 0.12 * pxcm, yy, 4.0 * pxcm, lin),
                   int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter), txt)

    p.setFont(_fonte(5.8 * pt))
    for i, (c, r) in enumerate(itens_c1):
        item(pad, y + 0.08 * pxcm + i * lin, c, r)
    for i, (c, r) in enumerate(itens_c2):
        item(pad + 3.7 * pxcm, y + 0.08 * pxcm + i * lin, c, r)

    # lado direito: data, local e assinatura
    p.setPen(QPen(QColor(0, 0, 0)))
    _campo(p, xr, y + 0.1 * pxcm, cw * 0.5, "Data:", info.get("data"), pt)
    ya = y + 2.55 * pxcm
    p.setPen(QPen(QColor(0, 0, 0), 1.5))
    p.drawLine(QPointF(xr + cw * 0.08, ya), QPointF(xr + cw * 0.92, ya))
    p.setFont(_fonte(6.8 * pt, negrito=True))
    p.drawText(QRectF(xr, ya + 0.05 * pxcm, cw, 0.4 * pxcm), int(Qt.AlignmentFlag.AlignCenter),
               info.get("rt") or "Responsável Técnico(a)")
    p.setFont(_fonte(6 * pt))
    sub = " – ".join(x for x in (info.get("conselho"), info.get("credenciamento")) if x)
    p.drawText(QRectF(xr, ya + 0.4 * pxcm, cw, 0.35 * pxcm), int(Qt.AlignmentFlag.AlignCenter), sub)

    # rodapé
    p.setFont(_fonte(5.5 * pt, italico=True))
    p.setPen(QPen(QColor(80, 80, 80)))
    p.drawText(QRectF(0, 27.22 * pxcm + dy, W, 0.4 * pxcm),
               int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter),
               info.get("rodape", "Coordenadas, azimutes, distâncias, área e perímetro conforme o memorial descritivo.")
               + (f" {dados['_sem_rotulo']} vértice(s) sem código no desenho por falta de espaço: "
                  "ver a tabela de coordenadas." if dados.get("_sem_rotulo") else ""))
    return escala


def _inv(cE, cN, e, n):
    """Inverte o ajuste afim: (e, n) -> (lon, lat)."""
    a, b = cE[1], cE[2]
    c, d = cN[1], cN[2]
    det = a * d - b * c
    de, dn = e - cE[0], n - cN[0]
    return (d * de - b * dn) / det, (-c * de + a * dn) / det


def _passo_geo(dlon):
    """Intervalo da grade geográfica (graus) para ~3-4 linhas."""
    segs = [1, 2, 5, 10, 15, 20, 30, 60, 120, 300, 600, 900, 1800, 3600]
    alvo = dlon * 3600 / 3.5
    s = min(segs, key=lambda x: abs(x - alvo))
    # SIGEF usa intervalos não redondos; aqui preferimos valores redondos
    return s / 3600.0


# ------------------------------------------------------------------ saídas
def png(dados, info, logo=None, dpi=250, formato="A4"):
    pw, ph = area_util(formato)
    pxcm = min(dpi / 2.54, math.sqrt(3.0e7 / (pw * ph)))  # limita a ~30 megapixels
    img = QImage(int(pw * pxcm), int(ph * pxcm), QImage.Format.Format_RGB32)
    img.fill(QColor(255, 255, 255))
    p = QPainter(img)
    escala = desenhar_pagina(p, pxcm, dados, info, logo, pw, ph)
    p.end()
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    img.save(buf, "PNG")
    buf.close()
    return bytes(ba), escala


def _tamanho_pagina(formato):
    ids = {"A4": QPageSize.PageSizeId.A4, "A3": QPageSize.PageSizeId.A3, "A2": QPageSize.PageSizeId.A2,
           "A1": QPageSize.PageSizeId.A1, "A0": QPageSize.PageSizeId.A0}
    return QPageSize(ids.get(formato, QPageSize.PageSizeId.A4))


def pdf(dados, info, caminho, logo=None, formato="A4"):
    """Grava a planta em PDF. Tenta QPdfWriter; se falhar, QPrinter."""
    import os
    pw, ph = area_util(formato)
    erros = []
    try:
        w = QPdfWriter(caminho)
        w.setPageSize(_tamanho_pagina(formato))
        w.setResolution(300)
        w.setPageMargins(QMarginsF(10, 10, 10, 10), QPageLayout.Unit.Millimeter)
        w.setTitle("Planta do imóvel rural")
        w.setCreator("Memoriais Restaure")
        p = QPainter()
        if not p.begin(w):
            raise RuntimeError(tr("não consegui abrir o arquivo para escrita (está aberto em outro programa?)"))
        pxcm = w.width() / pw
        escala = desenhar_pagina(p, pxcm, dados, info, logo, pw, ph)
        p.end()
        if os.path.exists(caminho) and os.path.getsize(caminho) > 0:
            return escala
        erros.append(tr("{} não gravou o arquivo").format("QPdfWriter"))
    except Exception as e:
        erros.append(f"QPdfWriter: {e}")
    try:
        try:
            from qgis.PyQt.QtPrintSupport import QPrinter
        except ImportError:
            from PyQt5.QtPrintSupport import QPrinter
        pr = QPrinter(QPrinter.PrinterMode.HighResolution)
        pr.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
        pr.setOutputFileName(caminho)
        pr.setPageLayout(QPageLayout(_tamanho_pagina(formato), QPageLayout.Orientation.Portrait,
                                     QMarginsF(10, 10, 10, 10), QPageLayout.Unit.Millimeter))
        p = QPainter()
        if not p.begin(pr):
            raise RuntimeError(tr("não consegui abrir o arquivo para escrita (está aberto em outro programa?)"))
        rect = pr.pageLayout().paintRectPixels(pr.resolution())
        pxcm = rect.width() / pw
        escala = desenhar_pagina(p, pxcm, dados, info, logo, pw, ph)
        p.end()
        if os.path.exists(caminho) and os.path.getsize(caminho) > 0:
            return escala
        erros.append(tr("{} não gravou o arquivo").format("QPrinter"))
    except Exception as e:
        erros.append(f"QPrinter: {e}")
    raise RuntimeError("; ".join(erros))
