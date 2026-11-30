from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from addAnalysisWidget  import addAnalysisWidget
from abstractDragArea   import abstractDragArea
from dashboardWidget    import dashboardWidget

class dashboardDragArea(abstractDragArea):
    def __init__(self, parent):
        abstractDragArea.__init__(self, parent)

        self.minRows = 1
        self.maxRows = 5

        self.minCols = 1
        self.maxCols = 5

        self.initRows = 2
        self.initCols = 3

        self.layout().setSpacing(0)

        self.initDragArea()

    def initDragArea(self):
        self.rowColSpinBoxWidget = rowColSpinBoxWidget(self, self.minRows, self.maxRows, self.minCols, self.maxCols, self.initRows, self.initCols)

        self.layout().addWidget(self.rowColSpinBoxWidget, 0, 0)
        
        for i in range(1, self.initRows + 1):
            for j in range(self.initCols):
                self.layout().addWidget(addAnalysisWidget(self, (i, j)), i, j)

class rowColSpinBoxWidget(QWidget):
    def __init__(self, parent, minRows, maxRows, minCols, maxCols, initRows, initCols):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.layout().setAlignment(Qt.AlignLeft)

        self.nRowLabel = QLabel(self)
        self.nColLabel = QLabel(self)

        self.nRowLabel.setText("Rows: ")
        self.nColLabel.setText("Columns: ")
        
        self.nRowSpinBox = QSpinBox(self)
        self.nColSpinBox = QSpinBox(self)

        self.minRows = minRows
        self.maxRows = maxRows

        self.minCols = minCols
        self.maxCols = maxCols

        self.initRows = initRows
        self.initCols = initCols

        self.nRowSpinBox.setRange(self.minRows, self.maxRows)
        self.nColSpinBox.setRange(self.minCols, self.maxCols)

        self.nRowSpinBox.setValue(self.initRows)
        self.nColSpinBox.setValue(self.initCols)

        self.nRowSpinBox.valueChanged.connect(self.updateRowsCols)
        self.nColSpinBox.valueChanged.connect(self.updateRowsCols)

        self.layout().addWidget(self.nRowLabel)
        self.layout().addWidget(self.nRowSpinBox)

        self.layout().addWidget(self.nColLabel)
        self.layout().addWidget(self.nColSpinBox)

    @property
    def parentLayout(self):
        return self.parent().layout()

    def updateRowsCols(self):
        nRow = self.nRowSpinBox.value()
        nCol = self.nColSpinBox.value()

        widgetsPosList = []

        for i in range(1, self.maxRows + 1):
            for j in range(self.maxCols):
                itemAtPos = self.parentLayout.itemAtPosition(i, j)

                if itemAtPos:
                    widgetAtPos = itemAtPos.widget()

                    if type(widgetAtPos) == dashboardWidget:
                        widgetAtPos.update()
                        
                        widgetsPosList.append((i, j))

                    else:
                        self.parentLayout.removeWidget(widgetAtPos)

        for i in range(1, nRow + 1):
            for j in range(nCol):
                if (i, j) not in widgetsPosList:
                    self.parentLayout.addWidget(addAnalysisWidget(self, (i, j)), i, j)
