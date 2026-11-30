from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from cWidgets import *

from plotsDialogs import *

class analysisRibbon(QTabWidget):
    def __init__(self, parent):
        QTabWidget.__init__(self, parent)

        self.plotsTab      = plotsTab(self)
        self.regressionTab = regressionTab(self)
        self.EDATab        = EDATab(self)

        self.addTab(self.plotsTab,      "Plots")
        self.addTab(self.regressionTab, "Regression analysis")
        self.addTab(self.EDATab,        "EDA")

class plotsTab(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.addScatterButton   = cToolButton(self, text = "Scatter")
        self.addBarButton       = cToolButton(self, text = "Bar graph")
        self.addHistogramButton = cToolButton(self, text = "Histogram")
        self.addLineButton      = cToolButton(self, text = "Line")
        self.addBoxPlotButton   = cToolButton(self, text = "Box plot")

        self.addScatterButton.clicked.connect(self.addScatter)
        self.addBarButton.clicked.connect(self.addBar)
        self.addHistogramButton.clicked.connect(self.addHistogram)
        self.addLineButton.clicked.connect(self.addLine)

        self.layout().addWidget(self.addScatterButton)
        self.layout().addWidget(self.addBarButton)
        self.layout().addWidget(self.addHistogramButton)
        self.layout().addWidget(self.addLineButton)
        self.layout().addWidget(self.addBoxPlotButton)

    def addScatter(self):
        plotScatterWindow = plotScatterDialog(self)

        plotScatterWindow.show()

    def addBar(self):
        plotBarWindow = plotBarDialog(self)

        plotBarWindow.show()

    def addHistogram(self):
        plotHistogramWindow = plotHistogramDialog(self)

        plotHistogramWindow.show()

    def addLine(self):
        plotLineWindow = plotLineDialog(self)

        plotLineWindow.show()

class regressionTab(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.addRegressionButton   = cToolButton(self, text = "Regression")
        self.checkRegressionButton = cToolButton(self, text = "Model checking")
        self.predictButton         = cToolButton(self, text = "Prediction")

        self.addRegressionButton.clicked.connect(self.addRegression)

        self.addRegressionButton.setEnabled(0)

        self.layout().addWidget(self.addRegressionButton)
        self.layout().addWidget(self.checkRegressionButton)
        self.layout().addWidget(self.predictButton)

    def addRegression(self):
        addRegressionWindow = addRegressionDialog(self)

        addRegressionWindow.show()

class EDATab(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.fitDistributionButton = cToolButton(self, text = "Fit distribution")
        self.addKDEButton          = cToolButton(self, text = "KDE")
        self.addECDFButton         = cToolButton(self, text = "ECDF")

        self.fitDistributionButton.clicked.connect(self.fitDistribution)
        self.addKDEButton.clicked.connect(self.addKDE)
        self.addECDFButton.clicked.connect(self.addECDF)

        self.layout().addWidget(self.fitDistributionButton)
        self.layout().addWidget(self.addKDEButton)
        self.layout().addWidget(self.addECDFButton)

    def fitDistribution(self):
        fitDistributionWindow = fitDistributionDialog(self)

        fitDistributionWindow.show()

    def addKDE(self):
        addKDEWindow = KDEDialog(self)

        addKDEWindow.show()

    def addECDF(self):
        addECDFWindow = ECDFDialog(self)

        addECDFWindow.show()
