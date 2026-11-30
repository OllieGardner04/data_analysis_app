from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg

from analysisPlotWidget import plotInWidget

class analysisPlotItems(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.scrollArea   = QScrollArea(self)
        self.scrollWidget = QWidget(self)

        self.scrollWidget.setLayout(QVBoxLayout())

        self.scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setWidget(self.scrollWidget)

        self.scrollArea.setSizePolicy(QSizePolicy.Minimum,
                                      QSizePolicy.Minimum)

        self.layout().addWidget(self.scrollArea)

    def addPlotItem(self, plotItem, plotItemDialog, plotItemName):
        self.plotItemWidget = plotItemWidget(self, plotItem, plotItemDialog, plotItemName)

        self.analysisWidget.plotItemsList.append(self.plotItemWidget)

        self.scrollWidget.layout().addWidget(self.plotItemWidget)

        for i in self.analysisWidget.plotItemsList:
            i.plotItemLabel.setAllPlotItems()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

class plotItemWidget(QWidget):
    def __init__(self, parent, plotItem, plotItemDialog, plotItemName):
        QWidget.__init__(self, parent)

        self.setMinimumHeight(self.window().mainWindow.screenHeight//10)

        self.setLayout(QHBoxLayout())

        self.layout().setAlignment(Qt.AlignLeft)

        self.plotItem       = plotItem
        self.plotItemDialog = plotItemDialog
        self.plotItemName   = plotItemName
        
        self.showHideButton = QRadioButton(self)
        self.plotItemLabel  = plotItemLabel(self)

        self.showHideButton.setChecked(1)

        self.showHideButton.toggled.connect(self.showHidePlot)

        self.plotItemLabel.setText(self.plotItemName)

        self.layout().addWidget(self.showHideButton)
        self.layout().addWidget(self.plotItemLabel)

    def showHidePlot(self):
        print(self.plotItem)
        
        show = self.showHideButton.isChecked()

        if show: self.plotItem.show()
        else:    self.plotItem.hide()

class plotItemLabel(QLabel):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.plotItem       = self.parent().plotItem
        self.plotItemDialog = self.parent().plotItemDialog
        self.plotItemName   = self.parent().plotItemName

        self.plotWidget = self.analysisWidget.plotWidget

        self.setText(self.plotItemName)

    def setAllPlotItems(self):        
        self.allPlotItems = []
        
        for i in self.analysisWidget.plotItemsList:
            self.allPlotItems.append(i.plotItem)

        print("---")
        print(len(self.allPlotItems))
        print(self.allPlotItems)
        print("---")

    def enterEvent(self, event):
        for i in self.allPlotItems:
            if i != self.plotItem and i:
                i.setOpacity(0.2)

    def leaveEvent(self, event):
        for i in self.allPlotItems:
            if i != self.plotItem and i:
                i.setOpacity(1)

    def mouseDoubleClickEvent(self, event):
        self.plotItemDialog.show()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget
