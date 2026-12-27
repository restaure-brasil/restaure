# -*- coding: utf-8 -*-
"""Memoriais (Restaure › 1. Georreferenciamento).

- Memorial e Planta: memorial descritivo, tabela de coordenadas e planta no layout do SIGEF
  (Word e PDF) a partir das camadas de parcela, vértices e limites de qualquer banco.
- Memorial SIGEF: lê o PDF do memorial gerado pelo SIGEF (um, vários ou ZIP) e escreve o
  memorial em texto corrido (Word).

Módulos: dialogo / dialogo_sigef (janelas), extrator (leitura das camadas),
core/ (cálculos, texto, planta, Word, leitura do PDF).
"""
import os

from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtGui import QIcon

try:                                          # Qt6: QAction fica em QtGui
    from qgis.PyQt.QtGui import QAction
except ImportError:
    from qgis.PyQt.QtWidgets import QAction

from .. import PASTA_PLUGIN
from ..lancador import FerramentaInterativa
from ...traducao import tr

NOME_PLANTA = tr("Memorial e Planta (Word e PDF)")
NOME_SIGEF = tr("Memorial SIGEF - PDF para texto corrido")
ICONE_PLANTA = os.path.join(PASTA_PLUGIN, "docs", "images", "icon_memorial.png")
ICONE_SIGEF = os.path.join(PASTA_PLUGIN, "docs", "images", "icon_memorial_sigef.png")
_MENU = None


class MenuMemoriais:
    """Entradas em Complementos › Restaure › Georreferenciamento e as janelas."""

    def __init__(self, iface, menu_georref):
        self.iface = iface
        self.menu = menu_georref
        self.acoes = []
        self.dlg = None
        self.dlg_sigef = None

    def initGui(self):
        global _MENU
        mw = self.iface.mainWindow()
        a1 = QAction(QIcon(ICONE_PLANTA), NOME_PLANTA, mw)
        a1.setToolTip(tr("Memorial descritivo e planta padrão INCRA/SIGEF a partir das camadas"))
        a1.triggered.connect(self.abrir_planta)
        a2 = QAction(QIcon(ICONE_SIGEF), NOME_SIGEF, mw)
        a2.setToolTip(tr("Lê o PDF do memorial do SIGEF e gera o memorial em texto corrido"))
        a2.triggered.connect(self.abrir_sigef)
        self.acoes = [a1, a2]
        if self.menu is not None:
            for a in self.acoes:
                self.menu.addAction(a)
        _MENU = self

    def abrir_planta(self, *_):
        from .dialogo import Dialogo
        if self.dlg is None:
            self.dlg = Dialogo(self.iface, self.iface.mainWindow())
        else:
            self.dlg.auto_camadas()
            self.dlg.atualizar_campos()
        self.dlg.show()
        self.dlg.raise_()
        self.dlg.activateWindow()

    def abrir_sigef(self, *_):
        from .dialogo_sigef import DialogoSigef
        if self.dlg_sigef is None:
            self.dlg_sigef = DialogoSigef(self.iface, self.iface.mainWindow())
        self.dlg_sigef.show()
        self.dlg_sigef.raise_()
        self.dlg_sigef.activateWindow()

    def unload(self):
        global _MENU
        _MENU = None
        for d in (self.dlg, self.dlg_sigef):
            if d is not None:
                d.close()
                d.deleteLater()
        self.dlg = self.dlg_sigef = None
        if self.menu is not None:
            for a in self.acoes:
                self.menu.removeAction(a)
        self.acoes = []


def _ajuda(texto):
    url_logo = QUrl.fromLocalFile(os.path.join(PASTA_PLUGIN, "docs", "images", "icon.png")).toString()
    return (f'<p><img src="{url_logo}" width="96" height="96"></p>' + texto +
            "<p>" + tr("Também em Complementos › Restaure › Georreferenciamento.") + "</p>"
            "<p>" + tr("Elaborado por Dra. Ranieli dos Anjos de Souza e Dr. Valdir Moura") + "</p>"
            "<p>" + tr("Contato para treinamento: restaurear@gmail.com") + "</p>"
            '<p><a href="https://wa.me/5569993512657">' + tr("Fale conosco") + "</a></p>")


class MemorialEPlanta(FerramentaInterativa):
    MENSAGEM_SEM_INTERFACE = tr("O Memorial e Planta só abre com a interface do QGIS.")

    def alvo(self):
        return _MENU.abrir_planta if _MENU is not None else None

    def name(self):
        return "memorial_e_planta"

    def displayName(self):
        return NOME_PLANTA

    def group(self):
        return tr("1. Georreferenciamento")

    def groupId(self):
        return "georreferenciamento"

    def icon(self):
        return QIcon(ICONE_PLANTA)

    def shortHelpString(self):
        return _ajuda(
            "<p>" + tr("Gera, para cada lote (selecionados ou todos), um Word com o memorial descritivo em "
                       "texto corrido no modelo do SIGEF, a tabela de coordenadas, azimutes e distâncias e a "
                       "planta no layout da planta do SIGEF, além da planta em PDF (A4 a A0).") + "</p>"
            "<p>" + tr("Funciona com qualquer banco: camadas de parcela (polígono), vértices (ponto) e "
                       "limites (linha, opcional). Os vértices são casados pelo código, os confrontantes vêm "
                       "dos limites ou do lote vizinho, e os dados do imóvel são lidos da camada (o que faltar "
                       "pode ser digitado ou sai em branco). Imóveis com várias partes são descritos parte a "
                       "parte. Cálculo no padrão SIGEF (geodésico, SGL) ou UTM. Logo opcional.") + "</p>")

    def createInstance(self):
        return MemorialEPlanta()


class MemorialSigef(FerramentaInterativa):
    MENSAGEM_SEM_INTERFACE = tr("O Memorial SIGEF só abre com a interface do QGIS.")

    def alvo(self):
        return _MENU.abrir_sigef if _MENU is not None else None

    def name(self):
        return "memorial_sigef_texto"

    def displayName(self):
        return NOME_SIGEF

    def group(self):
        return tr("1. Georreferenciamento")

    def groupId(self):
        return "georreferenciamento"

    def icon(self):
        return QIcon(ICONE_SIGEF)

    def shortHelpString(self):
        return _ajuda(
            "<p>" + tr("Lê um ou vários PDFs do memorial descritivo gerado pelo SIGEF (ou um ZIP com vários) "
                       "e gera, para cada um, um Word A4 com o memorial em texto corrido: quadro com os dados do "
                       "imóvel, descrição do perímetro com azimutes, distâncias e confrontações, fecho e "
                       "assinatura do responsável técnico. Os valores são os do PDF, sem recálculo. "
                       "Logo opcional.") + "</p>")

    def createInstance(self):
        return MemorialSigef()
