# -*- coding: utf-8 -*-
"""Memorial SIGEF: lê PDFs de memorial do SIGEF (um, vários ou ZIP) e gera o memorial em texto corrido."""
import os
import re
import shutil
import tempfile
import traceback
import zipfile

from qgis.PyQt.QtCore import Qt, QSettings, QUrl, QDate
from qgis.PyQt.QtGui import QDesktopServices
from qgis.PyQt.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox, QLabel,
                                 QPushButton, QLineEdit, QCheckBox, QPlainTextEdit, QProgressBar,
                                 QApplication, QMessageBox, QListWidget, QFileDialog)
from qgis.gui import QgsFileWidget

from .versao import versao
from ...traducao import tr

CHAVE = "restaure_memorial_planta/"


class DialogoSigef(QDialog):
    def __init__(self, iface, parent=None):
        super().__init__(parent)
        self.iface = iface
        self.setWindowTitle(tr("Restaure – Memorial SIGEF (PDF → memorial em texto)  (Restaure {})").format(
            versao()))
        self.resize(620, 620)
        s = QSettings()
        lay = QVBoxLayout(self)

        info = QLabel(tr("Escolha o(s) PDF(s) de memorial descritivo gerado(s) pelo SIGEF, ou um ZIP com vários. "
                         "Para cada PDF sai um Word com o memorial em texto corrido, com os dados lidos do PDF."))
        info.setWordWrap(True)
        lay.addWidget(info)

        gb = QGroupBox(tr("Arquivos"))
        v = QVBoxLayout(gb)
        h = QHBoxLayout()
        bt_add = QPushButton(tr("Adicionar PDF ou ZIP…"))
        bt_add.clicked.connect(self.adicionar)
        bt_limpar = QPushButton(tr("Limpar lista"))
        bt_limpar.clicked.connect(lambda: self.lista.clear())
        h.addWidget(bt_add)
        h.addWidget(bt_limpar)
        h.addStretch(1)
        v.addLayout(h)
        self.lista = QListWidget()
        v.addWidget(self.lista)
        lay.addWidget(gb)

        fo = QFormLayout()
        self.ed_data = QLineEdit(QDate.currentDate().toString("dd/MM/yyyy"))
        self.ed_data.setToolTip(tr("Data no fecho do memorial. Deixe vazio para sair em branco."))
        fo.addRow(tr("Data do memorial:"), self.ed_data)
        self.ck_tabela = QCheckBox(tr("Incluir quadro com os dados do imóvel no início"))
        self.ck_tabela.setChecked(True)
        fo.addRow(self.ck_tabela)
        self.fw_logo = QgsFileWidget()
        self.fw_logo.setFilter(tr("Imagens") + " (*.png *.jpg *.jpeg *.bmp *.gif *.svg)")
        self.fw_logo.setFilePath(s.value(CHAVE + "logo", ""))
        fo.addRow(tr("Logo (opcional):"), self.fw_logo)
        self.fw_saida = QgsFileWidget()
        try:
            modo_pasta = QgsFileWidget.StorageMode.GetDirectory
        except AttributeError:
            modo_pasta = getattr(QgsFileWidget, "GetDirectory")
        self.fw_saida.setStorageMode(modo_pasta)
        self.fw_saida.setFilePath(s.value(CHAVE + "pasta_sigef", s.value(CHAVE + "pasta", os.path.expanduser("~"))))
        fo.addRow(tr("Pasta de saída:"), self.fw_saida)
        lay.addLayout(fo)

        self.ck_abrir = QCheckBox(tr("Abrir o resultado ao terminar"))
        self.ck_abrir.setChecked(True)
        lay.addWidget(self.ck_abrir)
        self.barra = QProgressBar()
        lay.addWidget(self.barra)
        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setPlaceholderText(tr("Avisos e resultado aparecem aqui."))
        lay.addWidget(self.log, 1)
        hb = QHBoxLayout()
        hb.addStretch(1)
        self.bt_gerar = QPushButton(tr("Gerar memoriais"))
        self.bt_gerar.setDefault(True)
        self.bt_gerar.clicked.connect(self.gerar)
        bt_fechar = QPushButton(tr("Fechar"))
        bt_fechar.clicked.connect(self.close)
        hb.addWidget(self.bt_gerar)
        hb.addWidget(bt_fechar)
        lay.addLayout(hb)

    def adicionar(self):
        arqs, _ = QFileDialog.getOpenFileNames(
            self, tr("Memoriais do SIGEF (PDF ou ZIP)"), QSettings().value(CHAVE + "ult_pdf", ""),
            tr("Memoriais") + " (*.pdf *.zip);;PDF (*.pdf);;ZIP (*.zip)")
        if not arqs:
            return
        QSettings().setValue(CHAVE + "ult_pdf", os.path.dirname(arqs[0]))
        atuais = {self.lista.item(i).text() for i in range(self.lista.count())}
        for a in arqs:
            if a not in atuais:
                self.lista.addItem(a)

    def _pdfs(self, tmp):
        """Expande ZIPs (inclusive pastas dentro) e devolve a lista de PDFs."""
        pdfs = []
        for i in range(self.lista.count()):
            a = self.lista.item(i).text()
            if a.lower().endswith(".zip"):
                destino = os.path.join(tmp, f"zip{i}")
                with zipfile.ZipFile(a) as z:
                    for nome in z.namelist():
                        if nome.lower().endswith(".pdf") and not os.path.basename(nome).startswith("._"):
                            os.makedirs(destino, exist_ok=True)
                            raiz, ext = os.path.splitext(os.path.basename(nome))
                            alvo = os.path.join(destino, raiz + ext)
                            n = 1
                            while os.path.exists(alvo):  # PDFs de mesmo nome em pastas diferentes do ZIP
                                n += 1
                                alvo = os.path.join(destino, f"{raiz}_{n}{ext}")
                            with z.open(nome) as src, open(alvo, "wb") as dst:
                                shutil.copyfileobj(src, dst)
                            pdfs.append(alvo)
            elif a.lower().endswith(".pdf"):
                pdfs.append(a)
        return pdfs

    def gerar(self):
        from .core import leitor_sigef, memorial_sigef_doc
        pasta = self.fw_saida.filePath()
        if self.lista.count() == 0:
            QMessageBox.warning(self, tr("Memorial SIGEF"), tr("Adicione pelo menos um PDF ou ZIP."))
            return
        if not pasta or not os.path.isdir(pasta):
            QMessageBox.warning(self, tr("Memorial SIGEF"), tr("Escolha uma pasta de saída que exista."))
            return
        s = QSettings()
        s.setValue(CHAVE + "pasta_sigef", pasta)
        s.setValue(CHAVE + "logo", self.fw_logo.filePath().strip())
        logo = None
        if self.fw_logo.filePath().strip():
            logo = memorial_sigef_doc.carregar_logo(self.fw_logo.filePath().strip())
            if logo is None:
                self.log.appendPlainText(tr("⚠ Não consegui abrir a imagem do logo; gerando sem logo."))

        self.bt_gerar.setEnabled(False)
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        tmp = tempfile.mkdtemp(prefix="memorial_sigef_")
        gerados = []
        try:
            pdfs = self._pdfs(tmp)
            self.barra.setMaximum(max(len(pdfs), 1))
            usados = set()
            for i, pdf in enumerate(pdfs, 1):
                nome_pdf = os.path.basename(pdf)
                try:
                    d = leitor_sigef.ler(pdf)
                    den = d["imovel"].get("denominacao") or os.path.splitext(nome_pdf)[0]
                    base = re.sub(r'[\\/:*?"<>|]', "_", den).strip() or f"memorial_{i}"
                    nome = f"Memorial - {base}"
                    n = 2
                    while nome in usados:
                        nome = f"Memorial - {base} ({n})"
                        n += 1
                    usados.add(nome)
                    destino = os.path.join(pasta, nome + ".docx")
                    memorial_sigef_doc.gerar(d, destino, logo=logo, data=self.ed_data.text().strip(),
                                             tabela=self.ck_tabela.isChecked())
                    gerados.append(destino)
                    self.log.appendPlainText(tr("✔ {}: {} vértices, {} → {}").format(
                        nome_pdf, len(d["vertices"]), d["imovel"].get("area", ""), os.path.basename(destino)))
                    for a in d["avisos"]:
                        self.log.appendPlainText(f"   ⚠ {a}")
                except PermissionError:
                    self.log.appendPlainText(tr("⚠ {}: não consegui gravar (o Word está aberto?).").format(nome_pdf))
                except Exception as e:
                    self.log.appendPlainText(f"⚠ {nome_pdf}: {e}")
                self.barra.setValue(i)
                QApplication.processEvents()
            self.log.appendPlainText(tr("Concluído: {} de {} memorial(is) em {}.").format(
                len(gerados), len(pdfs), pasta))
        except Exception:
            self.log.appendPlainText(tr("Erro:") + "\n" + traceback.format_exc())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
            QApplication.restoreOverrideCursor()
            self.bt_gerar.setEnabled(True)

        if gerados and self.ck_abrir.isChecked():
            QDesktopServices.openUrl(QUrl.fromLocalFile(gerados[0] if len(gerados) == 1 else pasta))
