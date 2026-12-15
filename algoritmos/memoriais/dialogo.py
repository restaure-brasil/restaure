# -*- coding: utf-8 -*-
import os
import re
import traceback

from qgis.PyQt.QtCore import Qt, QSettings, QUrl, QDate
from qgis.PyQt.QtGui import QDesktopServices
from qgis.PyQt.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox, QLabel,
                                 QPushButton, QRadioButton, QComboBox, QDoubleSpinBox, QLineEdit,
                                 QCheckBox, QPlainTextEdit, QProgressBar, QFileDialog, QApplication,
                                 QMessageBox, QTabWidget, QWidget)
from qgis.core import QgsProject, QgsVectorLayer, QgsFeatureRequest

from ...compat import GEOM_PONTO, GEOM_LINHA, GEOM_POLIGONO
from qgis.gui import QgsMapLayerComboBox, QgsFieldComboBox, QgsFileWidget

from . import extrator
from .versao import versao
from .core import memorial as mem
from .core import documento

CHAVE = "restaure_memorial_planta/"


def _filtro(nome):
    try:
        from qgis.core import Qgis
        return getattr(Qgis.LayerFilter, nome)
    except AttributeError:
        from qgis.core import QgsMapLayerProxyModel
        return getattr(QgsMapLayerProxyModel, nome)


def _tipo(lyr):
    """'ponto' | 'linha' | 'poligono' | None"""
    try:
        gt = lyr.geometryType()
    except Exception:
        return None
    return {GEOM_PONTO: "ponto", GEOM_LINHA: "linha", GEOM_POLIGONO: "poligono"}.get(gt)


PREF_CAMADA = {
    "poligono": ["parcela", "lote", "imovel", "imóvel", "poligono"],
    "ponto": ["vertice", "vértice", "ponto", "marco"],
    "linha": ["limite", "divisa", "confront"],
}
PREF_CAMPO = {
    "lote": ["denominacao", "denominação", "nome_area", "lote", "nome_lote", "num_lote", "lote_nome",
             "parcela", "nome"],
    "cod": ["vertice", "vértice", "codigo", "código", "cod_vertice", "cod", "nome", "id_vertice"],
    "alt": ["z", "altitude", "alt", "h", "altitude_m", "cota"],
    "conf": ["confrontante", "confrontan", "confront", "vizinho", "conf"],
    "tvert": ["tipo_verti", "tipo_vertice", "tipo_vert", "tipo"],
    "tlim": ["tipo_limit", "tipo_limite", "tipo_lim", "tipo"],
}


CAMPOS_MANUAIS = [  # chave, rótulo, salvar?
    ("denominacao", "Denominação", False),
    ("proprietario", "Proprietário(a)", False),
    ("cpf_cnpj", "CPF/CNPJ", False),
    ("matricula", "Matrícula do imóvel", False),
    ("cns", "Cartório de Registro de Imóveis (CNS)", False),
    ("sncr", "Código INCRA/SNCR", False),
    ("municipio", "Município/UF", False),
    ("natureza", "Natureza da área", False),
    ("data", "Data", False),
    ("rt", "Responsável técnico(a)", True),
    ("formacao", "Formação", True),
    ("conselho", "Conselho profissional", True),
    ("credenciamento", "Cód. credenciado(a) INCRA", True),
    ("art", "Documento de RT (ART/TRT)", True),
]


class Dialogo(QDialog):
    def __init__(self, iface, parent=None):
        super().__init__(parent)
        self.iface = iface
        self.setWindowTitle(f"Restaure – Memorial e Planta  (Restaure {versao()})")
        self.resize(640, 780)
        s = QSettings()
        lay = QVBoxLayout(self)
        abas = QTabWidget()
        lay.addWidget(abas, 1)

        # ================================================== aba 1: camadas e opções
        w1 = QWidget()
        l1 = QVBoxLayout(w1)
        gb = QGroupBox("Camadas")
        fl = QFormLayout(gb)
        bt_arq = QPushButton("Carregar camadas de um arquivo (opcional)…")
        bt_arq.setToolTip("Para quando as camadas ainda não estão no projeto: escolha um GeoPackage "
                          "(ex.: o banco do SIGEF/GeoRural) ou Shapefile e o plugin adiciona todas as "
                          "camadas dele ao projeto e já seleciona parcela, vértice e limite abaixo.")
        bt_arq.clicked.connect(self.abrir_arquivo)
        fl.addRow(bt_arq)

        def campo(vazio=False):
            c = QgsFieldComboBox()
            if vazio:
                c.setAllowEmptyFieldName(True)
            return c

        self.cb_parc = QgsMapLayerComboBox()
        self.cb_parc.setFilters(_filtro("PolygonLayer"))
        self.f_lote = campo()
        fl.addRow("Parcela / lote (polígono):", self.cb_parc)
        fl.addRow("   Coluna do lote*:", self.f_lote)

        self.cb_vert = QgsMapLayerComboBox()
        self.cb_vert.setFilters(_filtro("PointLayer"))
        self.f_cod, self.f_alt = campo(), campo(True)
        fl.addRow("Vértices / pontos:", self.cb_vert)
        fl.addRow("   Código do vértice*:", self.f_cod)
        fl.addRow("   Altitude (vazio = Z da geometria):", self.f_alt)

        self.cb_lim = QgsMapLayerComboBox()
        self.cb_lim.setFilters(_filtro("LineLayer"))
        self.cb_lim.setAllowEmptyLayer(True)
        self.f_conf = campo()
        fl.addRow("Limites (linha):", self.cb_lim)
        fl.addRow("   Confrontante*:", self.f_conf)
        l1.addWidget(gb)

        self.cb_parc.layerChanged.connect(lambda lyr: self._liga(lyr, [(self.f_lote, "lote")]))
        self.cb_vert.layerChanged.connect(lambda lyr: self._liga(
            lyr, [(self.f_cod, "cod"), (self.f_alt, "alt")]))
        self.cb_lim.layerChanged.connect(lambda lyr: self._liga(lyr, [(self.f_conf, "conf")]))

        go = QGroupBox("O que gerar")
        fo = QFormLayout(go)
        h = QHBoxLayout()
        self.rb_sel = QRadioButton("Lotes selecionados")
        self.rb_todos = QRadioButton("Todos os lotes da camada")
        self.rb_sel.setChecked(True)
        h.addWidget(self.rb_sel)
        h.addWidget(self.rb_todos)
        fo.addRow(h)
        self.cb_modo = QComboBox()
        self.cb_modo.addItem("SIGEF – geodésicas, azimute geodésico, área/distância no SGL", "sigef")
        self.cb_modo.addItem("UTM – coordenadas e cálculos no plano de projeção", "utm")
        fo.addRow("Padrão de cálculo:", self.cb_modo)
        self.cb_inicio = QComboBox()
        self.cb_inicio.addItem("Vértice mais ao norte (sentido horário)", "norte")
        self.cb_inicio.addItem("Primeiro vértice da geometria (sentido horário)", "primeiro")
        fo.addRow("Início da descrição:", self.cb_inicio)
        self.sp_tol = QDoubleSpinBox()
        self.sp_tol.setDecimals(2)
        self.sp_tol.setRange(0.01, 50)
        self.sp_tol.setSuffix(" m")
        self.sp_tol.setValue(float(s.value(CHAVE + "tol", 0.5)))
        self.sp_tol.setToolTip("Distância máxima para casar o polígono com vértices e limites.")
        fo.addRow("Tolerância:", self.sp_tol)
        self.cb_formato = QComboBox()
        self.cb_formato.addItem("Automático (pelo nº de vértices)", "auto")
        for f_ in ("A4", "A3", "A2", "A1", "A0"):
            self.cb_formato.addItem(f_, f_)
        self.cb_formato.setToolTip("Imóveis com muitos vértices precisam de folha maior para os códigos "
                                   "caberem. No Word, A2/A1/A0 entram reduzidos; o PDF sai no tamanho real.")
        fo.addRow("Formato da planta:", self.cb_formato)
        self.ck_pdf = QCheckBox("Gerar também a planta em PDF")
        self.ck_pdf.setChecked(str(s.value(CHAVE + "pdf", "true")).lower() in ("true", "1"))
        fo.addRow(self.ck_pdf)
        l1.addWidget(go)

        self.fw_logo = QgsFileWidget()
        self.fw_logo.setFilter("Imagens (*.png *.jpg *.jpeg *.bmp *.gif *.svg)")
        self.fw_logo.setFilePath(s.value(CHAVE + "logo", ""))
        self.fw_logo.setToolTip("Opcional. Sai no cabeçalho da planta e no topo do memorial.")
        self.fw_saida = QgsFileWidget()
        try:
            modo_pasta = QgsFileWidget.StorageMode.GetDirectory
        except AttributeError:
            modo_pasta = getattr(QgsFileWidget, "GetDirectory")
        self.fw_saida.setStorageMode(modo_pasta)
        self.fw_saida.setFilePath(s.value(CHAVE + "pasta", os.path.expanduser("~")))
        fs = QFormLayout()
        fs.addRow("Logo (opcional):", self.fw_logo)
        fs.addRow("Pasta de saída:", self.fw_saida)
        l1.addLayout(fs)
        l1.addStretch(1)
        abas.addTab(w1, "Camadas e opções")

        # ================================================== aba 2: imóvel e RT
        w2 = QWidget()
        l2 = QVBoxLayout(w2)
        aviso = QLabel("Campos cinza já vêm da camada de parcelas (lotes selecionados) e não precisam ser "
                       "preenchidos. Preencha só os campos brancos, se quiser; o que ficar vazio sai em branco "
                       "no Word. Os dados do responsável técnico ficam salvos para a próxima vez.")
        aviso.setWordWrap(True)
        l2.addWidget(aviso)
        gi = QGroupBox("Imóvel")
        fi = QFormLayout(gi)
        gr = QGroupBox("Responsável técnico")
        fr = QFormLayout(gr)
        self.manuais = {}
        self._digitado = {}
        self._camada_sel = None
        for chave, rot, salvar in CAMPOS_MANUAIS:
            if chave == "natureza":
                ed = QComboBox()
                ed.setEditable(True)
                ed.addItems(["", "Assentamento", "Assentamento Parcela", "Estrada", "Ferrovia",
                             "Floresta Pública", "Gleba Pública", "Particular", "Perímetro Urbano",
                             "Terra Indígena", "Terreno de Marinha", "Terreno Marginal",
                             "Território Quilombola", "Unidade de Conservação"])
                ed.setCurrentText("")
            else:
                ed = QLineEdit(s.value(CHAVE + "m_" + chave, "") if salvar else "")
            if chave == "data":
                ed.setText(QDate.currentDate().toString("dd/MM/yyyy"))
            self.manuais[chave] = (ed, salvar)
            self._digitado[chave] = (ed.currentText() if isinstance(ed, QComboBox) else ed.text())
            if isinstance(ed, QComboBox):
                ed.editTextChanged.connect(lambda t, c=chave: self._guarda(c, t))
            else:
                ed.textEdited.connect(lambda t, c=chave: self._guarda(c, t))
            if salvar:  # dados do RT: gravados assim que digitados
                ed.textEdited.connect(lambda txt, c=chave: QSettings().setValue(CHAVE + "m_" + c, txt.strip()))
            (fr if chave in ("rt", "formacao", "conselho", "credenciamento", "art") else fi).addRow(rot + ":", ed)
        l2.addWidget(gi)
        l2.addWidget(gr)
        l2.addStretch(1)
        abas.addTab(w2, "Imóvel e responsável técnico")

        # ================================================== rodapé
        self.ck_abrir = QCheckBox("Abrir o resultado ao terminar")
        self.ck_abrir.setChecked(True)
        lay.addWidget(self.ck_abrir)
        self.barra = QProgressBar()
        self.barra.setValue(0)
        lay.addWidget(self.barra)
        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(150)
        self.log.setPlaceholderText("Avisos e resultado aparecem aqui.")
        lay.addWidget(self.log)
        hb = QHBoxLayout()
        hb.addStretch(1)
        self.bt_gerar = QPushButton("Gerar Word")
        self.bt_gerar.setDefault(True)
        self.bt_gerar.clicked.connect(self.gerar)
        bt_fechar = QPushButton("Fechar")
        bt_fechar.clicked.connect(self.close)
        hb.addWidget(self.bt_gerar)
        hb.addWidget(bt_fechar)
        lay.addLayout(hb)

        self.cb_parc.layerChanged.connect(self._liga_selecao)
        self.rb_sel.toggled.connect(lambda _: self.atualizar_campos())
        self.auto_camadas()
        self._liga_selecao(self.cb_parc.currentLayer())

    # ------------------------------------------------ campos lidos da camada
    def _guarda(self, chave, txt):
        ed, _ = self.manuais[chave]
        if ed.isEnabled():
            self._digitado[chave] = txt

    def _liga_selecao(self, lyr):
        if self._camada_sel is not None:
            try:
                self._camada_sel.selectionChanged.disconnect(self.atualizar_campos)
            except Exception:
                pass
        self._camada_sel = lyr
        if lyr is not None:
            lyr.selectionChanged.connect(self.atualizar_campos)
        self.atualizar_campos()

    def atualizar_campos(self, *args):
        """Desativa e mostra o que já vem da camada; libera só o que falta."""
        lyr = self.cb_parc.currentLayer()
        feats = []
        if lyr is not None:
            if self.rb_sel.isChecked():
                feats = list(lyr.getSelectedFeatures())[:500]
            else:
                req = QgsFeatureRequest()
                req.setLimit(500)
                feats = list(lyr.getFeatures(req))
        for chave, (ed, _) in self.manuais.items():
            valores, coluna = [], None
            for f in feats:
                v, col = extrator.valor_imovel(f, chave, lyr)
                valores.append(v)
                coluna = coluna or col
            completo = bool(feats) and all(valores)
            if completo:
                unicos = set(valores)
                txt = valores[0] if len(unicos) == 1 else f"(da camada – coluna {coluna}, varia por lote)"
                self._mostra(ed, txt, False, f"Lido da camada, coluna '{coluna}'.")
            else:
                dica = ("Vazio em parte dos lotes na coluna '%s': o que digitar vale só para eles." % coluna) \
                    if coluna and any(valores) else "Não há essa informação na camada: digite se quiser."
                self._mostra(ed, self._digitado.get(chave, ""), True, dica)

    @staticmethod
    def _mostra(ed, txt, ativo, dica):
        ed.blockSignals(True)
        if isinstance(ed, QComboBox):
            ed.setCurrentText(txt)
        else:
            ed.setText(txt)
        ed.blockSignals(False)
        ed.setEnabled(ativo)
        ed.setToolTip(dica)

    def _valor_manual(self, chave):
        ed, _ = self.manuais[chave]
        if not ed.isEnabled():
            return ""
        return (ed.currentText() if isinstance(ed, QComboBox) else ed.text()).strip()

    # ------------------------------------------------------------------ util
    @staticmethod
    def _campo_dono(lyr):
        """Coluna que diz a qual lote a feição pertence (ex.: 'Lote' do GeoRural)."""
        if lyr is None:
            return None
        baixo = {f.name().lower(): f.name() for f in lyr.fields()}
        for c in ("lote", "parcela", "id_parcela", "cod_parcela", "lote_id", "id_lote"):
            if c in baixo:
                return baixo[c]
        return None

    @staticmethod
    def _melhor_campo(lyr, chave):
        if lyr is None:
            return ""
        nomes = [f.name() for f in lyr.fields()]
        baixo = {n.lower(): n for n in nomes}
        for c in PREF_CAMPO[chave]:
            if c in baixo:
                return baixo[c]
        for c in PREF_CAMPO[chave]:
            for n in nomes:
                if c in n.lower():
                    return n
        return ""

    def _liga(self, lyr, pares):
        for combo, chave in pares:
            combo.setLayer(lyr)
            campo = self._melhor_campo(lyr, chave)
            if lyr is not None:
                salvo = QSettings().value(CHAVE + f"col_{chave}_{lyr.name()}", "")
                if salvo and salvo in [f.name() for f in lyr.fields()]:
                    campo = salvo
            combo.setField(campo)
            if not getattr(combo, "_memoria", False):
                combo._memoria = True
                combo.fieldChanged.connect(lambda nome, c=combo, k=chave: self._lembra_coluna(c, k, nome))

    @staticmethod
    def _lembra_coluna(combo, chave, nome):
        lyr = combo.layer()
        if lyr is not None and nome:
            QSettings().setValue(CHAVE + f"col_{chave}_{lyr.name()}", nome)

    def auto_camadas(self, camadas=None):
        camadas = camadas or list(QgsProject.instance().mapLayers().values())
        escolha = {}
        for tipo, prefs in PREF_CAMADA.items():
            cands = [camada for camada in camadas if isinstance(camada, QgsVectorLayer) and _tipo(camada) == tipo]
            if not cands:
                continue
            melhor = None
            for p in prefs:
                melhor = next((camada for camada in cands if p in camada.name().lower()), None)
                if melhor:
                    break
            escolha[tipo] = melhor or cands[0]
        if "poligono" in escolha:
            self.cb_parc.setLayer(escolha["poligono"])
        if "ponto" in escolha:
            self.cb_vert.setLayer(escolha["ponto"])
        if "linha" in escolha:
            self.cb_lim.setLayer(escolha["linha"])
        self._liga(self.cb_parc.currentLayer(), [(self.f_lote, "lote")])
        self._liga(self.cb_vert.currentLayer(), [(self.f_cod, "cod"), (self.f_alt, "alt")])
        self._liga(self.cb_lim.currentLayer(), [(self.f_conf, "conf")])

    def abrir_arquivo(self):
        caminho, _ = QFileDialog.getOpenFileName(
            self, "Abrir arquivo com as camadas", QSettings().value(CHAVE + "ult_arq", ""),
            "Dados vetoriais (*.gpkg *.shp *.kml *.kmz *.geojson *.sqlite);;Todos (*.*)")
        if not caminho:
            return
        QSettings().setValue(CHAVE + "ult_arq", os.path.dirname(caminho))
        nomes = []
        try:
            from osgeo import ogr
            ds = ogr.Open(caminho)
            if ds is not None:
                nomes = [ds.GetLayer(i).GetName() for i in range(ds.GetLayerCount())]
        except Exception:
            pass
        base = os.path.splitext(os.path.basename(caminho))[0]
        novas = []
        if len(nomes) > 1:
            for n in nomes:
                camada = QgsVectorLayer(f"{caminho}|layername={n}", n, "ogr")
                if camada.isValid() and _tipo(camada):
                    novas.append(camada)
        else:
            camada = QgsVectorLayer(caminho, base, "ogr")
            if camada.isValid():
                novas.append(camada)
        if not novas:
            QMessageBox.warning(self, "Memorial e Planta", "Não encontrei camadas vetoriais nesse arquivo.")
            return
        prj = QgsProject.instance()
        grupo = prj.layerTreeRoot().insertGroup(0, base)
        for camada in novas:
            prj.addMapLayer(camada, False)
            grupo.addLayer(camada)
        self.auto_camadas(novas)
        self.log.appendPlainText(f"Carregadas {len(novas)} camada(s) de {os.path.basename(caminho)}.")

    # ------------------------------------------------------------------ gerar
    def gerar(self):
        lp, lv, ll = self.cb_parc.currentLayer(), self.cb_vert.currentLayer(), self.cb_lim.currentLayer()
        erros = []
        if lp is None:
            erros.append("Escolha a camada de parcelas/lotes.")
        elif not self.f_lote.currentField():
            erros.append("A camada de parcelas precisa da coluna do lote.")
        if lv is None:
            erros.append("Escolha a camada de vértices/pontos.")
        elif not self.f_cod.currentField():
            erros.append("A camada de vértices precisa da coluna com o código do vértice.")
        if ll is not None and not self.f_conf.currentField():
            erros.append("A camada de limites precisa da coluna confrontante.")
        pasta = self.fw_saida.filePath()
        if not pasta or not os.path.isdir(pasta):
            erros.append("Escolha uma pasta de saída que exista.")
        if lp is not None and self.rb_sel.isChecked() and lp.selectedFeatureCount() == 0:
            erros.append("Nenhum lote selecionado. Selecione no mapa ou marque 'Todos os lotes da camada'.")
        if erros:
            QMessageBox.warning(self, "Memorial e Planta", "\n".join(erros))
            return
        if ll is None:
            self.log.appendPlainText("Sem camada de limites: os confrontantes vêm dos lotes vizinhos "
                                     "ou ficam em branco.")

        s = QSettings()
        s.setValue(CHAVE + "tol", self.sp_tol.value())
        s.setValue(CHAVE + "pdf", "true" if self.ck_pdf.isChecked() else "false")
        manual = {}
        for chave, (ed, salvar) in self.manuais.items():
            manual[chave] = self._valor_manual(chave)
            if salvar and ed.isEnabled():
                s.setValue(CHAVE + "m_" + chave, manual[chave])
        s.setValue(CHAVE + "pasta", pasta)
        caminho_logo = self.fw_logo.filePath().strip()
        s.setValue(CHAVE + "logo", caminho_logo)
        logo = None
        if caminho_logo:
            logo = documento.carregar_logo(caminho_logo)
            if logo is None:
                self.log.appendPlainText("⚠ Não consegui abrir a imagem do logo; gerando sem logo.")

        cfg = {"lyr_parc": lp, "campo_lote": self.f_lote.currentField(),
               "lyr_vert": lv, "campo_cod": self.f_cod.currentField(),
               "campo_alt": self.f_alt.currentField() or None,
               "lyr_lim": ll, "campo_conf": self.f_conf.currentField() if ll else None,
               "campo_tipo_vert": self._melhor_campo(lv, "tvert") or None,
               "campo_tipo_lim": (self._melhor_campo(ll, "tlim") or None) if ll else None,
               "campo_dono_lim": self._campo_dono(ll) if ll else None,
               "campo_dono_parc": self._campo_dono(lp),
               "selecionados": self.rb_sel.isChecked(), "tol": self.sp_tol.value(),
               "manual": manual}
        modo = self.cb_modo.currentData()
        inicio = self.cb_inicio.currentData()

        self.bt_gerar.setEnabled(False)
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        gerados = []
        try:
            avisos = []
            self.log.appendPlainText("Lendo camadas…")
            QApplication.processEvents()
            lotes = extrator.extrair(cfg, avisos)
            self.barra.setMaximum(max(len(lotes), 1))
            for i, lote in enumerate(lotes, 1):
                try:
                    dados = mem.preparar(lote, inicio=inicio, modo=modo)
                    nome = re.sub(r"[^\w\- ]", "_", str(lote["lote"])).strip() or f"lote_{i}"
                    destino = os.path.join(pasta, f"Memorial e Planta - {nome}.docx")
                    fmt = self.cb_formato.currentData()
                    documento.gerar_docx(dados, destino, logo=logo, formato=fmt)
                    gerados.append(destino)
                    self.log.appendPlainText(
                        f"✔ {lote['lote']}: {dados['area_ha']:.4f} ha, {len(dados['ordem'])} vértices"
                        + (", %d partes" % len(dados["partes"]) if len(dados["partes"]) > 1 else "") + " → "
                        f"{os.path.basename(destino)}")
                    if self.ck_pdf.isChecked():
                        pdf = os.path.join(pasta, f"Planta - {nome}.pdf")
                        try:
                            documento.gerar_pdf_planta(dados, pdf, logo=logo, formato=fmt)
                            self.log.appendPlainText(f"   PDF da planta → {os.path.basename(pdf)}")
                        except Exception as e:
                            avisos.append(f"{lote['lote']}: o Word foi gerado, mas o PDF da planta não – {e}")
                except PermissionError:
                    avisos.append(f"{lote['lote']}: não consegui gravar (o Word está aberto com esse arquivo?).")
                except Exception as e:
                    avisos.append(f"{lote['lote']}: erro – {e}")
                self.barra.setValue(i)
                QApplication.processEvents()
            for a in avisos:
                self.log.appendPlainText("⚠ " + a)
            self.log.appendPlainText(f"Concluído: {len(gerados)} arquivo(s) em {pasta}.")
        except Exception:
            self.log.appendPlainText("Erro:\n" + traceback.format_exc())
        finally:
            QApplication.restoreOverrideCursor()
            self.bt_gerar.setEnabled(True)

        if gerados and self.ck_abrir.isChecked():
            alvo = gerados[0] if len(gerados) == 1 else pasta
            QDesktopServices.openUrl(QUrl.fromLocalFile(alvo))
