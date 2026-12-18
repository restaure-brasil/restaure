# -*- coding: utf-8 -*-
"""Tradução da interface do plugin (Qt5 e Qt6, QGIS 3.16 a 4.x).

Os textos do código ficam em português e passam por `tr()`. Quando o QGIS
não está em português, o plugin carrega a tradução para inglês
(i18n/restaure_en.qm). O arquivo .ts e o .qm são gerados por
scripts/traducao.py.

`instalar()` roda no classFactory, antes de importar as ferramentas, para que
os textos definidos no nível do módulo (listas de opções etc.) já saiam
traduzidos."""
import os

from qgis.PyQt.QtCore import QCoreApplication, QTranslator

CONTEXTO = "Restaure"
PASTA_I18N = os.path.join(os.path.dirname(__file__), "i18n")

_tradutor = None


def tr(texto):
    """Texto traduzido para o idioma do QGIS (o original, se não houver tradução)."""
    return QCoreApplication.translate(CONTEXTO, texto)


def idioma_do_qgis():
    """Código do idioma da interface do QGIS, ex.: 'pt', 'en', 'es'."""
    try:
        from qgis.core import QgsApplication
        local = QgsApplication.locale()
    except Exception:
        local = ""
    if not local:
        from qgis.core import QgsSettings
        local = QgsSettings().value("locale/userLocale", "") or ""
    return str(local)[:2].lower()


def instalar():
    """Instala a tradução para inglês se o QGIS não estiver em português."""
    global _tradutor
    if _tradutor is not None or idioma_do_qgis() in ("pt", ""):
        return
    arquivo = os.path.join(PASTA_I18N, "restaure_en.qm")
    tradutor = QTranslator()
    if os.path.exists(arquivo) and tradutor.load(arquivo):
        QCoreApplication.installTranslator(tradutor)
        _tradutor = tradutor


def remover():
    """Desinstala a tradução (ao descarregar o plugin)."""
    global _tradutor
    if _tradutor is not None:
        QCoreApplication.removeTranslator(_tradutor)
        _tradutor = None
