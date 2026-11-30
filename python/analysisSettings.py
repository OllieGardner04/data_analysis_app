from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg

import sys

from cWidgets import *

from colorPickerDialog.colorPickerDialog import colorPickerDialog

class analysisSettingsDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisSettingsWidget = analysisSettingsWidget(self)

        self.layout().addWidget(self.analysisSettingsWidget)

class analysisSettingsWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.bgCol = QColor(25, 35, 45)

        self.showAxis = 1
        self.fontFamily = "Segoe UI"
        self.fontSize = 12

        self.initUI()

    def initUI(self):
        self.bgColorLabel  = QLabel(self)
        self.bgColorDialog = colorPickerDialog(self)
        self.bgColorButton = QPushButton(self)

        self.bgColorLabel.setText("Background-color")
        self.bgColorDialog.colorPickerWidget.setColor(self.bgCol)
        self.bgColorButton.clicked.connect(self.bgColorDialog.show)

        self.showAxisCheckBox = cCheckBoxLabel(self, "Show axis")

        self.fontLabel = QLabel("Font")

        self.fontFamilyComboBox = cLabelComboBox(self, "Font family", QFontDatabase().families())
        self.fontSizeSpinBox    = cLabelSpinBox(self, "Font size", 8, 72, 12)

        self.showXGridCheckBox = cCheckBoxLabel(self, "Show X grid", 0)
        self.showYGridCheckBox = cCheckBoxLabel(self, "Show Y grid", 0)

        self.okButton = QPushButton("OK", self)
        self.cancelButton = QPushButton("Cancel", self)

        self.okButton.clicked.connect(self.submitSettings)

        self.layout().addWidget(self.bgColorLabel,  0, 0, 1, 2)
        self.layout().addWidget(self.bgColorButton, 1, 0, 1, 2)

        self.layout().addWidget(self.showAxisCheckBox,   2, 0, 1, 2)
        self.layout().addWidget(self.fontFamilyComboBox, 3, 0, 1, 2)
        self.layout().addWidget(self.fontSizeSpinBox,    4, 0, 1, 2)

        self.layout().addWidget(self.showXGridCheckBox, 5, 0, 1, 2)
        self.layout().addWidget(self.showYGridCheckBox, 6, 0, 1, 2)

        self.layout().addWidget(self.okButton, 7, 0)
        self.layout().addWidget(self.cancelButton, 7, 1)

        ##Settings:
        #
        #bg-col DONE
        #
        #show axis
        #-> tickFont
        #-> tickTextOffset
        #-> showValues
        #-> orientation

    def setValues(self):
        self.bgColor = self.bgColorDialog.colorPickerWidget.getColor()

        self.showAxis = self.showAxisCheckBox.checkBox.checkState()
        self.fontFamily = self.fontFamilyComboBox.comboBox.currentText()
        self.fontSize = self.fontSizeSpinBox.spinBox.value()

        self.showXGrid = self.showXGridCheckBox.checkBox.checkState()
        self.showYGrid = self.showYGridCheckBox.checkBox.checkState()

    def setColor(self):
        self.bgColor = self.bgColorDialog.colorPickerWidget.getColor()

    def submitSettings(self):
        self.setValues()

        for i in range(self.analysisPlotWidget.layout().count()):
            widget = self.analysisPlotWidget.layout().itemAt(i).widget()
            
            if not isinstance(widget, QPushButton):    
                widget.plotWidget.setBackground(self.bgColor)
                widget.plotWidget.showGrid(x = self.showXGrid, y = self.showYGrid)

        self.window().hide()

    @property
    def analysisPlotWidget(self):
        return self.window().parent()
