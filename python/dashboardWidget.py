from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import sys

class dashboardWidget(QWidget):
    def __init__(self, parent, analysisDialog):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.setSizePolicy(QSizePolicy.Expanding,
                           QSizePolicy.Expanding)

        self.dialog     = analysisDialog
        self.plotWidget = self.dialog.analysisWidget.plotWidget

##        self.plotWidget.unhighlightAll()
##
##        self.plotWidget.removeButtons()
##
##        img = self.plotWidget.grab()
##
##        self.plotWidget.addButtons()

##        self.imageWidget = imageWidget(self, self.plotWidget)
##
##        self.imageWidget.resize(self.imageWidget.sizeHint())
        
        self.label = dashboardLabel(self, self.plotWidget.image)

        self.layout().addWidget(self.label)

    def mouseDoubleClickEvent(self, event):        
        self.dialog.show()

class dashboardLabel(QLabel):
    def __init__(self, parent, pixmap):
        QLabel.__init__(self, parent)

        self.pixmap = pixmap

        self.setStyleSheet("border: 1px solid red")

    def paintEvent(self, event):
        painter = QPainter(self)

        pixmap = self.pixmap.scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)

        painter.drawPixmap(0, 0, pixmap)

class imageWidget(QWidget):
    def __init__(self, parent, plotWidget):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.plotWidget = plotWidget

        for x in range(self.plotWidget.layout().rowCount() - 1):
            for y in range(self.plotWidget.layout().columnCount() - 1):
                widget = self.plotWidget.layout().itemAtPosition(x, y).widget()

                if not isinstance(widget, QPushButton):
                    self.layout().addWidget(widget, x, y)
