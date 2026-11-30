from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg
import numpy     as np

import re

from abstractDragArea import abstractDragArea
from analysisSettings import analysisSettingsDialog

from cPlotItems   import *
from calculations import *

class analysisPlotWidget(abstractDragArea):
    def __init__(self, parent):
        abstractDragArea.__init__(self, parent)

        self.layoutList = []

        self.setLayout(QGridLayout())

        self.rowShift = 0
        self.colShift = 0

        self.addRowButton = QPushButton("+", self)
        self.addColButton = QPushButton("+", self)
        self.settingsButton = QPushButton("⚙", self)

        self.analysisSettingsDialog = analysisSettingsDialog(self)

        self.addRowButton.setSizePolicy(QSizePolicy(QSizePolicy.Expanding,
                                                    QSizePolicy.Minimum))
        self.addColButton.setSizePolicy(QSizePolicy(QSizePolicy.Minimum,
                                                    QSizePolicy.Expanding))
        self.settingsButton.setSizePolicy(QSizePolicy(QSizePolicy.Minimum,
                                                      QSizePolicy.Minimum))

        self.addRowButton.clicked.connect(self.addRow)
        self.addColButton.clicked.connect(self.addCol)
        self.settingsButton.clicked.connect(self.showSettingsWidget)

        self.addRowButton.hide()
        self.addColButton.hide()

        self.addPlot(None)

    @property
    def analysisWidget(self):
        return self.window().analysisWidget

    @property
    def image(self):
        self.unhighlightAll()
        
        self.removeButtons()

        grab = self.grab()

        self.addButtons()

        return grab

    def showSettingsWidget(self):
        self.analysisSettingsDialog.analysisSettingsWidget.setValues()
        self.analysisSettingsDialog.show()
    
    def addPlots(self, plotItems):            
        for i in plotItems:
            self.addPlot(i, len(plotItems))

    def addToItemSelected(self, plotItem):
        plotItem.addToPlotWidget(self.itemSelected)

    def removeButtons(self):
        self.layout().removeWidget(self.addRowButton)
        self.layout().removeWidget(self.addColButton)
        self.layout().removeWidget(self.settingsButton)

    def addButtons(self):
        self.nRow = self.layout().rowCount()
        self.nCol = self.layout().columnCount()

        self.layout().addWidget(self.addRowButton, self.nRow-self.colShift, 0, 1, self.nCol-self.rowShift)        
        self.layout().addWidget(self.addColButton, 0, self.nCol-self.rowShift, self.nRow-self.colShift, 1)#

        self.layout().addWidget(self.settingsButton, self.nRow-self.colShift, self.nCol-self.rowShift, 1, 1)

    def addRow(self):
        self.removeButtons()

        self.rowShift = 1
        self.colShift = 0
        
        self.nRow = self.layout().rowCount()
        self.nCol = self.layout().columnCount()

        for i in range(self.nCol-1):
            self.layout().addWidget(plotInWidget(self), self.nRow-1, i)

        self.addButtons()

    def addCol(self):
        self.removeButtons()

        self.rowShift = 0
        self.colShift = 1
        
        self.nRow = self.layout().rowCount()
        self.nCol = self.layout().columnCount()

        for i in range(self.nRow-1):
            self.layout().addWidget(plotInWidget(self), i, self.nCol-1)
            
        self.addButtons()

    def addPlot(self, plotItem, nPlotItems = 1):
        self.nRow = self.layout().rowCount()
        self.nCol = self.layout().columnCount()

        self.nWidget = self.layout().count()

        if self.nRow <= 2 and self.nCol <= 2 and nPlotItems == 1:
            if self.nWidget == 0: #Occurs once
                self.plotInWidget = plotInWidget(self, plotItem, False)

##                if plotItem != None: self.analysisWidget.plotsList.append(self.plotInWidget)
                    
                self.layout().addWidget(self.plotInWidget, 0, 0)

                self.nWidget += 1

##                self.layout().addWidget(self.addRowButton, 1, 0)
##                self.layout().addWidget(self.addColButton, 0, 1)
                self.layout().addWidget(self.settingsButton, 1, 1)
            else:
                plotInWidgetAt00 = self.layout().itemAt(0).widget().plotWidget

                plotItem.addToPlotWidget(plotInWidgetAt00)

            return

        self.layoutList = [[] for col in range(self.nRow)]

        for row in range(self.nRow):
            for col in range(self.nCol):
                itemAt = self.layout().itemAtPosition(row, col)

                if itemAt:
                    self.layoutList[row].append(".")

        rowLens = [len(i) for i in self.layoutList]
        colLens = [0 for i in range(self.nCol)]

        for i in range(self.nRow):
            for j in range(len(self.layoutList[i])):
                colLens[j] += 1

        for i in range(colLens.count(0)):
            colLens.remove(0)
        
        if self.nRow == self.nCol:
            if self.nWidget == self.nRow * self.nCol:
                row = 0
                col = rowLens[0]

            elif rowLens[-1] < rowLens[0]:
                row = colLens[0] - 1
                col = rowLens[-1]

        elif self.nRow < self.nCol:
            if colLens[-1] == colLens[0]:
                row = colLens[0]
                col = 0

            elif colLens[-1] < colLens[0]:
                row = colLens[-1]
                col = rowLens[0] - 1

        #IGNORE FOR NOW
        if self.analysisWidget.plotSelected == None and nPlotItems > 1:
            self.plotInWidget = plotInWidget(self, plotItem)

            self.analysisWidget.plotsList.append(self.plotInWidget)
                
            self.layout().addWidget(self.plotInWidget, row, col) #Needs testing, as add row/col buttons don't do anything yet

            self.nWidget += 1

        else:
            plotItem.addToPlotWidget(self.analysisWidget.plotSelected.plotWidget)

    #Function to determine whether or not the plotItem already exists
    def exists(self, plotItemDialog):
        for i in self.analysisWidget.plotItemsList:
            if i.plotItemDialog == plotItemDialog:
                self.plotItem      = i.plotItem
                self.plotItemLabel = i.plotItemLabel
                
                return True

        return False

    def plotScatter(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        #Get widget containing all plot scatter info
        widget = plotItemDialog.analysisItemWidget

        #Get names of X and Y series
        xName = widget.selectXWidget.comboBox.currentText()
        yName = widget.selectYWidget.comboBox.currentText()

        #Get name of dataset
        datasetName = widget.selectDataComboBox.currentText()

        #Create label
        text = f"Scatter. x = {xName}. y = {yName}. Data = {datasetName}"

##        x = widget.dataset[widget.selectXWidget.comboBox.currentText()]
##        y = widget.dataset[widget.selectYWidget.comboBox.currentText()]

        if exists:
            #Update plotItem
            widget.createPlotItem() #self.plotItem.setData(x, y)
            
            self.plotItemLabel.setText(text)
            
        else:
            self.scatter = widget.plotItem
            
            self.addPlot(self.scatter)

            self.analysisWidget.plotItems.addPlotItem(self.scatter, plotItemDialog, text)

    def plotBar(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        print("ANALYSISWIDGET PLOTBAR")

        #Get widget containing all plot scatter info
        widget = plotItemDialog.analysisItemWidget

        xName      = widget.selectXWidget.comboBox.currentText()
        heightName = widget.selectHeightWidget.comboBox.currentText()
        isGrouped  = widget.isGroupedButton.checkBox.checkState()
        group      = widget.selectGroupWidget.comboBox.currentText()
        
        if isGrouped:
            groupName = group
        else:
            pass#df["groups"] = None

        datasetName = widget.selectDataComboBox.currentText()

        text = f"Bar graph. x = {xName}, height = {heightName}"

        if isGrouped: text += f", group = {groupName}"

        text += f". Data = {datasetName}"

##        df = widget.df

##        print("analysisplotwidget", df)

        if exists:
            widget.createPlotItem() #self.plotItem.setData(df, 1)

            self.plotItemLabel.setText(text)
        else:
            self.bar = widget.plotItem #groupedBarGraphItem(df, 1)

            self.addPlot(self.bar)

            self.analysisWidget.plotItems.addPlotItem(self.bar, plotItemDialog, text)

    def plotHistogram(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        widget = plotItemDialog.analysisItemWidget

        xName = widget.selectXWidget.comboBox.currentText()

        datasetName = widget.selectDataComboBox.currentText()

        text = f"Histogram. x = {xName}. Data = {datasetName}"

        if exists:
            widget.createPlotItem() #self.plotItem.setData(x0 = binEdges[:-1], height = hist, width = binEdges[1] - binEdges[0])

            self.plotItemLabel.setText(text)
            
        else:
            self.histogram = widget.plotItem#barGraphItem(x = binEdges[:-1], height = hist, width = binEdges[1] - binEdges[0])#pg.BarGraphItem(x0 = binEdges[:-1], height = hist, width = binEdges[1] - binEdges[0])

            self.addPlot(self.histogram)

            self.analysisWidget.plotItems.addPlotItem(self.histogram, plotItemDialog, text)

    def plotLine(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        widget = plotItemDialog.analysisItemWidget

        xName = widget.selectXWidget.comboBox.currentText()
        yName = widget.selectYWidget.comboBox.currentText()

        datasetName = widget.selectDataComboBox.currentText()

        text = f"Line plot. x = {xName}. y = {yName}. Data = {datasetName}"

        if exists:
            widget.createPlotItem() #self.plotItem.setData(x = x, y = y)

            self.plotItemLabel.setText(text)

        else:
            self.line = widget.plotItem

            self.addPlot(self.line)

            self.analysisWidget.plotItems.addPlotItem(self.line, plotItemDialog, text)

    def plotRegression(self, formula, plotItemDialog): #needs renaming
        exists = self.exists(plotItemDialog)

        showPoints = plotItemDialog.analysisItemWidget.showPointsCheckBox.checkBox.checkState()

        datasetIndex = plotItemDialog.analysisItemWidget.selectDataComboBox.currentIndex()
        dataset      = plotItemDialog.mainWindow.datasets.datasets[datasetIndex]

        formulaWrong = self.isRegressionFormulaWrong(formula, dataset)

        designMat = []

        if formulaWrong:
            errorMessage = QErrorMessage()

            errorMessage.showMessage("Invalid formula")

            errorMessage.exec_()

            return

        response    = formula.split("=")[0].strip()
        explanatory = formula.split("=")[1]

        explanatorySplit = explanatory.split("+")

        varStrings = []

        for i in explanatorySplit:
            variable = i.strip()

            varStrings.append(variable)

            if "*" in variable:
                variables = variable.split("*")

                product = dataset[variables[0].strip()]

                for j in variables[1:]: product *= self.dataset[j.strip()]

                designMat.append(product.tolist())

            else:
                designMat.append(dataset[variable].tolist())

        X = np.matrix(designMat, dtype=np.float64)
        Y = np.matrix(dataset[response].tolist()).T

        X = np.insert(X, 0, [[1]], axis=0).T

        XTX = np.matmul(X.T, X)
        XTY = np.matmul(X.T, Y)

        beta = np.matmul(XTX.I, XTY)

        plots = []

        for i in range(len(varStrings)):
            x = np.matrix(dataset[varStrings[i]])
            x = np.insert(x, 0, [[1]], axis=0).T
            
            xTx = np.matmul(x.T, x)
            xTY = np.matmul(x.T, Y)

            beta = np.matmul(xTx.I, xTY)
            
            pred = np.matmul(x, beta).T.tolist()[0]

            x = x[:, 1].T.tolist()[0]
            y = Y.T.tolist()[0]
            
            if showPoints: plot = scatterLineItem(x, y, x, pred)
            else:          plot = lineItem(x, pred)

            plots.append(plot)

        self.addPlots(plots)

        for i in range(len(plots)):
            self.analysisWidget.plotItems.addPlotItem(plots[i], plotItemDialog, "RegPlot_" + str(i))

    def isRegressionFormulaWrong(self, formula, dataset):
        formulaWrong = False

        if formula.count("=") != 1: formulaWrong = True

        variables = re.split("\\+|\\*|=", formula)

        for i in variables:
            if i.strip() not in dataset.columns: formulaWrong = True

        first = formula.split("=")[0].strip()

        if "+" in first or "*" in first: formulaWrong = True

        return formulaWrong

    def plotDistribution(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        widget = plotItemDialog.analysisItemWidget

        xName        = widget.selectXWidget.comboBox.currentText()
        datasetName  = widget.selectDataComboBox.currentText()
        distribution = widget.selectDistributionWidget.comboBox.currentText()
        method       = widget.methodSelectionComboBox.comboBox.currentText()

        text = f"{distribution} distribution, fitted to {datasetName}.{xName} using {method}"

        x = widget.dataset[widget.selectXWidget.comboBox.currentText()]

        if exists:
            widget.createPlotItem()#self.plotItem.setData(xPlot, y)

            self.plotItemLabel.setText(text)
        else:
            self.distributionPlot = widget.plotItem

            self.addPlot(self.distributionPlot)

            self.analysisWidget.plotItems.addPlotItem(self.distributionPlot, plotItemDialog, text)

    def plotKDE(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        widget = plotItemDialog.analysisItemWidget

        xName       = widget.selectXWidget.comboBox.currentText()
        datasetName = widget.selectDataComboBox.currentText()
        kernel      = widget.selectKernelWidget.comboBox.currentText()
        bandwidth   = widget.bandwidthLineEdit.lineEdit.text()

        text = f"{kernel} KDE, h = {bandwidth}, data = {datasetName}.{xName}"

        if exists:
            widget.createPlotItem() #self.plotItem.setData(xPlot, y)

            self.plotItemLabel.setText(text)
        else:
            self.KDEPlot = widget.plotItem

            self.addPlot(self.KDEPlot)

            self.analysisWidget.plotItems.addPlotItem(self.KDEPlot, plotItemDialog, text)

    def plotECDF(self, plotItemDialog):
        exists = self.exists(plotItemDialog)

        widget = plotItemDialog.analysisItemWidget

        xName       = widget.selectXWidget.comboBox.currentText()
        datasetName = widget.selectDataComboBox.currentText()

        text = f"ECDF, data = {datasetName}.{xName}"

        if exists:
            self.plotItemLabel.setText(text)
        else:
            self.ECDFPlot = widget.plotItem

            self.addPlot(self.ECDFPlot)

            self.analysisWidget.plotItems.addPlotItem(self.ECDFPlot, plotItemDialog, text)
            
    def unhighlightAll(self):
        for i in self.analysisWidget.plotsList:
            i.setStyleSheet(self.styleSheet() + "QWidget#plotInWidget {border: 1px solid #455364}")

class plotInWidget(QWidget):
    def __init__(self, parent, plotItem = None, showDeleteButton = True):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())
        self.setAttribute(Qt.WA_StyledBackground)
        self.setObjectName("plotInWidget")

        self.setSizePolicy(QSizePolicy.Minimum,
                           QSizePolicy.Minimum)

        self.selected = 1

        self.plotWidget   = pg.PlotWidget()

        self.contextMenu = self.plotWidget.getMenu()

        self.plotItem = plotItem

        if self.plotItem: self.plotItem.addToPlotWidget(self.plotWidget)

        self.layout().setRowStretch(0, 0)
        self.layout().setRowStretch(1, 0)
        self.layout().setRowStretch(2, 1)

        self.layout().setColumnStretch(0, 0)
        self.layout().setColumnStretch(1, 0)
        self.layout().setColumnStretch(2, 1)

        self.layout().addWidget(self.plotWidget,   1, 1, 2, 2)

        if showDeleteButton:  
            self.deleteButton = QPushButton(self)

            pixmap = QPixmap(r"D:\Programming\dataApp\2\themes\qdarkstyle\dark\rc\checkbox_indeterminate_pressed.png")
            pixmap = self.recolor(pixmap, QColor(255, 0, 0))

            icon = QIcon(pixmap)

            self.deleteButton.setIcon(icon)

            self.deleteButton.clicked.connect(self.delete)
            
            self.layout().addWidget(self.deleteButton, 0, 0, 2, 2)

    def mousePressEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            modifiers = QApplication.keyboardModifiers()

            if modifiers == Qt.ShiftModifier:
                self.parent().analysisWidget.plotSelected = None
                
                for i in self.parent().analysisWidget.plotsList:
                    i.setStyleSheet(self.styleSheet().replace("QWidget#plotInWidget {border: 1px solid limegreen}",
                                                              "QWidget#plotInWidget {border: 1px solid #455364}"))

                self.setStyleSheet(self.styleSheet().replace("QWidget#plotInWidget {border: 1px solid limegreen}",
                                                             "QWidget#plotInWidget {border: 1px solid #455364}"))

                if self.selected % 2:
                    self.setStyleSheet(self.styleSheet() + "QWidget#plotInWidget {border: 1px solid limegreen}")

                    self.parent().analysisWidget.plotSelected = self

                self.selected += 1

    def recolor(self, pixmap, color):
        effect = QGraphicsColorizeEffect()

        effect.setColor(color)
        effect.setStrength(1)

        label = QLabel()

        label.setStyleSheet("background-color: transparent")
        
        label.setPixmap(pixmap)
        label.setGraphicsEffect(effect)

        return label.grab()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_H:
            self.plotWidget.autoRange()

    def delete(self):
##        self.parent().nWidget -= 1
##
##        print(self.parent().nWidget)
        
        self.setParent(None)
