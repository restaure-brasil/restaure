# -*- coding: utf-8 -*-
"""Memorial descritivo em texto corrido (A4 retrato) a partir dos dados lidos do PDF do SIGEF."""
import re

from . import geodesia as g
from .docx_writer import Docx
from .documento import carregar_logo, _tam_logo
from .memorial import grupos_confrontacao, BRANCO, BRANCO_CURTO

CINZA = "E7E6E6"


def _v(im, k):
    return (im.get(k) or "").strip()


def _alt(v):
    if v.get("h") is not None:
        return g.num(v["h"], 2)
    return v.get("alt_txt") or BRANCO_CURTO


def _dist(s):
    if s.get("dist") is not None:
        return g.num(s["dist"], 2)
    return s.get("dist_txt") or BRANCO_CURTO


def _nb(t):
    return (t or "").replace("-", "\u2011")


def _coord(v):
    return (f"(Longitude: {_nb(v['lon_txt'])}, Latitude: {_nb(v['lat_txt'])} e Altitude: {_alt(v)} m)")


def texto_descricao(d):
    ordem = d["vertices"]
    partes = [f"Inicia-se a descrição deste perímetro no vértice {_nb(ordem[0]['codigo'])}, "
              f"de coordenadas {_coord(ordem[0])}"]
    for gr in grupos_confrontacao(d["segmentos"]):
        conf = gr["conf"] or BRANCO
        itens = []
        for s in gr["segs"]:
            fim = s["para"]
            if fim is ordem[0]:
                itens.append(f"{s['az_txt']} e {_dist(s)} m até o vértice {_nb(fim['codigo'])}, "
                             "ponto inicial da descrição deste perímetro")
            else:
                itens.append(f"{s['az_txt']} e {_dist(s)} m até o vértice {_nb(fim['codigo'])}, "
                             f"de coordenadas {_coord(fim)}")
        rot = "com o seguinte azimute e distância" if len(itens) == 1 else \
            "com os seguintes azimutes e distâncias"
        partes.append(f"deste, segue confrontando com {conf}, {rot}: " + "; ".join(itens))
    return "; ".join(partes) + "."


def texto_fechamento(d):
    im = d["imovel"]
    sist = _v(im, "sistema") or "SIRGAS 2000"
    coord = (_v(im, "coordenadas") or "latitude, longitude e altitude geodésicas").lower()
    az = (_v(im, "azimutes") or "azimutes geodésicos").lower()
    t = ("Todas as coordenadas aqui descritas estão georreferenciadas ao Sistema Geodésico Brasileiro, "
         f"referenciadas ao datum {sist}, e encontram-se representadas em {coord}. "
         f"Os azimutes são {az.replace('azimutes ', '')}. "
         "A área e o perímetro foram calculados no Sistema Geodésico Local (SGL).")
    if _v(im, "codigo_sigef"):
        t += f" Dados conforme a parcela {_v(im, 'codigo_sigef')} no SIGEF."
    return t


def gerar(d, caminho, logo=None, data="", tabela=True):
    im = d["imovel"]
    doc = Docx(fonte="Arial", tamanho=11)
    lg = carregar_logo(logo) if isinstance(logo, str) else logo
    if lg:
        lw, lh = _tam_logo(lg["prop"], 1.3, 6.0)
        doc.imagem(lg["png"], lw, lh, align="center", depois=6)
    doc.paragrafo("MEMORIAL DESCRITIVO", align="center", b=True, size=14, depois=10)

    if tabela:
        def L(t):
            return {"t": t, "b": True, "shade": CINZA}
        w = [3.6, 4.9, 3.6, 4.9]
        linhas = [
            [L("Imóvel"), {"t": _v(im, "denominacao"), "span": 3}],
            [L("Proprietário(a)"), {"t": _v(im, "proprietario"), "span": 3}],
            [L("CPF/CNPJ"), _v(im, "cpf_cnpj"), L("Natureza da área"), _v(im, "natureza")],
            [L("Matrícula"), _v(im, "matricula"), L("Cartório (CNS)"), _v(im, "cns")],
            [L("Código INCRA/SNCR"), _v(im, "sncr"), L("Município/UF"), _v(im, "municipio")],
            [L("Resp. técnico"), _v(im, "rt"), L("Formação"), _v(im, "formacao")],
            [L("Credenciamento"), _v(im, "credenciamento"), L("Conselho"), _v(im, "conselho")],
            [L("Documento de RT"), _v(im, "art"), L("Sistema geodésico"), _v(im, "sistema") or "SIRGAS 2000"],
            [L("Área (SGL)"), _v(im, "area"), L("Perímetro"), _v(im, "perimetro")],
        ]
        if _v(im, "codigo_sigef"):
            linhas.append([L("Parcela SIGEF"), {"t": _v(im, "codigo_sigef"), "span": 3, "size": 8}])
        doc.tabela(linhas, w, size=9)

    doc.paragrafo(texto_descricao(d), align="both", entre=1.4, antes=6, depois=8)
    doc.paragrafo(texto_fechamento(d), align="both", entre=1.4, depois=18)

    mun = _v(im, "municipio")
    local = re.split(r"\s*[-/]\s*[A-Z]{2}\s*$", mun)[0] if mun else "________________________"
    doc.paragrafo(f"{local}, {data or '____ de ____________________ de ________'}.", align="right", depois=28)
    doc.paragrafo("_____________________________________________", align="center", depois=0)
    doc.paragrafo(_v(im, "rt") or "Responsável técnico(a)", align="center", b=True, depois=0)
    form = " – ".join(x for x in (_v(im, "formacao"), _v(im, "conselho")) if x)
    if form:
        doc.paragrafo(form, align="center", size=9, depois=0)
    doc.paragrafo(f"Código de credenciamento INCRA: {_v(im, 'credenciamento') or BRANCO_CURTO}",
                  align="center", size=9, depois=0)
    doc.paragrafo(f"Documento de RT: {_v(im, 'art') or BRANCO_CURTO}", align="center", size=9, depois=0)
    doc.salvar(caminho)
