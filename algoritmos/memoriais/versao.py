# -*- coding: utf-8 -*-
import configparser
import os

from .. import PASTA_PLUGIN


def versao():
    """Versão do Restaure (metadata.txt)."""
    try:
        cp = configparser.ConfigParser(interpolation=None)
        cp.read(os.path.join(PASTA_PLUGIN, "metadata.txt"), encoding="utf-8")
        return cp.get("general", "version")
    except Exception:
        return "?"
