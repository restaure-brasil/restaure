# -*- coding: utf-8 -*-
import os
from qgis.PyQt.QtGui import QIcon
from qgis.core import QgsProcessingProvider
from .algoritmos.nascentes import GerarNascentes
from .algoritmos.app import GerarAPP
from .algoritmos.ods_sigef import OdsProGenerator
from .algoritmos.geoportal_sigef import ImportarGeoportalSigef
from .algoritmos.memoriais import MemorialEPlanta, MemorialSigef
from .algoritmos.medidas_ao_vivo import MedidasAoVivo


class RestaureProvider(QgsProcessingProvider):
    def loadAlgorithms(self):
        self.addAlgorithm(GerarNascentes())
        self.addAlgorithm(GerarAPP())
        self.addAlgorithm(OdsProGenerator())
        self.addAlgorithm(ImportarGeoportalSigef())
        self.addAlgorithm(MemorialEPlanta())
        self.addAlgorithm(MemorialSigef())
        self.addAlgorithm(MedidasAoVivo())

    def id(self):
        return "restaure"

    def name(self):
        return "Restaure"

    def longName(self):
        return self.name()

    def icon(self):
        return QIcon(os.path.join(os.path.dirname(__file__), "docs", "images", "icon.png"))
