# -*- coding: utf-8 -*-
"""Lê as camadas do QGIS e monta os dados de cada lote para o memorial/planta."""
import math
import re

from qgis.core import (QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsProject,
                       QgsGeometry, QgsPointXY, QgsSpatialIndex, QgsRectangle)

from .core import geodesia as g
from ...traducao import tr

CRS_GEO = "EPSG:4674"  # SIRGAS 2000 geográficas

CANDIDATOS_IMOVEL = {
    "denominacao": ["denominacao", "denominação", "nome_area", "nome_imovel", "nome_imov", "imovel", "imóvel",
                    "denom", "nome_parcela", "nome_parc"],
    "proprietario": ["proprietario", "proprietário", "proprietar", "nome", "detentor", "titular", "nome_prop",
                     "requerente", "beneficiario", "beneficiário", "beneficiar", "nome_benef", "ocupante"],
    "cpf_cnpj": ["cpf_cnpj", "cpf", "cnpj", "cpfcnpj", "documento", "doc_prop"],
    "matricula": ["matricula", "matrícula", "registro_m", "num_matric", "matric", "mat"],
    "cns": ["cns", "cartorio", "cartório", "cod_cartorio", "cod_cartor", "cri"],
    "sncr": ["sncr", "codigo_imo", "codigo_incra", "cod_incra", "cod_imovel", "codigo_imovel", "cod_sncr",
             "ccir"],
    "municipio": ["municipio", "município", "nome_munic", "nm_mun", "cidade", "mun"],
    "uf": ["uf", "sigla_uf", "estado"],
    "comarca": ["comarca"],
    "natureza": ["natureza", "natureza_area", "natureza_a", "nat_area"],
    "rt": ["rt", "resp_tec", "resp_tecnico", "responsavel", "nome_rt"],
    "formacao": ["formacao", "formação"],
    "conselho": ["conselho", "reg_prof", "crea", "cft", "registro_prof"],
    "credenciamento": ["credenciamento", "cod_credenciado", "credenciado", "cod_cred", "codigo_cre"],
    "art": ["art", "trt", "art_trt"],
    "data": ["data", "data_med", "data_levantamento", "data_lev"],
}


def _vazio(v):
    if v is None:
        return True
    try:
        if v.isNull():
            return True
    except AttributeError:
        pass
    s = str(v).strip()
    return s == "" or s.upper() in ("NULL", "NONE")


def _txt(v):
    if _vazio(v):
        return ""
    nome_tipo = type(v).__name__
    if nome_tipo in ("QDate", "QDateTime"):
        d = v.date() if nome_tipo == "QDateTime" else v
        return d.toString("dd/MM/yyyy")
    if hasattr(v, "strftime"):  # datetime/date do Python
        return v.strftime("%d/%m/%Y")
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def colunas_imovel(fields, chave):
    """Colunas candidatas da camada para um dado do imóvel, na ordem de preferência."""
    nomes = [f.name() for f in fields]
    baixo = {n.lower(): n for n in nomes}
    achadas = []
    for c in CANDIDATOS_IMOVEL.get(chave, []):
        if c.lower() in baixo and baixo[c.lower()] not in achadas:
            achadas.append(baixo[c.lower()])
    # nomes cortados (shapefile, 10 caracteres) ou com sufixo: começa com o candidato
    for c in CANDIDATOS_IMOVEL.get(chave, []):
        if len(c) < 5:
            continue
        for n in nomes:
            if n.lower().startswith(c.lower()[:10]) and n not in achadas:
                achadas.append(n)
    return achadas


NATUREZA_GEORURAL = {"1": "Assentamento", "2": "Assentamento Parcela", "3": "Estrada", "4": "Ferrovia",
                     "5": "Floresta Pública", "6": "Gleba Pública", "7": "Particular", "8": "Perímetro Urbano",
                     "9": "Terra Indígena", "10": "Terreno de Marinha", "11": "Terreno Marginal",
                     "12": "Território Quilombola", "13": "Unidade de Conservação"}


def mapa_valores(camada, coluna):
    """Lista de valores (ValueMap) da coluna no QGIS: {valor: rótulo}."""
    if camada is None:
        return {}
    try:
        idx = camada.fields().indexOf(coluna)
        if idx < 0:
            return {}
        cfg = camada.editorWidgetSetup(idx)
        if cfg.type() != "ValueMap":
            return {}
        m = cfg.config().get("map")
        out = {}
        itens = m if isinstance(m, list) else [m] if isinstance(m, dict) else []
        for d in itens:
            for rot, val in d.items():
                if not str(rot).startswith("{2839923C"):  # valor nulo do QGIS
                    out[str(val)] = str(rot)
        return out
    except Exception:
        return {}


def rotulo(camada, coluna, valor):
    t = _txt(valor)
    if not t:
        return ""
    return mapa_valores(camada, coluna).get(t, t)


def valor_imovel(feat, chave, camada=None):
    for col in colunas_imovel(feat.fields(), chave):
        v = feat[col]
        if not _vazio(v):
            t = rotulo(camada, col, v)
            if chave == "natureza" and t.isdigit():
                t = NATUREZA_GEORURAL.get(t, t)
            if chave in ("municipio", "uf") and t.replace(".", "").isdigit():
                continue  # código IBGE, não o nome
            return t, col
    return "", None


def nome_lote(valor):
    """'12' -> 'Lote 12'; nomes ('Sítio Boa Vista', 'PA União - Lote 097') ficam como estão."""
    s = _txt(valor)
    if not s:
        return ""
    if re.match(r"^\s*\d+\s*[A-Za-z]?\s*$", s):
        return f"Lote {s}"
    return s


def _z_do_ponto(geom):
    try:
        ab = geom.constGet()
        if geom.isMultipart():
            ab = ab.geometryN(0)
        if ab.is3D():
            z = ab.z()
            if z is not None and not math.isnan(z):
                return float(z)
    except Exception:
        pass
    return None


class _Cache:
    """Camadas transformadas para um sistema UTM, com índices espaciais."""

    def __init__(self, epsg, cfg):
        self.epsg = epsg
        ctx = QgsProject.instance().transformContext()
        utm = QgsCoordinateReferenceSystem(f"EPSG:{epsg}")
        self.to_geo = QgsCoordinateTransform(utm, QgsCoordinateReferenceSystem(CRS_GEO), ctx)

        def transformar(lyr):
            return QgsCoordinateTransform(lyr.crs(), utm, ctx)

        # vértices
        self.v_idx, self.v_dados = QgsSpatialIndex(), {}
        lv = cfg["lyr_vert"]
        t = transformar(lv)
        for f in lv.getFeatures():
            gm = f.geometry()
            if gm is None or gm.isEmpty():
                continue
            z = None
            if cfg["campo_alt"]:
                try:
                    z = float(str(f[cfg["campo_alt"]]).replace(",", ".")) if not _vazio(f[cfg["campo_alt"]]) else None
                except (ValueError, TypeError):
                    z = None
            if z is None:
                z = _z_do_ponto(gm)
            g2 = QgsGeometry(gm)
            g2.transform(t)
            pt = g2.asPoint() if not g2.isMultipart() else g2.asMultiPoint()[0]
            tv = rotulo(lv, cfg["campo_tipo_vert"], f[cfg["campo_tipo_vert"]]) if cfg.get("campo_tipo_vert") else ""
            self.v_dados[f.id()] = (QgsPointXY(pt), _txt(f[cfg["campo_cod"]]), z, tv)
            self.v_idx.addFeature(f.id(), QgsRectangle(pt.x(), pt.y(), pt.x(), pt.y()))

        # limites
        self.l_idx, self.l_dados = QgsSpatialIndex(), {}
        ll = cfg.get("lyr_lim")
        if ll is not None:
            t = transformar(ll)
            for f in ll.getFeatures():
                gm = f.geometry()
                if gm is None or gm.isEmpty():
                    continue
                g2 = QgsGeometry(gm)
                g2.transform(t)
                dono = _txt(f[cfg["campo_dono_lim"]]).strip().lower() if cfg.get("campo_dono_lim") else ""
                self.l_dados[f.id()] = (g2, _txt(f[cfg["campo_conf"]]) if cfg["campo_conf"] else "",
                                        _txt(f[cfg["campo_tipo_lim"]]) if cfg.get("campo_tipo_lim") else "",
                                        dono)
                # (código bruto, ex. LA3: a planta usa a tabela de códigos do SIGEF)
                self.l_idx.addFeature(f.id(), g2.boundingBox())
        # lotes que têm linhas próprias na camada de limites (se o deste lote não estiver aqui,
        # a coluna não serve para ligar linhas a lotes e é ignorada)
        self.donos = {d[3] for d in self.l_dados.values() if d[3]}

        # parcelas (para vizinhos)
        self.p_idx, self.p_dados = QgsSpatialIndex(), {}
        lp = cfg["lyr_parc"]
        t = transformar(lp)
        for f in lp.getFeatures():
            gm = f.geometry()
            if gm is None or gm.isEmpty():
                continue
            g2 = QgsGeometry(gm)
            g2.transform(t)
            self.p_dados[f.id()] = (g2, _txt(f[cfg["campo_lote"]]))
            self.p_idx.addFeature(f.id(), g2.boundingBox())

    # ------------------------------------------------------------------
    def vertice(self, pt, tol):
        ids = self.v_idx.intersects(QgsRectangle(pt.x() - tol, pt.y() - tol, pt.x() + tol, pt.y() + tol))
        melhor, dmin = None, tol
        for i in ids:
            p, cod, z, tv = self.v_dados[i]
            d = math.hypot(p.x() - pt.x(), p.y() - pt.y())
            if d <= dmin:
                melhor, dmin = (cod, z, tv), d
        return melhor

    def _casa(self, geom, a, b, tol):
        for t in (0.25, 0.5, 0.75):
            q = QgsGeometry.fromPointXY(QgsPointXY(a.x() + (b.x() - a.x()) * t, a.y() + (b.y() - a.y()) * t))
            if geom.distance(q) > tol:
                return False
        return True

    @staticmethod
    def _mesmo_sentido(gm, a, b):
        """A linha segue o mesmo sentido do trecho a→b? (as linhas de limite de uma parcela seguem
        a ordem dos vértices dela; a linha do vizinho, sobreposta, vai no sentido contrário)"""
        try:
            la = gm.lineLocatePoint(QgsGeometry.fromPointXY(a))
            lb = gm.lineLocatePoint(QgsGeometry.fromPointXY(b))
            if la < 0 or lb < 0:
                return None
            return lb > la
        except Exception:
            return None

    def confrontante(self, a, b, tol, ignorar=(), dono=""):
        """(confrontante, tipo) do trecho a→b. Com várias linhas sobrepostas no trecho, escolhe:
        1) a linha cujo campo Lote é este lote; 2) descarta linhas de outros lotes e as que têm
        este lote como confrontante; 3) prefere a que segue o sentido do polígono."""
        r = QgsRectangle(min(a.x(), b.x()) - tol, min(a.y(), b.y()) - tol,
                         max(a.x(), b.x()) + tol, max(a.y(), b.y()) + tol)
        cands = []
        for i in self.l_idx.intersects(r):
            gm, conf, tipo, dono_l = self.l_dados[i]
            if self._casa(gm, a, b, tol):
                cands.append((gm, conf, tipo, dono_l))
        if not cands:
            return "", ""
        if dono:
            meus = [c for c in cands if c[3] and c[3] == dono]
            if meus:
                c = next((c for c in meus if c[1]), meus[0])
                return c[1], c[2]
            # linhas com dono conhecido e diferente pertencem a outro lote
            cands = [c for c in cands if not c[3]]
            if not cands:
                return "", ""
        validos = [c for c in cands if not (c[1] and c[1].strip().lower() in ignorar)]
        if validos:
            validos.sort(key=lambda c: (0 if self._mesmo_sentido(c[0], a, b) else 1, 0 if c[1] else 1))
            c = validos[0]
            return c[1], c[2]
        return "", cands[0][2]

    def vizinho_no_segmento(self, a, b, tol, fid_atual):
        r = QgsRectangle(min(a.x(), b.x()) - tol, min(a.y(), b.y()) - tol,
                         max(a.x(), b.x()) + tol, max(a.y(), b.y()) + tol)
        for i in self.p_idx.intersects(r):
            if i == fid_atual:
                continue
            gm, nome = self.p_dados[i]
            borda = QgsGeometry(gm.constGet().boundary())
            if self._casa(borda, a, b, tol):
                return nome_lote(nome)
        return ""

    def vizinhos_planta(self, geom, fid_atual):
        bb = geom.boundingBox()
        bb.grow(max(bb.width(), bb.height()) * 0.9)
        out = []
        for i in self.p_idx.intersects(bb):
            if i == fid_atual:
                continue
            gm, nome = self.p_dados[i]
            out.append({"nome": nome_lote(nome), "aneis": _aneis_externos(gm)})
        return out


def _aneis_externos(geom):
    aneis = []
    if geom.isMultipart():
        for parte in geom.asMultiPolygon():
            if parte:
                aneis.append([(p.x(), p.y()) for p in parte[0]])
    else:
        pol = geom.asPolygon()
        if pol:
            aneis.append([(p.x(), p.y()) for p in pol[0]])
    return aneis


def extrair(cfg, avisos):
    """cfg: lyr_parc, campo_lote, lyr_vert, campo_cod, campo_alt, lyr_lim, campo_conf,
    selecionados(bool), tol(float), rt, credenciamento, art. Retorna lista de lotes."""
    lp = cfg["lyr_parc"]
    feats = list(lp.getSelectedFeatures()) if cfg["selecionados"] else list(lp.getFeatures())
    if not feats:
        avisos.append(tr("Nenhum lote para processar (verifique a seleção)."))
        return []

    ctx = QgsProject.instance().transformContext()
    para_geo = QgsCoordinateTransform(lp.crs(), QgsCoordinateReferenceSystem(CRS_GEO), ctx)
    caches = {}
    lotes = []
    tol = cfg["tol"]

    for f in feats:
        gm = f.geometry()
        rot = _txt(f[cfg["campo_lote"]]) or f"fid {f.id()}"
        if gm is None or gm.isEmpty():
            avisos.append(tr("{}: geometria vazia, ignorado.").format(rot))
            continue
        c = QgsGeometry(gm.centroid())
        c.transform(para_geo)
        cp = c.asPoint()
        epsg = g.epsg_sirgas_utm(cp.x(), cp.y())
        if epsg not in caches:
            caches[epsg] = _Cache(epsg, cfg)
        ca = caches[epsg]

        gu = QgsGeometry(gm)
        gu.transform(QgsCoordinateTransform(lp.crs(), QgsCoordinateReferenceSystem(f"EPSG:{epsg}"), ctx))
        if gu.isMultipart():
            poligonos = [pp for pp in gu.asMultiPolygon() if pp]
        else:
            poligonos = [gu.asPolygon()]
        # maior parte primeiro
        poligonos.sort(key=lambda pp: -QgsGeometry.fromPolygonXY(pp).area())
        if len(poligonos) > 1:
            avisos.append(tr("{}: polígono com {} partes; cada parte é descrita separadamente.").format(
                rot, len(poligonos)))

        partes, total_sem_cod, total_sem_conf, total_viz, sem_alt = [], 0, 0, 0, True
        # nomes que identificam este lote (qualquer coluna): uma linha de limite com um deles como
        # confrontante é a linha do vizinho, não deste lote
        proprios = {x.strip().lower() for x in (rot, nome_lote(rot)) if x}
        # valor que liga as linhas de limite a este lote (ex.: coluna Lote do GeoRural)
        dono_lote = ""
        if cfg.get("campo_dono_lim"):
            idx_d = f.fields().indexOf(cfg["campo_dono_parc"]) if cfg.get("campo_dono_parc") else -1
            dono_lote = (_txt(f[idx_d]) if idx_d >= 0 else rot).strip().lower()
        for valor in f.attributes():
            t_ = _txt(valor)
            if t_ and not t_.replace(".", "").replace(",", "").isdigit():
                proprios.add(t_.lower())
        for parte in poligonos:
            if len(parte) > 1:
                avisos.append(tr("{}: parte com {} buraco(s); descrito só o perímetro externo.").format(
                    rot, len(parte) - 1))
            anel = list(parte[0])
            if len(anel) > 1 and anel[0] == anel[-1]:
                anel = anel[:-1]
            limpo = []
            for p in anel:
                if not limpo or math.hypot(p.x() - limpo[-1].x(), p.y() - limpo[-1].y()) > 0.001:
                    limpo.append(p)
            anel = limpo
            if len(anel) < 3:
                avisos.append(tr("{}: parte com menos de 3 vértices ignorada.").format(rot))
                continue
            vertices = []
            for p in anel:
                achado = ca.vertice(p, tol)
                cod, z, tv = achado if achado else ("", None, "")
                if not cod:
                    total_sem_cod += 1
                if z is not None:
                    sem_alt = False
                pg = ca.to_geo.transform(p)
                vertices.append({"codigo": cod, "tipo": tv, "e": p.x(), "n": p.y(), "lat": pg.y(),
                                 "lon": pg.x(), "h": z})
            confs, tipos = {}, {}
            n = len(anel)
            for i in range(n):
                j = (i + 1) % n
                a, b = anel[i], anel[j]
                nome, tipo = ca.confrontante(a, b, tol, proprios,
                                             dono_lote if dono_lote in ca.donos else "")
                tipos[tuple(sorted((i, j)))] = tipo
                if not nome:
                    nome = ca.vizinho_no_segmento(a, b, tol, f.id())
                    if nome:
                        total_viz += 1
                if not nome:
                    total_sem_conf += 1
                confs[tuple(sorted((i, j)))] = nome
            partes.append({"vertices": vertices, "confrontantes": confs, "tipos_limite": tipos})
        if not partes:
            avisos.append(tr("{}: nenhuma parte válida, ignorado.").format(rot))
            continue
        if total_sem_cod:
            avisos.append(tr("{}: {} vértice(s) do polígono sem ponto correspondente na camada de "
                             "vértices (tolerância {} m); o código fica em branco.").format(rot, total_sem_cod, tol))
        if sem_alt:
            avisos.append(tr("{}: sem altitude nos vértices; a altitude fica em branco.").format(rot))
        if total_viz:
            avisos.append(tr("{}: {} trecho(s) sem confrontante na camada de limites; usado o lote vizinho.").format(
                rot, total_viz))
        if total_sem_conf:
            avisos.append(tr("{}: {} trecho(s) sem confrontante; ficam em branco para preencher.").format(
                rot, total_sem_conf))

        imovel = {k: valor_imovel(f, k, lp)[0] for k in CANDIDATOS_IMOVEL}
        mun, uf = imovel.pop("municipio"), imovel.pop("uf")
        imovel["municipio"] = f"{mun}/{uf}" if mun and uf and "/" not in mun else (mun or "")
        # a camada tem prioridade; o digitado na janela só preenche o que está vazio
        for k, v in (cfg.get("manual") or {}).items():
            if v and not imovel.get(k):
                imovel[k] = v

        lotes.append({
            "lote": rot, "imovel": imovel, "partes": partes,
            "vizinhos": ca.vizinhos_planta(gu, f.id()), "zona": g.zona_utm(cp.x()), "epsg": epsg,
        })
    return lotes
