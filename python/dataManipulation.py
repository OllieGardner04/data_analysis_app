from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pandas as pd
import numpy  as np

import sys

from abstractDragArea import abstractDragArea

from cWidgets import *

class dataManipulationDialog(cDialog):
    def __init__(self, parent, dataset, index):
        cDialog.__init__(self, parent, 2/3, 1/2)

        self.setLayout(QHBoxLayout())

        self.dataManipulationWidget = dataManipulationWidget(self, dataset, index)

        self.layout().addWidget(self.dataManipulationWidget)

class dataManipulationWidget(QWidget):
    def __init__(self, parent, dataset, index):
        QWidget.__init__(self, parent)

        self.dataset = dataset
        self.index   = index

        self.originalDataset = dataset

        self.setLayout(QGridLayout())

        self.initUI()

        self.updateTable(self.dataset)

    def initUI(self):
        self.dataTable           = cDataTable(self, self.dataset)
        self.transformScrollArea = transformScrollArea(self)
        self.addTransformButton  = QPushButton(self)

        self.okButton     = QPushButton("OK",     self)
        self.cancelButton = QPushButton("Cancel", self)

        self.okButton.clicked.connect(self.submitInput)
        self.cancelButton.clicked.connect(self.cancelInput)

        self.addTransformButton.setText("Add transform")
        self.addTransformButton.clicked.connect(self.addTransform)

        self.layout().addWidget(self.dataTable,           0, 0, 2, 2)
        self.layout().addWidget(self.transformScrollArea, 0, 2, 1, 1)
        self.layout().addWidget(self.addTransformButton,  1, 2, 1, 1)

        self.layout().addWidget(self.okButton,     4, 0, 1, 1)
        self.layout().addWidget(self.cancelButton, 4, 1, 1, 1)

    def setData(self):
        self.dtypes = self.dataset.dtypes
        
        self.tempData = pd.DataFrame(columns = self.dataset.columns,
                                     index   = self.dataset.index)

        for row in range(len(self.dataset.index)):
            for col in range(len(self.dataset.columns)):
                self.tempData.iloc[row, col] = self.dataTable.item(row, col).data(0)

        self.tempData = self.tempData.astype(self.dtypes)

    def submitInput(self):
        self.dtypes = self.dataset.dtypes
        
        self.dataset = pd.DataFrame(columns = self.dataset.columns,
                                    index   = self.dataset.index)
        
        for row in range(len(self.dataset.index)):
            for col in range(len(self.dataset.columns)):
                self.dataset.iloc[row, col] = self.dataTable.item(row, col).data(0)

        self.dataset = self.dataset.astype(self.dtypes)

        self.window().parent().updateDataset(self.dataset, self.index)

        self.window().hide()

    def cancelInput(self):
        for row in range(len(self.dataset.index)):
            for col in range(len(self.dataset.columns)):
                self.dataTable.setItem(row, col, QTableWidgetItem(str(self.tempData.iloc[row, col])))

        self.window().hide()

    def updateTable(self, dataset):
        rows = len(dataset.index)
        cols = len(dataset.columns)

        self.dataTable.setRowCount(rows)
        self.dataTable.setColumnCount(cols)

        self.dataTable.setHorizontalHeaderLabels(dataset.columns)

        for row in range(rows):
            for col in range(cols):
                self.dataTable.setItem(row, col, QTableWidgetItem(str(dataset.iloc[row, col])))

    def updateData(self):
        df = self.originalDataset

        transforms = []

        for i in range(self.transformsWidget.layout().count()):
            itemAt = self.transformsWidget.layout().itemAt(i)

            widgetAt = itemAt.widget()

            tWidget = widgetAt.tWidget
            
            df = tWidget.updateDataset(df)

        self.dataset = df

        self.updateTable(df)

    def addTransform(self):
        self.transformScrollArea.addTransformsWidget.addTransform()

    def deleteTransform(self, transformWidget):
        self.transformScrollArea.addTransformsWidget.layout().removeWidget(transformWidget)

        self.updateData()

        self.dtypes = self.dataset.dtypes
        
        self.dataset = pd.DataFrame(columns = self.dataset.columns,
                                    index   = self.dataset.index)
        
        for row in range(len(self.dataset.index)):
            for col in range(len(self.dataset.columns)):
                self.dataset.iloc[row, col] = self.dataTable.item(row, col).data(0)

        self.dataset = self.dataset.astype(self.dtypes)

    @property
    def transformsWidget(self):
        return self.transformScrollArea.addTransformsWidget

class transformScrollArea(QScrollArea):
    def __init__(self, parent):
        QScrollArea.__init__(self, parent)

        self.setWidgetResizable(True)

        self.addTransformsWidget = addTransformsWidget(self)

        self.setWidget(self.addTransformsWidget)

    def sizeHint(self):
        return QSize(750, 0)

class addTransformsWidget(abstractDragArea):
    def __init__(self, parent):
        abstractDragArea.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.layout().setAlignment(Qt.AlignTop)

    def addTransform(self):
        transform = transformWidget(self)
        
        self.layout().addWidget(transform)
        
class transformWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.transforms = ["Filter", "Select", "Melt", "Pivot"]#, "Drop"]

        self.initUI()

    def initUI(self):
        self.selectTransformComboBox = QComboBox(self)

        self.selectTransformComboBox.addItems(self.transforms)

        self.selectTransformComboBox.currentIndexChanged.connect(self.updateTransformWidget)

        self.layout().addWidget(self.selectTransformComboBox)

        self.updateTransformWidget(0)

        self.deleteButton = QPushButton(self)

        self.deleteButton.setText("Delete")
        self.deleteButton.clicked.connect(self.delete)

        self.layout().addWidget(self.deleteButton)

    def delete(self):
        self.dataManipulationWidget.deleteTransform(self)

    def updateTransformWidget(self, index):
        transform = self.transforms[index]

        if transform == "Filter":   self.tWidget = filterWidget(self)
        elif transform == "Select": self.tWidget = selectWidget(self)
        elif transform == "Melt":   self.tWidget = meltWidget(self)
##        elif transform == "Drop":   self.tWidget = dropWidget(self)

        if self.layout().count() == 3:
            self.layout().itemAt(1).widget().deleteLater()

        self.layout().insertWidget(1, self.tWidget)

    @property
    def dataManipulationWidget(self):
        return self.window().dataManipulationWidget

class abstractTransformWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

    @property
    def dataManipulationWidget(self):
        return self.window().dataManipulationWidget

    @property
    def dataset(self):
        return self.dataManipulationWidget.dataset

class filterWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.ops = ["=", "≠", ">", "≥", "<", "≤"]

        self.opsMap = {"=":  lambda x, y: x == y,
                       "≠":  lambda x, y: x != y,
                       ">":  lambda x, y: x >  y,
                       "≥":  lambda x, y: x >= y,
                       "<":  lambda x, y: x <  y,
                       "≤":  lambda x, y: x <= y}

        self.initUI()

    def initUI(self):
        self.columnComboBox = QComboBox(self)
        self.opsComboBox    = QComboBox(self)
        self.valueLineEdit  = QLineEdit(self)

        self.columnComboBox.addItems(self.dataset.columns)
        self.opsComboBox.addItems(self.ops)

        self.columnComboBox.currentTextChanged.connect(self.dataManipulationWidget.updateData)
        self.opsComboBox.currentTextChanged.connect(self.dataManipulationWidget.updateData)
        self.valueLineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)

        self.layout().insertWidget(0, self.valueLineEdit)
        self.layout().insertWidget(0, self.opsComboBox)
        self.layout().insertWidget(0, self.columnComboBox)

    def updateDataset(self, dataset):
        column = self.columnComboBox.currentText()
        op     = self.opsComboBox.currentText()
        value  = self.valueLineEdit.text()

        if value == "": return dataset
        if dataset[column].dtype.kind in "iufc" and not self.isNumeric(value)[0]: return dataset
        if dataset[column].dtype.kind not in "iufc" and self.isNumeric(value)[0]: return dataset

        operation = self.opsMap[op]

        if self.isNumeric(value)[0]: value = self.isNumeric(value)[1]

        dfFiltered = dataset.loc[operation(dataset[column], value)]

        return dfFiltered

    def isNumeric(self, n):
        try:
            x = float(n)
        except ValueError:
            try:
                x = complex(n)
            except ValueError:
                return (False, None)

        return (True, x)

class selectWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.checkBoxes = []

        for i in self.dataset.columns:
            checkBox = QCheckBox(self)

            checkBox.setText(i)
            checkBox.setChecked(2)

            checkBox.stateChanged.connect(lambda checked, i=i: self.dataManipulationWidget.updateData())

            self.checkBoxes.append(checkBox)

            self.layout().addWidget(checkBox)

    def updateDataset(self, dataset):
        columns = []
        
        for i in self.checkBoxes:
            if i.checkState():
                columns.append(i.text())

        dfSelected = dataset[columns]

        return dfSelected

class meltWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.lineEditsWidget = QWidget(self)

        self.lineEditsWidget.setLayout(QVBoxLayout())
        
        self.IDVars    = cLabelLineEdit(self, "ID vars (opt.): ")
        self.valueVars = cLabelLineEdit(self, "Value vars (opt.): ")
        self.varName   = cLabelLineEdit(self, "Var name (opt.): ")
        self.valueName = cLabelLineEdit(self, "Value name: ")

        self.lineEditsWidget.layout().addWidget(self.IDVars)
        self.lineEditsWidget.layout().addWidget(self.valueVars)
        self.lineEditsWidget.layout().addWidget(self.varName)
        self.lineEditsWidget.layout().addWidget(self.valueName)

        self.IDVars.lineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)
        self.valueVars.lineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)
        self.varName.lineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)
        self.valueName.lineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)

        self.layout().addWidget(self.lineEditsWidget)

    def updateDataset(self, dataset):
        IDVars    = self.IDVars.lineEdit.text().split(", ")
        valueVars = self.valueVars.lineEdit.text().split(", ")
        varName   = self.varName.lineEdit.text().split(", ")
        valueName = self.valueName.lineEdit.text()

        if valueName == "": return

        if IDVars == [""]:    IDVars    = None
        if valueVars == [""]: valueVars = None
        if varName == [""]:   varName   = None
        
        dfMelted = dataset.melt(id_vars    = IDVars,
                                value_vars = valueVars,
                                var_name   = varName,
                                value_name = valueName)

        return dfMelted

##class dropWidget(abstractTransformWidget):
##    def __init__(self, parent):
##        abstractTransformWidget.__init__(self, parent)
##
##        self.ops = ["=", "≠", ">", "≥", "<", "≤", "NA"]
##
##        self.opsMap = {"=":  lambda x, y: x == y,
##                       "≠":  lambda x, y: x != y,
##                       ">":  lambda x, y: x >  y,
##                       "≥":  lambda x, y: x >= y,
##                       "<":  lambda x, y: x <  y,
##                       "≤":  lambda x, y: x <= y,
##                       "NA": lambda x, y: x.isna()}
##
##        self.initUI()
##
##    def initUI(self):
##        self.columnComboBox = QComboBox(self)
##        self.opsComboBox    = QComboBox(self)
##        self.valueLineEdit  = QLineEdit(self)
##
##        self.columnComboBox.addItems(self.dataset.columns)
##        self.opsComboBox.addItems(self.ops)
##
##        self.columnComboBox.currentTextChanged.connect(self.dataManipulationWidget.updateData)
##        self.opsComboBox.currentTextChanged.connect(self.dataManipulationWidget.updateData)
##        self.valueLineEdit.editingFinished.connect(self.dataManipulationWidget.updateData)
##
##        self.layout().insertWidget(0, self.valueLineEdit)
##        self.layout().insertWidget(0, self.opsComboBox)
##        self.layout().insertWidget(0, self.columnComboBox)
##
##    def updateDataset(self, dataset):
##        column = self.columnComboBox.currentText()
##        op     = self.opsComboBox.currentText()
##        value  = self.valueLineEdit.text()
##
##        if op == "NA": self.valueLineEdit.hide()
##        else:          self.valueLineEdit.show()
##
##        if op != "NA":
##            if value == "": return dataset
##            if dataset[column].dtype.kind in "iufc" and not self.isNumeric(value)[0]: return dataset
##            if dataset[column].dtype.kind not in "iufc" and self.isNumeric(value)[0]: return dataset
##
##        operation = self.opsMap[op]
##
##        if self.isNumeric(value)[0]: value = self.isNumeric(value)[1]
##
##        print(dataset.loc[operation(dataset[column], value)])
##
##        dfFiltered = dataset.drop(dataset.loc[operation(dataset[column], value)].index)
##
##        return dfFiltered
##
##    def isNumeric(self, n):
##        try:
##            x = float(n)
##        except ValueError:
##            try:
##                x = complex(n)
##            except ValueError:
##                return (False, None)
##
##        return (True, x)
