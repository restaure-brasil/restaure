# -*- coding: utf-8 -*-
"""Monta o perímetro (ordem, azimutes, distâncias, área) e o texto do memorial.
Sem dependência do QGIS.
"""
from . import geodesia as g

BRANCO = "________________"
BRANCO_CURTO = "________"

# campos do imóvel: chave -> rótulo
CAMPOS_IMOVEL = [
    ("denominacao", "Imóvel / Denominação"),
    ("proprietario", "Proprietário(a)"),
    ("cpf_cnpj", "CPF/CNPJ"),
    ("matricula", "Matrícula"),
    ("cns", "Cartório (CNS)"),
    ("sncr", "Código INCRA/SNCR"),
    ("municipio", "Município/UF"),
    ("comarca", "Comarca"),
    ("natureza", "Natureza da área"),
    ("rt", "Responsável técnico"),
    ("credenciamento", "Código de credenciamento"),
    ("art", "ART/TRT"),
]


def valor(dic, chave, vazio=BRANCO):
    v = dic.get(chave)
    if v is None:
        return vazio
    v = str(v).strip()
    if not v or v.upper() in ("NULL", "NONE"):
        return vazio
    return v


def _preparar_parte(lote, inicio="norte", modo="sigef"):
    """Ordena no sentido horário, escolhe o vértice inicial e calcula tudo.

    lote = {
      'lote': str, 'imovel': {...},
      'vertices': [{'codigo','e','n','lat','lon','h'}...]   (anel sem repetir o 1º)
      'confrontantes': {(i, j): 'nome'}   (i<j, índices originais)
      'vizinhos': [...], 'zona': int, 'epsg': int
    }
    """
    vs = lote["vertices"]
    n = len(vs)
    idx = list(range(n))
    # horário no plano UTM: área com sinal negativa
    if g.area_shoelace([(vs[i]["e"], vs[i]["n"]) for i in idx]) > 0:
        idx.reverse()
    if inicio == "norte":
        k = max(range(n), key=lambda p: (vs[idx[p]]["n"], -vs[idx[p]]["e"]))
        idx = idx[k:] + idx[:k]

    ordem = [vs[i] for i in idx]
    hs = [v["h"] for v in ordem if v.get("h") is not None]
    h0 = sum(hs) / len(hs) if hs else 0.0
    lat0 = sum(v["lat"] for v in ordem) / n
    lon0 = sum(v["lon"] for v in ordem) / n
    loc = g.sgl([(v["lat"], v["lon"], v["h"] if v.get("h") is not None else h0) for v in ordem],
                (lat0, lon0, h0))

    segs = []
    for p in range(n):
        q = (p + 1) % n
        a, b = ordem[p], ordem[q]
        chave = tuple(sorted((idx[p], idx[q])))
        conf = lote["confrontantes"].get(chave, "")
        if modo == "sigef":
            az, _ = g.inverso(a["lat"], a["lon"], b["lat"], b["lon"])
            de, dn = loc[q][0] - loc[p][0], loc[q][1] - loc[p][1]
            dist = (de * de + dn * dn) ** 0.5
        else:
            import math
            de, dn = b["e"] - a["e"], b["n"] - a["n"]
            az = (math.degrees(math.atan2(de, dn)) + 360) % 360
            dist = (de * de + dn * dn) ** 0.5
        tipo = lote.get("tipos_limite", {}).get(chave, "")
        segs.append({"de": a, "para": b, "az": az, "dist": dist, "conf": conf, "tipo": tipo})

    if modo == "sigef":
        area = abs(g.area_shoelace([(e, nn) for e, nn, _ in loc]))
    else:
        area = abs(g.area_shoelace([(v["e"], v["n"]) for v in ordem]))
    perim = sum(s["dist"] for s in segs)

    out = dict(lote)
    out.update({"ordem": ordem, "segmentos": segs, "area_m2": area, "area_ha": area / 10000.0,
                "perimetro": perim, "modo": modo})
    return out


def preparar(lote, inicio="norte", modo="sigef"):
    """Aceita lote com uma parte (chaves 'vertices'...) ou várias ('partes': [{vertices, confrontantes,
    tipos_limite}, ...]). Devolve os dados com 'partes' preparadas e os totais."""
    partes_in = lote.get("partes") or [lote]
    partes = [_preparar_parte(pt, inicio, modo) for pt in partes_in]
    out = dict(lote)
    out.pop("partes", None)
    out.update({
        "partes": partes, "modo": modo,
        "ordem": [v for pt in partes for v in pt["ordem"]],
        "segmentos": [sg for pt in partes for sg in pt["segmentos"]],
        "area_m2": sum(pt["area_m2"] for pt in partes),
        "area_ha": sum(pt["area_ha"] for pt in partes),
        "perimetro": sum(pt["perimetro"] for pt in partes),
    })
    return out


def grupos_confrontacao(segs):
    """Agrupa segmentos consecutivos com o mesmo confrontante."""
    grupos = []
    for s in segs:
        if grupos and grupos[-1]["conf"] == s["conf"]:
            grupos[-1]["segs"].append(s)
        else:
            grupos.append({"conf": s["conf"], "segs": [s]})
    return grupos


def _nb(t):
    """hífen inquebrável (o Word não quebra linha em '-61°' nem em 'ALS-M-1')"""
    return (t or "").replace("-", "\u2011")


def codigo(v):
    c = (v.get("codigo") or "").strip()
    return _nb(c) if c else BRANCO_CURTO


def coord_txt(v, modo):
    if modo == "sigef":
        h = g.num(v["h"], 2) if v.get("h") is not None else BRANCO_CURTO
        return (f"(Longitude: {_nb(g.dms(v['lon']))}, Latitude: {_nb(g.dms(v['lat']))} "
                f"e Altitude: {h} m)")
    return f"(E {g.num(v['e'], 2)} m e N {g.num(v['n'], 2)} m)"


def texto_descricao(dados):
    """Texto corrido no padrão do memorial do SIGEF (uma parte)."""
    if "partes" in dados and len(dados["partes"]) == 1:
        dados = dict(dados["partes"][0], modo=dados["modo"])
    modo = dados["modo"]
    segs = dados["segmentos"]
    ordem = dados["ordem"]
    partes = [f"Inicia-se a descrição deste perímetro no vértice {codigo(ordem[0])}, "
              f"de coordenadas {coord_txt(ordem[0], modo)}"]
    for gr in grupos_confrontacao(segs):
        conf = gr["conf"].strip() if gr["conf"] else BRANCO
        itens = []
        for s in gr["segs"]:
            fim = s["para"]
            if fim is ordem[0]:
                itens.append(f"{g.azimute_txt(s['az'])} e {g.num(s['dist'], 2)} m até o vértice "
                             f"{codigo(fim)}, ponto inicial da descrição deste perímetro")
            else:
                itens.append(f"{g.azimute_txt(s['az'])} e {g.num(s['dist'], 2)} m até o vértice "
                             f"{codigo(fim)}, de coordenadas {coord_txt(fim, modo)}")
        rot = "com o seguinte azimute e distância" if len(itens) == 1 else \
            "com os seguintes azimutes e distâncias"
        partes.append(f"deste, segue confrontando com {conf}, {rot}: " + "; ".join(itens))
    return "; ".join(partes) + "."


def texto_fechamento(dados):
    if dados["modo"] == "sigef":
        return ("Todas as coordenadas aqui descritas estão georreferenciadas ao Sistema Geodésico "
                "Brasileiro e encontram-se representadas no Sistema de Coordenadas Geodésicas, "
                "referenciadas ao datum SIRGAS 2000. Os azimutes foram calculados pela fórmula do "
                "Problema Geodésico Inverso. Distâncias, área e perímetro foram calculados no "
                "Sistema Geodésico Local (SGL).")
    z = dados.get("zona")
    mc = g.mc_zona(z) if z else None
    mc_txt = f"{mc}°" if mc is not None else BRANCO_CURTO
    return ("Todas as coordenadas aqui descritas estão georreferenciadas ao Sistema Geodésico "
            "Brasileiro e encontram-se representadas no Sistema UTM, referenciadas ao Meridiano "
            f"Central {mc_txt} WGr, tendo como datum o SIRGAS 2000. Todos os azimutes, distâncias, "
            "área e perímetro foram calculados no plano de projeção UTM.")
