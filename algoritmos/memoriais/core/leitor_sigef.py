# -*- coding: utf-8 -*-
"""Lê o PDF do memorial descritivo gerado pelo SIGEF (cabeçalho + tabela
"Descrição da parcela") usando a posição de cada texto na página.
"""
import os
import re
import sys

from ... import PASTA_PLUGIN  # noqa: E402
from ....traducao import tr  # noqa: E402

_EXT = os.path.join(PASTA_PLUGIN, "ext_libs")
if _EXT not in sys.path:
    sys.path.append(_EXT)

from pypdf import PdfReader  # noqa: E402  (vem em ext_libs/)

RE_COD = re.compile(r"^[A-Z0-9]{2,6}-[MPVO]-\d+[A-Z]?$")
RE_DMS = re.compile(r"^-?\d{1,3}°\d{1,2}'\d{1,2}(?:[,.]\d+)?\"$")
RE_AZ = re.compile(r"^\d{1,3}°\d{1,2}'(?:\d{1,2}(?:[,.]\d+)?\")?$")
RE_NUM = re.compile(r"^-?[\d.]*\d(?:,\d+)?$")

ROTULOS = [  # (início do rótulo, chave)
    ("denominação", "denominacao"), ("denominacao", "denominacao"),
    ("natureza da área", "natureza"), ("natureza da area", "natureza"),
    ("proprietário", "proprietario"), ("proprietario", "proprietario"), ("detentor", "proprietario"),
    ("cpf/cnpj", "cpf_cnpj"), ("cnpj", "cpf_cnpj"), ("cpf", "cpf_cnpj"),
    ("matrícula", "matricula"), ("matricula", "matricula"),
    ("código incra", "sncr"), ("codigo incra", "sncr"), ("código do imóvel", "sncr"),
    ("cartório", "cns"), ("cartorio", "cns"), ("cns", "cns"),
    ("município", "municipio"), ("municipio", "municipio"), ("comarca", "comarca"),
    ("responsável técnico", "rt"), ("responsavel tecnico", "rt"),
    ("formação", "formacao"), ("formacao", "formacao"),
    ("código de credenciamento", "credenciamento"), ("codigo de credenciamento", "credenciamento"),
    ("cód. credenciado", "credenciamento"),
    ("conselho profissional", "conselho"),
    ("sistema geodésico", "sistema"), ("sistema geodesico", "sistema"),
    ("documento de rt", "art"),
    ("área", "area"), ("area", "area"),
    ("coordenadas", "coordenadas"),
    ("perímetro", "perimetro"), ("perimetro", "perimetro"),
    ("azimutes", "azimutes"),
    ("código", "codigo_sigef"),
    ("data validação", "data_validacao"), ("data da geração", "data_geracao"),
]

LIXO = ("este imóvel não pode", "parcela sem título", "este memorial descritivo foi gerado",
        "página ", "a autenticidade deste", "não certificada", "parcela validada", "certificada")


def _itens(page):
    itens = []

    def vis(t, cm, tm, fd, fs):
        t = (t or "").strip()
        if not t.strip():
            return
        x = cm[0] * tm[4] + cm[2] * tm[5] + cm[4]
        y = cm[1] * tm[4] + cm[3] * tm[5] + cm[5]
        # tamanho real da letra (o PDF pode escalar a fonte pela matriz)
        fs = (fs or 0) * (tm[0] ** 2 + tm[1] ** 2) ** 0.5 * (cm[0] ** 2 + cm[1] ** 2) ** 0.5
        for parte in t.split("\n"):
            parte = re.sub(r"[ \t\u00a0]+", " ", parte).strip()
            if parte:
                itens.append({"x": x, "y": y, "t": parte, "fs": fs or 0})

    page.extract_text(visitor_text=vis)
    return itens


def _chave(rotulo):
    r = rotulo.lower().rstrip(":").strip()
    for ini, k in ROTULOS:
        if r.startswith(ini):
            return k
    return None


def _dms_para_graus(s):
    m = re.match(r"^(-?)(\d+)°(\d+)'([\d,.]+)\"$", s.strip())
    if not m:
        return None
    g = int(m.group(2)) + int(m.group(3)) / 60 + float(m.group(4).replace(",", ".")) / 3600
    return -g if m.group(1) else g


def _num(s):
    s = s.strip().replace(" ", "")
    if not s:
        return None
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def ler(caminho):
    """Retorna dict com 'imovel', 'vertices', 'segmentos', 'avisos'."""
    leitor = PdfReader(caminho)
    imovel, avisos, linhas = {}, [], []

    for np_, page in enumerate(leitor.pages):
        itens = [i for i in _itens(page) if not any(i["t"].lower().startswith(lx) for lx in LIXO)]

        # ---------------- cabeçalho: "Rótulo:" + valor na mesma linha, logo à direita
        rotulos = [i for i in itens if i["t"].endswith(":") and _chave(i["t"])]
        for r in rotulos:
            k = _chave(r["t"])
            cands = [i for i in itens if abs(i["y"] - r["y"]) < 2.0 and i["x"] > r["x"] + 1
                     and not (i["t"].endswith(":") and _chave(i["t"]))]
            proximos = [i for i in cands if not any(o["x"] > r["x"] and o["x"] < i["x"] and
                                                    abs(o["y"] - r["y"]) < 2.0 for o in rotulos)]
            if proximos and k not in imovel:
                v = min(proximos, key=lambda i: i["x"])["t"]
                imovel[k] = v
            elif k not in imovel:
                imovel[k] = ""
        # rótulo e valor no mesmo texto ("Denominação: Sítio X")
        for i in itens:
            if ":" in i["t"] and not i["t"].endswith(":"):
                rot, val = i["t"].split(":", 1)
                k = _chave(rot + ":")
                if k and not imovel.get(k) and len(rot) < 40:
                    imovel[k] = val.strip()

        # ---------------- tabela: linha começa com código de vértice na 1ª coluna
        # a tabela do SIGEF usa letra de 6 a 8 pt; texto grande (>= 11 pt) dentro dela é marca
        # d'água ou carimbo sobreposto e não entra em nenhuma célula
        itens = [i for i in itens if i["fs"] < 10.5]
        ancoras = sorted([i for i in itens if RE_COD.match(i["t"])], key=lambda i: (-i["y"], i["x"]))
        if not ancoras:
            continue
        x_col1 = min(a["x"] for a in ancoras)
        primeiros = [a for a in ancoras if abs(a["x"] - x_col1) < 15]
        usados = set()
        linhas_pag = []
        for a in primeiros:
            mesma = sorted([i for i in itens if abs(i["y"] - a["y"]) < 2.5], key=lambda i: i["x"])
            cel = [i for i in mesma if i["x"] >= a["x"] - 1]
            dms = [i for i in cel if RE_DMS.match(i["t"])]
            cods = [i for i in cel if RE_COD.match(i["t"])]
            azs = [i for i in cel if RE_AZ.match(i["t"]) and not RE_DMS.match(i["t"])]
            if len(dms) < 2 or len(cods) < 2 or not azs:
                continue
            lon_i, lat_i = dms[0], dms[1]
            alt_i = next((i for i in cel if RE_NUM.match(i["t"]) and lat_i["x"] < i["x"] < cods[1]["x"]), None)
            dist_i = next((i for i in cel if RE_NUM.match(i["t"]) and i["x"] > azs[0]["x"]), None)
            linha = {
                "codigo": a["t"], "lon_txt": lon_i["t"], "lat_txt": lat_i["t"],
                "alt_txt": alt_i["t"] if alt_i else "", "para": cods[1]["t"],
                "az_txt": azs[0]["t"], "dist_txt": dist_i["t"] if dist_i else "",
                "y": a["y"], "x_conf": (dist_i["x"] if dist_i else azs[0]["x"]) + 20, "conf": [],
            }
            for i in [lon_i, lat_i, alt_i, cods[1], azs[0], dist_i, a]:
                if i is not None:
                    usados.add(id(i))
            linhas_pag.append(linha)
        # confrontações (podem ocupar várias linhas): texto à direita, preso à linha mais próxima
        if linhas_pag:
            x_conf = min(ln["x_conf"] for ln in linhas_pag)
            y_min = min(ln["y"] for ln in linhas_pag) - 12
            y_max = max(ln["y"] for ln in linhas_pag) + 12
            for i in itens:
                if id(i) in usados or i["x"] < x_conf - 5 or not (y_min <= i["y"] <= y_max):
                    continue
                if i["t"].lower() in ("confrontações", "confrontacoes"):
                    continue
                alvo = min(linhas_pag, key=lambda ln: abs(ln["y"] - i["y"]))
                if abs(alvo["y"] - i["y"]) < 12:
                    alvo["conf"].append(i)
        linhas.extend(linhas_pag)

    if not linhas:
        raise ValueError(tr("não encontrei a tabela de vértices (o PDF é um memorial do SIGEF?)"))

    vertices, segmentos = [], []
    for ln in linhas:
        conf = " ".join(i["t"] for i in sorted(ln["conf"], key=lambda i: (-i["y"], i["x"])))
        conf = re.sub(r"\s+", " ", conf).strip()
        v = {"codigo": ln["codigo"], "lon_txt": ln["lon_txt"], "lat_txt": ln["lat_txt"],
             "alt_txt": ln["alt_txt"], "lon": _dms_para_graus(ln["lon_txt"]),
             "lat": _dms_para_graus(ln["lat_txt"]), "h": _num(ln["alt_txt"])}
        vertices.append(v)
        segmentos.append({"de": v, "para_cod": ln["para"], "az_txt": ln["az_txt"],
                          "dist": _num(ln["dist_txt"]), "dist_txt": ln["dist_txt"], "conf": conf})

    for k, s in enumerate(segmentos):
        prox = vertices[(k + 1) % len(vertices)]
        s["para"] = prox
        if s["para_cod"] != prox["codigo"]:
            avisos.append(tr("linha {}: o segmento vai para {}, mas a linha seguinte é "
                             "{} (confira a leitura).").format(k + 1, s["para_cod"], prox["codigo"]))
    if not any(s["conf"] for s in segmentos):
        avisos.append(tr("nenhuma confrontação lida."))
    return {"imovel": imovel, "vertices": vertices, "segmentos": segmentos, "avisos": avisos,
            "arquivo": os.path.basename(caminho)}
