from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pandas as pd

import traceback

from cWidgets     import *
from cPlotItems   import *
from calculations import *

from analysisTabWidget import analysisTabWidget

#Dialog containings the tab widget for plotting a scatter plot and editing the settings of it
class plotScatterDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        #The scatter widget
        self.analysisItemWidget = plotScatterWidget(self)

        #The settings widget is contained within the `analysisTabWidget`
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Scatter")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    #Get the widget containing the plot, ribbon, and plotItemsList
    #This is the widget in the dialog that shows when clicking the "+" widgets in the main window
    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

#Widget containing everything for setting the data to be plotted
class plotScatterWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        #Initialise widgets
        self.selectDataComboBox = QComboBox(self)
        self.selectXWidget      = cLabelComboBox(self, "x: ")
        self.selectYWidget      = cLabelComboBox(self, "y: ")
        self.plotButton         = QPushButton("Plot", self)
        self.cancelButton       = QPushButton("Cancel", self)

        #Get all datasets and their names
        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        #Add all datasets to the comboBox
        self.selectDataComboBox.addItems(self.datasetNames)

        #When the dataset is changed, update the data
        #This updates values in the select X and Y combo boxes
        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)

        #When data is updated, create the scatter plot item "live"
        self.selectDataComboBox.currentIndexChanged.connect(self.createPlotItem)
        self.selectXWidget.comboBox.currentIndexChanged.connect(self.createPlotItem)
        self.selectYWidget.comboBox.currentIndexChanged.connect(self.createPlotItem)

        #Clicking plot will display the changes
        self.plotButton.clicked.connect(self.plotScatter)

        #Add widgets to the layout
        self.layout().addWidget(self.selectDataComboBox, 0, 0, 1, 2)
        self.layout().addWidget(self.selectXWidget,      2, 0, 1, 1)
        self.layout().addWidget(self.selectYWidget,      2, 1, 1, 1)
        self.layout().addWidget(self.plotButton,         3, 0, 1, 1)
        self.layout().addWidget(self.cancelButton,       3, 1, 1, 1)

    #Update the values in the X and Y combo boxes according to the selected dataset
    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()
        self.selectYWidget.comboBox.clear()
        
        self.selectXWidget.comboBox.addItems(self.dataset.columns)
        self.selectYWidget.comboBox.addItems(self.dataset.columns)

    #Create the plot item "live"
    def createPlotItem(self):
        x = self.dataset[self.selectXWidget.comboBox.currentText()]
        y = self.dataset[self.selectYWidget.comboBox.currentText()]

        xStr = x.astype(str)
        yStr = y.astype(str)

        if xStr.str.match(r"^\d{4}-\d{2}-\d{2}$").all(): x = pd.to_datetime(x)
        if yStr.str.match(r"^\d{4}-\d{2}-\d{2}$").all(): y = pd.to_datetime(y)

        try:
            try:
                self.plotItem.setData(x, y)
            except:
                self.plotItem = scatterItem(x, y)
                
            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except Exception as e:
            print("Plot scatter error", e)
            self.plotButton.setEnabled(0)

    #Show the plotItem and hide the dialog
    def plotScatter(self):
        #Update the plotItem that the settings widget edits - required?        
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()
        
        #Plot/update the scatter plot
        self.analysisWidget.plotWidget.plotScatter(self.window())

        #Hide
        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class plotBarDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = plotBarWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Bar")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class plotBarWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.selectDataComboBox = QComboBox(self)

        self.selectXWidget      = cLabelComboBox(self, "x: ")
        self.selectHeightWidget = cLabelComboBox(self, "Height: ")
        self.isGroupedButton    = cCheckBoxLabel(self, "Plot grouped")
        self.selectGroupWidget  = cLabelComboBox(self, "Group: ")
        self.groupedStacked     = cRadioButtonLabelGroup(self, ["Grouped", "Stacked"])
        self.plotButton         = QPushButton("Plot", self)

        self.isGroupedButton.checkBox.setChecked(0)

        self.allowGrouped()

        self.isGroupedButton.checkBox.stateChanged.connect(self.allowGrouped)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)

        #When data is updated, create the scatter plot item "live"
        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)
        self.selectHeightWidget.comboBox.activated.connect(self.createPlotItem)
        self.isGroupedButton.checkBox.stateChanged.connect(self.createPlotItem)
        self.selectGroupWidget.comboBox.activated.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotBar)

        self.layout().addWidget(self.selectDataComboBox,   0, 0, 1, 1)
        self.layout().addWidget(self.selectXWidget,        1, 0, 1, 1)
        self.layout().addWidget(self.selectHeightWidget,   2, 0, 1, 1)
        self.layout().addWidget(self.isGroupedButton,      3, 0, 1, 1)
        self.layout().addWidget(self.selectGroupWidget,    4, 0, 1, 1)
        self.layout().addWidget(self.groupedStacked,       5, 0, 1, 1)
        self.layout().addWidget(self.plotButton,           6, 0, 1, 1)

    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()
        self.selectHeightWidget.comboBox.clear()
        self.selectGroupWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)
        self.selectHeightWidget.comboBox.addItems(self.dataset.columns)
        self.selectGroupWidget.comboBox.addItems(self.dataset.columns)

    def allowGrouped(self):
        if self.isGroupedButton.checkBox.checkState():
            self.selectGroupWidget.setEnabled(1)
            
            for i in self.groupedStacked.radioButtonLabels:
                i.radioButton.setEnabled(1)
        else:
            self.selectGroupWidget.setEnabled(0)
            
            for i in self.groupedStacked.radioButtonLabels:
                i.radioButton.setEnabled(0)

    #Create the plot item "live"
    def createPlotItem(self):
        x         = self.dataset[self.selectXWidget.comboBox.currentText()]
        height    = self.selectHeightWidget.comboBox.currentText()
        group     = self.selectGroupWidget.comboBox.currentText()

        if self.isGroupedButton.checkBox.checkState():
            self.df = self.dataset[[x.name, height, group]]
        
            self.df.columns = ["x", "height", "groups"]
        else:
            self.df = self.dataset[[x.name, height]]

            self.df.columns = ["x", "height"]

            self.df["groups"] = 0

        try:
            try:
                self.plotItem.setData(self.df, 1)
            except:
                self.plotItem = groupedBarGraphItem(self.df, 1)
                
            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except:
            self.plotButton.setEnabled(0)

    #Show the plotItem and hide the dialog
    def plotBar(self):
        #Update the plotItem that the settings widget edits - required?
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()
        
        #Plot/update the scatter plot
        self.analysisWidget.plotWidget.plotBar(self.window())

        #Hide
        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class plotHistogramDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = plotHistogramWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Histogram")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class plotHistogramWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.selectDataComboBox = QComboBox(self)

        self.selectXWidget = cLabelComboBox(self, "x: ")
        self.setBins       = QSpinBox(self)
        self.plotDensity   = cCheckBoxLabel(self, "Density: ", 0)
        self.plotButton    = QPushButton("Plot", self)

        self.setBins.setRange(1, 100)
        self.setBins.setValue(30)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)
        
        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)
        self.setBins.valueChanged.connect(self.createPlotItem)
        self.plotDensity.checkBox.stateChanged.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotHistogram)

        self.layout().addWidget(self.selectDataComboBox, 0, 0, 1, 2)
        self.layout().addWidget(self.selectXWidget,      1, 0, 1, 1)
        self.layout().addWidget(self.setBins,            2, 0, 1, 2)
        self.layout().addWidget(self.plotDensity,        3, 0, 1, 2)
        self.layout().addWidget(self.plotButton,         4, 0, 1, 2)

    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)

    def createPlotItem(self):
        x       = self.dataset[self.selectXWidget.comboBox.currentText()]
        bins    = self.setBins.value()
        density = self.plotDensity.checkBox.isChecked()

        hist, binEdges = np.histogram(x, bins, density = density)

        try:
            try:
                self.plotItem.setData(x0 = binEdges[:-1], height = hist, width = binEdges[1] - binEdges[0])
            except:
                self.plotItem = barGraphItem(x = binEdges[:-1], height = hist, width = binEdges[1] - binEdges[0])
                
            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except:
            self.plotButton.setEnabled(0)

    def plotHistogram(self):
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()
        
        self.analysisWidget.plotWidget.plotHistogram(self.window())

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class plotLineDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = plotLineWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Line")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class plotLineWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.selectDataComboBox = QComboBox(self)
        self.selectXWidget      = cLabelComboBox(self, "x: ")
        self.selectYWidget      = cLabelComboBox(self, "y: ")
        self.plotButton         = QPushButton("Plot", self)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)
        
        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)
        self.selectYWidget.comboBox.activated.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotLine)

        self.layout().addWidget(self.selectDataComboBox, 0, 0, 1, 2)
        self.layout().addWidget(self.selectXWidget,      2, 0, 1, 1)
        self.layout().addWidget(self.selectYWidget,      2, 1, 1, 1)
        self.layout().addWidget(self.plotButton,         3, 0, 1, 1)

    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()
        self.selectYWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)
        self.selectYWidget.comboBox.addItems(self.dataset.columns)

    def createPlotItem(self):
        x = self.dataset[self.selectXWidget.comboBox.currentText()]
        y = self.dataset[self.selectYWidget.comboBox.currentText()]

        try:
            try:
                self.plotItem.setData(x, y)
            except:
                self.plotItem = lineItem(x, y)
                
            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except:
            self.plotButton.setEnabled(0)

    def plotLine(self):
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()

        self.analysisWidget.plotWidget.plotLine(self.window())

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class addRegressionDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = addRegressionWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Regression")

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class addRegressionWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.selectDataComboBox  = QComboBox(self)
        self.formulaLineEdit     = QLineEdit(self)
        self.showPointsCheckBox  = cCheckBoxLabel(self, "Show points")
        self.plotTypesCheckBoxes = cCheckBoxLabels(self, ["Show individual explanatory variables against response",
                                                          "Show partial regression plots",
                                                          "Show proportional effect of variables"])
        self.plotButton          = QPushButton("Plot", self)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)

        self.plotButton.clicked.connect(self.addRegression)

        self.layout().addWidget(self.selectDataComboBox,  0, 0, 1, 1)
        self.layout().addWidget(self.formulaLineEdit,     1, 0, 1, 1)
        self.layout().addWidget(self.showPointsCheckBox,  2, 0, 1, 1)
        self.layout().addWidget(self.plotTypesCheckBoxes, 3, 0, 1, 1)
        self.layout().addWidget(self.plotButton,          4, 0, 1, 1)

    def updateData(self, index):
        self.dataset = self.datasets[index]

    def addRegression(self):
        formula = self.formulaLineEdit.text()

        if self.plotTypesCheckBoxes.checkBoxLabels[0].checkBox.checkState():
            self.analysisWidget.plotWidget.plotRegression(formula, self.window())

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class fitDistributionDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = fitDistributionWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "Fit distribution")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

#Widget for inputs for fitting/plotting distributions
class fitDistributionWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        #List of distributions user can plot
        self.distributions = ["Normal", "Uniform", "Poisson", "Binomial", "Exponential", "Geometric", "Gamma", "Beta"]

        #Dict of params for each distribution
        self.params = {"Normal":      ["mu", "sigma"],
                       "Uniform":     ["a",  "b"],
                       "Poisson":     ["lambda"],
                       "Binomial":    ["n", "p"],
                       "Exponential": ["lambda"],
                       "Geometric":   ["p"],
                       "Gamma":       ["alpha", "beta"],
                       "Beta":        ["alpha", "beta"]}

        self.selectDataComboBox       = QComboBox(self)
        self.selectXWidget            = cLabelComboBox(self, "x: ")
        self.selectDistributionWidget = cLabelComboBox(self, "Distribution: ", items = self.distributions)
        self.selectPDFCDF             = cRadioButtonLabelGroup(self, ["Plot PDF", "Plot CDF"], [1, 0], "vertical")
        self.methodSelectionComboBox  = cLabelComboBox(self, "Method: ", items = ["MOM", "MLE"])
        self.paramsWidget             = cDistributionParamsWidget(self, self.params[self.distributions[0]])
        self.plotButton               = QPushButton("Plot", self)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)
        self.selectDistributionWidget.comboBox.currentIndexChanged.connect(self.updateParamsWidget)

        self.updateData(0)

        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)
        self.selectDistributionWidget.comboBox.activated.connect(self.createPlotItem)
        self.selectPDFCDF.radioButtonGroup.buttonToggled.connect(self.createPlotItem)
        self.methodSelectionComboBox.comboBox.activated.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotDistribution)

        self.layout().addWidget(self.selectDataComboBox,       0, 0, 1, 1)
        self.layout().addWidget(self.selectXWidget,            1, 0, 1, 1)
        self.layout().addWidget(self.selectDistributionWidget, 2, 0, 1, 1)
        self.layout().addWidget(self.selectPDFCDF,             3, 0, 1, 1)
        self.layout().addWidget(self.methodSelectionComboBox,  4, 0, 1, 1)
        self.layout().addWidget(self.paramsWidget,             5, 0, 1, 1)
        self.layout().addWidget(self.plotButton,               6, 0, 1, 1)

    #Update widget containing distribution specific inputs
    def updateParamsWidget(self, index):
        self.layout().removeWidget(self.paramsWidget)
        self.paramsWidget.setParent(None)
        
        self.paramsWidget = cDistributionParamsWidget(self, self.params[self.distributions[index]])

        self.layout().addWidget(self.paramsWidget, 4, 0, 1, 1)

    #Update dataset
    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)

    #Create plot item as inputs are updated
    def createPlotItem(self):

        #Get data to fit distribution to
        x = self.dataset[self.selectXWidget.comboBox.currentText()]

        #Get distribution type and method of parameter estimation, i.e. MOM/MLE
        distribution = self.selectDistributionWidget.comboBox.currentText()
        method       = self.methodSelectionComboBox.comboBox.currentText()

        paramsWidget = self.paramsWidget

        #Dictionary for storing parameter values
        paramValsDict = {}

        #Initialise estimators for given data
        estimators = distributions(x)

        #Get dictionary of relevant info for estimators
        methodDict = estimators.methodDict

        #Construct dictionary of parameter values. If known, set value to given value, else None
        for i in range(paramsWidget.layout().count()):
            itemAt = paramsWidget.layout().itemAt(i)

            widgetAt = itemAt.widget()

            #`lambda` is a keyword
            param = widgetAt.label.text().replace("lambda", "lambdaVal")

            #Get whether "current" parameter is known or not
            known = widgetAt.knownRadioButtonLabel.radioButton.isChecked()

            #If it's known, set the value in the dictionary to the known value, otherwise None
            if known:
                value = float(widgetAt.valueLineEdit.text())
                
                paramValsDict[param] = value
            else:
                paramValsDict[param] = None

        try:

            #Get parameter values. E.g. if normal with known variance and unknown mean, then update the mean to estiamted value using given method
            paramVals = methodDict[distribution][method](**paramValsDict)

            #Continuous or discrete
            distType = methodDict[distribution]["type"]

            #Get x values dependent on distribution type
            if distType == "continuous":
                xPlot = np.linspace(min(x), max(x), 10000)
            elif distType == "discrete":
                xPlot = np.arange(min(x), max(x)+1).astype(int)

            #Set x values in dictionary
            paramVals["x"] = xPlot

            print("PDF", self.selectPDFCDF.radioButtonLabels[0].radioButton.isChecked())
            print("CDF", self.selectPDFCDF.radioButtonLabels[1].radioButton.isChecked())

            #Calculate y values
            if self.selectPDFCDF.radioButtonLabels[0].radioButton.isChecked():
                y = methodDict[distribution]["PDF"](**paramVals)
            else:
                y = methodDict[distribution]["CDF"](**paramVals)
        
            try:
                if distType == "continuous":
                    self.plotItem.setData(xPlot, y, "line")
                elif distType == "discrete":
                    self.plotItem.setData(xPlot, y, "scatter")
            except:
                if distType == "continuous":
                    self.plotItem = scatterOrLineItem(xPlot, y, "line")
                elif distType == "discrete":
                    self.plotItem = scatterOrLineItem(xPlot, y, "scatter")
            
            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except Exception:
            print(traceback.format_exc())
            
            self.plotButton.setEnabled(0)

    def plotDistribution(self):
        self.analysisWidget.plotWidget.plotDistribution(self.window())
        
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class KDEDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = KDEWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "KDE")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class KDEWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.kernels = ["Uniform",  "Triangular", "Epanechnikov", "Biweight", "Triweight", "Tricube",
                        "Gaussian", "Cosine",     "Logistic",     "Sigmoid",  "Silverman"]


        self.selectDataComboBox = QComboBox(self)
        self.selectXWidget      = cLabelComboBox(self, "x: ")
        self.selectKernelWidget = cLabelComboBox(self, "Kernel: ", items = self.kernels)
        self.bandwidthLineEdit  = cLabelLineEdit(self, "Bandwidth: ", "1")
        self.plotButton         = QPushButton("Plot", self)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)

        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)
        self.selectKernelWidget.comboBox.activated.connect(self.createPlotItem)
        self.bandwidthLineEdit.lineEdit.editingFinished.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotKDE)

        self.layout().addWidget(self.selectDataComboBox, 0, 0, 1, 1)
        self.layout().addWidget(self.selectXWidget,      1, 0, 1, 1)
        self.layout().addWidget(self.selectKernelWidget, 2, 0, 1, 1)
        self.layout().addWidget(self.bandwidthLineEdit,  3, 0, 1, 1)
        self.layout().addWidget(self.plotButton,         4, 0, 1, 1)

    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)

    def createPlotItem(self):
        x         = self.dataset[self.selectXWidget.comboBox.currentText()]
        kernel    = self.selectKernelWidget.comboBox.currentText()
        bandwidth = self.bandwidthLineEdit.lineEdit.text()

        allKernels = kernels(x, np.float64(bandwidth))

        kernelDict = {"Uniform":      allKernels.uniform,
                      "Triangular":   allKernels.triangular,
                      "Epanechnikov": allKernels.epanechnikov,
                      "Biweight":     allKernels.biweight,
                      "Triweight":    allKernels.triweight,
                      "Tricube":      allKernels.tricube,
                      "Gaussian":     allKernels.gaussian,
                      "Cosine":       allKernels.cosine,
                      "Logistic":     allKernels.logistic,
                      "Sigmoid":      allKernels.sigmoid,
                      "Silverman":    allKernels.silverman}

        xPlot = np.linspace(min(x), max(x), 1000)

        y = allKernels.KDE(xPlot, kernelDict[kernel])

        try:
            try:
                self.plotItem.setData(xPlot, y)
            except:
                self.plotItem = lineItem(xPlot, y)

            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()

        except:            
            self.plotButton.setEnabled(0)

    def plotKDE(self):
        self.analysisWidget.plotWidget.plotKDE(self.window())
        
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow

class ECDFDialog(cDialog):
    def __init__(self, parent):
        cDialog.__init__(self, parent)

        self.analysisItemWidget = ECDFWidget(self)
        self.analysisTabWidget  = analysisTabWidget(self, self.analysisItemWidget, "KDE")

        self.analysisItemWidget.createPlotItem()

        self.layout().addWidget(self.analysisTabWidget)

    @property
    def analysisWidget(self):
        return self.parent().window().analysisWidget

class ECDFWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.selectDataComboBox = QComboBox(self)
        self.selectXWidget      = cLabelComboBox(self, "x: ")
        self.plotButton         = QPushButton("Plot", self)

        self.datasets     = self.mainWindow.datasets.datasets
        self.datasetNames = self.mainWindow.datasets.datasetNames

        self.selectDataComboBox.addItems(self.datasetNames)

        self.selectDataComboBox.currentIndexChanged.connect(self.updateData)

        self.updateData(0)

        self.selectDataComboBox.activated.connect(self.createPlotItem)
        self.selectXWidget.comboBox.activated.connect(self.createPlotItem)

        self.plotButton.clicked.connect(self.plotECDF)

        self.layout().addWidget(self.selectDataComboBox, 0, 0, 1, 1)
        self.layout().addWidget(self.selectXWidget,      1, 0, 1, 1)
        self.layout().addWidget(self.plotButton,         2, 0, 1, 1)

    def updateData(self, index):
        self.dataset = self.datasets[index]

        self.selectXWidget.comboBox.clear()

        self.selectXWidget.comboBox.addItems(self.dataset.columns)

    def createPlotItem(self):
        x = np.sort(self.dataset[self.selectXWidget.comboBox.currentText()])

        xPlot = [x[i//2] for i in range(1, len(x)*2 - 1)]

        y = [len(x[x <= i])/len(x) for i in x]

        yPlot = [y[i//2] for i in range(len(y)*2)]

        xPlot = np.append(xPlot, xPlot[-1])
        yPlot = np.array(yPlot[:-1])

        try:
            try:
                self.plotItem.setData(xPlot, yPlot)
            except Exception as e:
                print("inner exception", e)
                
                self.plotItem = lineItem(xPlot, yPlot)

            self.plotButton.setEnabled(1)
            
            self.window().analysisTabWidget.settingsWidget.setPlotItem()
        except:
            self.plotButton.setEnabled(0)

    def plotECDF(self):
        self.analysisWidget.plotWidget.plotECDF(self.window())
        
        self.window().analysisTabWidget.settingsWidget.updatePlotItem()

        self.window().hide()

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def mainWindow(self):
        return self.window().mainWindow
