from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import os

import pandas as pd

from cWidgets import *

from dashboardSettings import dashboardSettingsDialog

class dashboardRibbon(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.layout().setAlignment(Qt.AlignLeft)

        self.initRibbon()

        self.importDefaultData()

    def initRibbon(self):
        self.importDataButton = cToolButton(self, "Import data", "../icons/importData.png")
        self.settingsButton   = cToolButton(self, "Settings",    "../icons/settings.png")

        self.importDataButton.clicked.connect(self.importData)
        self.settingsButton.clicked.connect(self.showSettings)

        self.layout().addWidget(self.importDataButton)
        self.layout().addWidget(cFrame(self))
        self.layout().addWidget(self.settingsButton)

    def importData(self):
        file = QFileDialog.getOpenFileName(self, "Open file", "../data", "Data files (*.csv *.xlsx *.xls)")

        filePath = file[0]

        fileType = filePath[filePath.rfind("."):]
        fileName = filePath[filePath.rfind("/") + 1:filePath.rfind(".")]

        if fileType == ".csv":                          dataset = pd.read_csv(filePath,   encoding="utf-8")
        elif fileType == ".xlsx" or fileType == ".xls": dataset = pd.read_excel(filePath)
        else:                                           dataset = None

        if type(dataset) != type(None): self.datasets.addDataset(dataset, filePath, fileName, fileType)

    def importDefaultData(self):
        for file in os.listdir("../data"):
            fileStr = str(file)

            filePath = f"../data/{fileStr}"

            dataset = pd.read_csv(filePath, encoding="utf-8")

            fileType = filePath[filePath.rfind("."):]
            fileName = filePath[filePath.rfind("/") + 1:filePath.rfind(".")]

            self.datasets.addDataset(dataset, filePath, fileName, fileType)

    def showSettings(self):
        self.settingsDialog = dashboardSettingsDialog(self)

        self.settingsDialog.show()

    @property
    def datasets(self):
        return self.window().datasets
