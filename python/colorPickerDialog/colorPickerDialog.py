from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import sys

from cWidgets import *

from .slidersWidget    import slidersWidget
from .colorWheelWidget import colorWheelWidget
from .colorLabel       import colorLabel

class colorPickerDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.screenWidth  = self.mainWindow.screenWidth
        self.screenHeight = self.mainWindow.screenHeight

        self.xScale = 1/2
        self.yScale = 1/2

        self.setLayout(QHBoxLayout())

        self.colorPickerWidget = colorPickerWidget(self)

        self.layout().addWidget(self.colorPickerWidget)

        self.resize(int(self.xScale * self.screenWidth),
                    int(self.yScale * self.screenHeight))

class colorPickerWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        color = QColor(255, 0, 0)

        self.slidersWidget    = slidersWidget(self)
        self.colorWheelWidget = colorWheelWidget(self)
        self.colorLabel       = colorLabel(self)

        self.okButton     = QPushButton(self)
        self.cancelButton = QPushButton(self)

        self.okButton.setText("Ok")

        self.okButton.clicked.connect(self.submitColor)

        self.layout().addWidget(self.slidersWidget,    0, 0, 1, 1)
        self.layout().addWidget(self.colorWheelWidget, 0, 1, 2, 1)
        self.layout().addWidget(self.colorLabel,       1, 0, 1, 2)
        self.layout().addWidget(self.okButton,         2, 0, 1, 2)

        self.setColor(color)

    def submitColor(self):
        self.window().parent().updatePlotItem()

        self.window().hide()

    def updateColorWheel(self, color):
        self.color = color
        
        self.colorWheelWidget.updateColor(color)

        self.colorLabel.updateColor(color)

    def updateSliders(self, color):
        self.color = color
        
        self.slidersWidget.updateSliders(color)

        self.colorLabel.updateColor(color)

    def setColor(self, color):
        self.color = color
        
        self.updateColorWheel(color)
        self.updateSliders(color)

    def getColor(self):        
        return self.color
