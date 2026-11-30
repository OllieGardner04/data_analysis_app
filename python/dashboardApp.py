from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import qdarkstyle.dark.darkstyle_rc

import pyqtgraph as pg

from dashboardRibbon   import dashboardRibbon
from dashboardDatasets import dashboardDatasets
from dashboardDragArea import dashboardDragArea

import sys

import warnings

warnings.filterwarnings("ignore")

#Mummy ideas to implement:
#- plotInWidget.plotWidget only draggable if it's the selected widget

pg.setConfigOption("background", "#19232D")

class dashboardApp(QWidget):
    def __init__(self):
        QWidget.__init__(self)

        self.setLayout(QGridLayout())
    
        self.screenWidth  = app.primaryScreen().geometry().width()
        self.screenHeight = app.primaryScreen().geometry().height()

        self.initUI()

        self.showMaximized()

    def initUI(self):
        self.datasets = dashboardDatasets(self)
        self.ribbon   = dashboardRibbon(self)
        self.dragArea = dashboardDragArea(self)

        self.datasets.setAttribute(Qt.WA_StyledBackground)
        self.ribbon.setAttribute(Qt.WA_StyledBackground)
        self.dragArea.setAttribute(Qt.WA_StyledBackground)

        self.layout().addWidget(self.datasets, 1, 0, 4, 1)
        self.layout().addWidget(self.ribbon,   0, 0, 1, 6)
        self.layout().addWidget(self.dragArea, 1, 1, 4, 5)

    def updateStyleSheet(self, qss):
        self.setStyleSheet(qss)
        app.setStyleSheet(qss)

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

qss = open("../themes/qdarkstyle/dark/darkstyle.qss", "r").read()

app.setStyleSheet(qss)

dashboard = dashboardApp()

app.exec_()
