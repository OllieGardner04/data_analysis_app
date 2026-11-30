from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from analysisRibbon     import analysisRibbon
from analysisPlotWidget import analysisPlotWidget
from analysisPlotItems  import analysisPlotItems
from dashboardWidget    import dashboardWidget

from cWidgets import *

class analysisDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        xScale = 2/3
        yScale = 2/3

        self.setFixedSize(int(self.mainWindow.screenWidth  * xScale),
                          int(self.mainWindow.screenHeight * yScale))

        self.analysisWidget = analysisWidget(self)

        self.layout().addWidget(self.analysisWidget)

class analysisWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.plotSelected = None

        self.layoutPos = self.window().parent().layoutPos

        self.plotsList     = []
        self.plotItemsList = []

        self.setLayout(QGridLayout())

        self.initUI()

    def initUI(self):
        self.ribbon     = analysisRibbon(self)
        self.plotWidget = analysisPlotWidget(self)
        self.plotItems  = analysisPlotItems(self)

        self.addButton    = QPushButton(self)
        self.cancelButton = QPushButton(self)

        self.ribbon.setAttribute(Qt.WA_StyledBackground)
        self.plotWidget.setAttribute(Qt.WA_StyledBackground)
        self.plotItems.setAttribute(Qt.WA_StyledBackground)

        self.ribbon.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.addButton.setText("Add to dashboard")
        self.cancelButton.setText("Cancel")

        self.addButton.clicked.connect(self.addWidgetToDashboard)
        self.cancelButton.clicked.connect(self.window().hide)

        self.layout().addWidget(self.ribbon,       0, 0, 1, 8)
        self.layout().addWidget(self.plotWidget,   1, 0, 4, 6)
        self.layout().addWidget(self.plotItems,    1, 6, 4, 2)
        self.layout().addWidget(self.addButton,    5, 0, 1, 4)
        self.layout().addWidget(self.cancelButton, 5, 4, 1, 4)

    def addWidgetToDashboard(self):
        dragArea = self.window().mainWindow.dragArea

        dashWidget = dashboardWidget(self.window().mainWindow, self.window())
        
        row, col = self.layoutPos[0], self.layoutPos[1]

        widgetAtPos = dragArea.layout().itemAtPosition(row, col).widget()

        dashWidget.sizeHint = widgetAtPos.sizeHint

        dragArea.layout().replaceWidget(widgetAtPos, dashWidget)

        widgetAtPos.hide()

        self.window().hide()
