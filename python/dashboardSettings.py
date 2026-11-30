from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import sys

from cWidgets import *

class dashboardSettingsDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.dashboardSettingsWidget = dashboardSettingsWidget(self)

        self.layout().addWidget(self.dashboardSettingsWidget)

class dashboardSettingsWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.initUI()

    def initUI(self):
        self.selectThemeButton = QPushButton("Select theme", self)

        self.selectThemeButton.clicked.connect(self.selectTheme)

        self.layout().addWidget(self.selectThemeButton, 0, 0)

    def selectTheme(self):
        self.themeQSS = QFileDialog.getOpenFileName(self, "Open file", "../themes", "QSS files (*.qss)")

        qss = open(self.themeQSS[0], "r").read()

        self.window().parent().window().updateStyleSheet(qss)
