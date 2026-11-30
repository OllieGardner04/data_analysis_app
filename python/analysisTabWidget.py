from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from settingsWidget import settingsWidget

class analysisTabWidget(QTabWidget):
    def __init__(self, parent, analysisWidget, analysisWidgetName):
        QTabWidget.__init__(self, parent)

        self.settingsWidget = settingsWidget(self)

        self.addTab(analysisWidget,      analysisWidgetName)
        self.addTab(self.settingsWidget, "Settings")

    @property
    def mainWindow(self):
        window = self.window()

        while window.parent() is not None:
            window = window.parent().window()

        return window
