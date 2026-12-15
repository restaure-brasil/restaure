# -*- coding: utf-8 -*-
"""Monta o .docx: memorial descritivo, tabela de coordenadas e planta com carimbo."""
from . import geodesia as g
from . import memorial as m
from . import planta
from .docx_writer import Docx

CINZA = "E7E6E6"


def _v(imovel, chave):
    """Valor para célula de tabela: vazio quando não há dado (para preencher no Word)."""
    v = m.valor(imovel, chave, vazio="")
    return v


def carregar_logo(caminho, altura_px=400):
    """Lê PNG/JPG/SVG etc. e devolve (png_bytes, proporção largura/altura) ou None."""
    if not caminho:
        return None
    try:
        from qgis.PyQt.QtCore import QBuffer, QByteArray, QIODevice, Qt
        from qgis.PyQt.QtGui import QImage
    except ImportError:
        from PyQt5.QtCore import QBuffer, QByteArray, QIODevice, Qt
        from PyQt5.QtGui import QImage
    img = QImage(caminho)
    if img.isNull() or img.height() == 0:
        return None
    if img.height() > altura_px * 2:
        img = img.scaledToHeight(altura_px, Qt.TransformationMode.SmoothTransformation)
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    img.save(buf, "PNG")
    buf.close()
    return {"png": bytes(ba), "prop": img.width() / img.height(), "img": img}


def _tam_logo(prop, alt_max, larg_max):
    alt = alt_max
    larg = alt * prop
    if larg > larg_max:
        larg = larg_max
        alt = larg / prop
    return larg, alt


def info_planta(dados, formato="auto"):
    im = dados.get("imovel", {})
    z = dados.get("zona")
    hemis = "S" if dados["ordem"][0]["lat"] < 0 else "N"
    if dados["modo"] == "sigef":
        sist = "Lat./Long. (geodésicas)"
    else:
        sist = f"UTM fuso {z}{hemis} (MC {g.mc_zona(z)}°)" if z else "UTM"
    den = _v(im, "denominacao")
    info = {k: _v(im, k) for k in ("denominacao", "proprietario", "cpf_cnpj", "matricula", "cns", "sncr",
                                   "municipio", "natureza", "rt", "formacao", "conselho", "credenciamento",
                                   "art", "data")}
    info.update({
        "titulo": "PLANTA DO IMÓVEL RURAL",
        "subtitulo": den or (f"Lote {dados.get('lote')}" if dados.get("lote") else ""),
        "area": g.num(dados["area_ha"], 4) + " ha",
        "perimetro": g.num(dados["perimetro"], 2) + " m",
        "sist_coord": sist,
        "lote": str(dados.get("lote") or ""),
        "formato": planta.formato_auto(dados) if formato in (None, "", "auto") else formato,
    })
    return info


def gerar_docx(dados, caminho, local_data=True, logo=None, formato="auto"):
    im = dict(dados.get("imovel", {}))
    modo = dados["modo"]
    lote = str(dados.get("lote") or "")
    rot_area = "Área (SGL)" if modo == "sigef" else "Área (UTM)"
    area_txt = g.num(dados["area_ha"], 4) + " ha"
    perim_txt = g.num(dados["perimetro"], 2) + " m"
    z = dados.get("zona")
    hemis = "S" if dados["ordem"][0]["lat"] < 0 else "N"
    sistema = ("SIRGAS 2000 – coordenadas geodésicas; " if modo == "sigef" else "SIRGAS 2000 – ") + \
              (f"UTM fuso {z}{hemis}, MC {g.mc_zona(z)}°" if z else "UTM")

    doc = Docx(fonte="Arial", tamanho=11)
    lg = carregar_logo(logo) if isinstance(logo, str) else logo
    if lg:
        lw, lh = _tam_logo(lg["prop"], 1.3, 6.0)
        doc.imagem(lg["png"], lw, lh, align="center", depois=6)

    # ------------------------------------------------------------ memorial
    doc.paragrafo("MEMORIAL DESCRITIVO", align="center", b=True, size=14, depois=10)
    def L(t):
        return {"t": t, "b": True, "shade": CINZA}
    w = [3.6, 4.9, 3.6, 4.9]
    doc.tabela([
        [L("Imóvel"), {"t": _v(im, "denominacao"), "span": 3}],
        [L("Proprietário(a)"), {"t": _v(im, "proprietario"), "span": 3}],
        [L("CPF/CNPJ"), _v(im, "cpf_cnpj"), L("Lote"), lote],
        [L("Matrícula"), _v(im, "matricula"), L("Cartório (CNS)"), _v(im, "cns")],
        [L("Código INCRA/SNCR"), _v(im, "sncr"), L("Natureza da área"), _v(im, "natureza")],
        [L("Município/UF"), _v(im, "municipio"), L("Comarca"), _v(im, "comarca")],
        [L("Resp. técnico"), _v(im, "rt"), L("Credenciamento"), _v(im, "credenciamento")],
        [L("ART/TRT"), _v(im, "art"), L("Sistema"), {"t": sistema, "size": 8}],
        [L(rot_area), area_txt, L("Perímetro"), perim_txt],
    ], w, size=9)

    partes = dados.get("partes") or [dados]
    if len(partes) == 1:
        doc.paragrafo(m.texto_descricao(dados), align="both", entre=1.4, antes=6, depois=8)
    else:
        doc.paragrafo(f"O imóvel é formado por {len(partes)} partes, descritas a seguir.",
                      align="both", entre=1.4, antes=6, depois=6)
        for k, pt in enumerate(partes, 1):
            doc.paragrafo(f"PARTE {k} – {rot_area}: {g.num(pt['area_ha'], 4)} ha – Perímetro: "
                          f"{g.num(pt['perimetro'], 2)} m", b=True, antes=6, depois=4)
            doc.paragrafo(m.texto_descricao(dict(pt, modo=modo)), align="both", entre=1.4, depois=8)
    doc.paragrafo(m.texto_fechamento(dados), align="both", entre=1.4, depois=18)
    if local_data:
        mun = m.valor(im, "municipio", "")
        data = m.valor(im, "data", "")
        local = mun.split("/")[0].split("-")[0].strip() if mun else "________________________"
        doc.paragrafo(f"{local}, {data or '____ de ____________________ de ________'}.",
                      align="right", depois=28)
    doc.paragrafo("_____________________________________________", align="center", depois=0)
    doc.paragrafo(m.valor(im, "rt"), align="center", b=True, depois=0)
    form = " – ".join(x for x in (m.valor(im, "formacao", ""), m.valor(im, "conselho", "")) if x)
    if form:
        doc.paragrafo(form, align="center", size=9, depois=0)
    doc.paragrafo(f"Código de credenciamento INCRA: {m.valor(im, 'credenciamento', m.BRANCO_CURTO)}",
                  align="center", size=9, depois=0)
    doc.paragrafo(f"Documento de RT (ART/TRT): {m.valor(im, 'art', m.BRANCO_CURTO)}",
                  align="center", size=9, depois=0)

    # ------------------------------------------------------------ tabela
    doc.paragrafo("TABELA DE COORDENADAS, AZIMUTES E DISTÂNCIAS", align="center", b=True,
                  size=12, depois=8, quebra_antes=True)
    if modo == "sigef":
        cab = ["Vértice", "Longitude", "Latitude", "Alt. (m)", "Azimute", "Dist. (m)", "Confrontante"]
        larg = [2.3, 2.6, 2.6, 1.5, 1.9, 1.7, 4.4]
    else:
        cab = ["Vértice", "E (m)", "N (m)", "Alt. (m)", "Azimute", "Dist. (m)", "Confrontante"]
        larg = [2.3, 2.6, 2.6, 1.5, 1.9, 1.7, 4.4]
    linhas = [[{"t": c, "b": True, "shade": CINZA, "align": "center"} for c in cab]]
    for k, pt in enumerate(partes, 1):
        if len(partes) > 1:
            linhas.append([{"t": f"PARTE {k} – {g.num(pt['area_ha'], 4)} ha – {g.num(pt['perimetro'], 2)} m",
                            "span": 7, "b": True, "shade": "F2F2F2"}])
        _linhas_tabela(linhas, pt["segmentos"], modo)
    linhas.append([{"t": f"{rot_area}{' total' if len(partes) > 1 else ''}: {area_txt}    "
                         f"Perímetro{' total' if len(partes) > 1 else ''}: {perim_txt}", "span": 7,
                    "b": True, "align": "center", "shade": CINZA}])
    doc.tabela(linhas, larg, size=7.5, repetir_cabecalho=True)

    # ------------------------------------------------------------ planta (A4, layout SIGEF)
    info = info_planta(dados, formato)
    fmt = info["formato"]
    img_png, escala = planta.png(dados, info, lg["img"] if lg else None, formato=fmt)
    # o Word aceita no máximo ~55,8 cm: A2, A1 e A0 entram reduzidos numa página A3
    fmt_word = fmt if fmt in ("A4", "A3") else "A3"
    pw, ph = planta.FORMATOS[fmt_word]
    doc.nova_secao(orient="portrait", margem=1.0, tamanho=(pw, ph))
    cw, chh = planta.area_util(fmt)
    larg_img = min(pw - 2.2, (ph - 2.6) * cw / chh)
    doc.imagem(img_png, larg_img, larg_img * chh / cw, align="center")
    if fmt != fmt_word:
        doc.paragrafo(f"Planta em formato {fmt} reduzida para caber no Word; a escala indicada vale para o PDF "
                      f"em {fmt}.", align="center", size=7, i=True, depois=0)
    doc.salvar(caminho)
    return escala


def _linhas_tabela(linhas, segmentos, modo):
    for s in segmentos:
        v = s["de"]
        if modo == "sigef":
            c1, c2 = g.dms(v["lon"]), g.dms(v["lat"])
        else:
            c1, c2 = g.num(v["e"], 2), g.num(v["n"], 2)
        h = g.num(v["h"], 2) if v.get("h") is not None else ""
        linhas.append([{"t": (v.get("codigo") or ""), "align": "center"},
                       {"t": c1, "align": "center"}, {"t": c2, "align": "center"},
                       {"t": h, "align": "center"},
                       {"t": g.azimute_txt(s["az"]), "align": "center"},
                       {"t": g.num(s["dist"], 2), "align": "center"},
                       s["conf"] or ""])


def gerar_pdf_planta(dados, caminho, logo=None, formato="auto"):
    lg = carregar_logo(logo) if isinstance(logo, str) else logo
    info = info_planta(dados, formato)
    return planta.pdf(dados, info, caminho, lg["img"] if lg else None, formato=info["formato"])
