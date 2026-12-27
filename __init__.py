# -*- coding: utf-8 -*-
def classFactory(iface):
    # a tradução vem antes de importar as ferramentas: há textos no nível do módulo
    from . import traducao
    traducao.instalar()
    from .plugin import RestaurePlugin
    return RestaurePlugin(iface)
