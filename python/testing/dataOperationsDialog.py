from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pandas as pd

import sys

from abstractDragArea import abstractDragArea

class dataOpsDialog(QDialog):
    def __init__(self, parent = None):
        QDialog.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.dataOpsWidget = dataOpsWidget(self)

        self.layout().addWidget(self.dataOpsWidget)

class dataOpsWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.initUI()

    def initUI(self):
        self.selectDatasetButton = QPushButton(self)
        self.dataTablesWidget    = dataTablesWidget(self)
        self.opsScrollArea       = opsScrollArea(self)
        self.addOpButton         = QPushButton(self)

        self.selectDatasetButton.setText("Select dataset")
        self.selectDatasetButton.clicked.connect(self.selectDataset)

        self.addOpButton.setText("Add operation")
        self.addOpButton.clicked.connect(self.opsScrollArea.opsDragArea.addOp)

        self.layout().addWidget(self.selectDatasetButton)
        self.layout().addWidget(self.dataTablesWidget)
        self.layout().addWidget(self.opsScrollArea)
        self.layout().addWidget(self.addOpButton)

    def selectDataset(self):
        file = QFileDialog.getOpenFileName(self, "Open file", "../../../../../Year 3/Money/", "Data files (*.csv *.xlsx *.xls)")

        filePath = file[0]

        fileType = filePath[filePath.rfind("."):]
        fileName = filePath[filePath.rfind("/") + 1:filePath.rfind(".")]

        if fileType == ".csv":                          self.originalDatasets = [pd.read_csv(filePath)]
        elif fileType == ".xlsx" or fileType == ".xls": self.originalDatasets = [pd.read_excel(filePath)]
        else:                                           self.originalDatasets = None

        self.datasets = self.originalDatasets.copy()

        self.dataTablesWidget.setTables(self.datasets)

    def updateData(self):
        dfs = [df.copy() for df in self.originalDatasets]

        newDfs = []

        for n, df in enumerate(dfs):
            for i in range(self.opsScrollArea.opsDragArea.layout().count()):
                widgetAt = self.opsScrollArea.opsDragArea.layout().itemAt(i).widget()

                opWidget = widgetAt.opWidget

                df = opWidget.updateDataset(df)

                if isinstance(df, list):
                    newDfs.extend(df)

                    break

            else:
                newDfs.append(df)
                
        self.datasets = newDfs

        self.dataTablesWidget.setTables(newDfs)

class dataTablesWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.tableWidgets = []

    def setTables(self, datasets):        
        for i in range(self.layout().count()):
            self.layout().removeWidget(self.layout().itemAt(i).widget())

        self.tableWidgets = []
            
        for df in datasets:
            tableWidget = QTableWidget(self)

            rows = len(df.index)
            cols = len(df.columns)

            tableWidget.setRowCount(rows)
            tableWidget.setColumnCount(cols)

            tableWidget.setHorizontalHeaderLabels(df.columns)

            for row in range(rows):
                for col in range(cols):
                    tableWidget.setItem(row, col, QTableWidgetItem(str(df.iloc[row, col])))

            self.tableWidgets.append(tableWidget)

            self.layout().addWidget(tableWidget)

class opsScrollArea(QScrollArea):
    def __init__(self, parent):
        QScrollArea.__init__(self, parent)

        self.setWidgetResizable(True)

        self.opsDragArea = opsDragArea(self)

        self.setWidget(self.opsDragArea)

class opsDragArea(abstractDragArea):
    def __init__(self, parent):
        abstractDragArea.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.layout().setAlignment(Qt.AlignTop)

    def addOp(self):
        op = opWidget(self)

        self.layout().addWidget(op)

class opWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.ops = ["Sort", "Filter", "Select", "Group by"]

        self.initUI()

    def initUI(self):
        self.opComboBox = QComboBox(self)

        self.opComboBox.addItems(self.ops)

        self.opComboBox.currentIndexChanged.connect(self.updateOpWidget)

        self.layout().addWidget(self.opComboBox)

        self.updateOpWidget()

    def updateOpWidget(self, index = 0):
        op = self.ops[index]

        if   op == "Sort":     self.opWidget = sortWidget(self)
        elif op == "Filter":   self.opWidget = filterWidget(self)
        elif op == "Select":   self.opWidget = selectWidget(self)
        elif op == "Group by": self.opWidget = groupByWidget(self)

        if self.layout().count() == 2:
            self.layout().removeWidget(self.layout().itemAt(1).widget())

        self.layout().addWidget(self.opWidget)

class abstractOpWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

    @property
    def dataOpsWidget(self):
        return self.window().dataOpsWidget
    
    @property
    def datasets(self):
        return self.dataOpsWidget.datasets

class sortWidget(abstractOpWidget):
    def __init__(self, parent):
        abstractOpWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.columnsComboBox = QComboBox(self)
        self.orderComboBox   = QComboBox(self)

        self.columnsComboBox.addItems(self.datasets[0].columns)
        self.orderComboBox.addItems(["Ascending", "Descending"])

        self.columnsComboBox.currentTextChanged.connect(self.dataOpsWidget.updateData)
        self.orderComboBox.currentTextChanged.connect(self.dataOpsWidget.updateData)

        self.layout().addWidget(self.columnsComboBox)
        self.layout().addWidget(self.orderComboBox)

    def updateDataset(self, dataset):
        column = self.columnsComboBox.currentText()
        order  = self.orderComboBox.currentText()

        if column == "Index": dfSorted = dataset.sort_index(ascending = (order == "Ascending"))
        else:                 dfSorted = dataset.sort_values(by = [column], ascending = (order == "Ascending"))

        return dfSorted

class filterWidget(abstractOpWidget):
    def __init__(self, parent):
        abstractOpWidget.__init__(self, parent)

        self.relOps = ["=", "≠", ">", "≥", "<", "≤", "∈", "∉"]

        self.relOpsMap = {"=": lambda x, y: x == y,
                          "≠":  lambda x, y: x != y,
                          ">":  lambda x, y: x > y,
                          "≥":  lambda x, y: x >= y,
                          "<":  lambda x, y: x < y,
                          "≤":  lambda x, y: x <= y,
                          "∈": lambda x, y: x.isin(y),
                          "∉":  lambda x, y: ~x.isin(y)}

        self.initUI()

    def initUI(self):
        self.columnsComboBox = QComboBox(self)
        self.relOpsComboBox  = QComboBox(self)
        self.valueLineEdit   = QLineEdit(self)

        self.columnsComboBox.addItems(self.datasets[0].columns)
        self.relOpsComboBox.addItems(self.relOps)

        self.columnsComboBox.currentTextChanged.connect(self.dataOpsWidget.updateData)
        self.relOpsComboBox.currentTextChanged.connect(self.dataOpsWidget.updateData)
        self.valueLineEdit.editingFinished.connect(self.dataOpsWidget.updateData)

        self.layout().addWidget(self.columnsComboBox)
        self.layout().addWidget(self.relOpsComboBox)
        self.layout().addWidget(self.valueLineEdit)

    def updateDataset(self, dataset):
        column = self.columnsComboBox.currentText()
        relOp  = self.relOpsComboBox.currentText()
        value  = self.valueLineEdit.text()

        if value == "": return dataset
        if dataset[column].dtype.kind in "iufc" and not self.isNumeric(value)[0]: return dataset
        if dataset[column].dtype.kind not in "iufc" and self.isNumeric(value)[0]: return dataset

        operation = self.relOpsMap[relOp]

        if self.isNumeric(value)[0]: value = self.isNumeric(value)[1]

        if relOp in ["∈", "∉"]: value = value.split(", ")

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

class selectWidget(abstractOpWidget):
    def __init__(self, parent):
        abstractOpWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.checkBoxes = []

        for i in self.datasets[0].columns:
            checkBox = QCheckBox(self)

            checkBox.setText(i)
            checkBox.setChecked(2)

            checkBox.stateChanged.connect(lambda checked, i=i: self.dataOpsWidget.updateData())

            self.checkBoxes.append(checkBox)

            self.layout().addWidget(checkBox)

    def updateDataset(self, dataset):
        columns = []

        for i in self.checkBoxes:
            if i.checkState():
                columns.append(i.text())

        dfSelected = dataset[columns]

        return dfSelected

class groupByWidget(abstractOpWidget):
    def __init__(self, parent):
        abstractOpWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.columnsComboBox = QComboBox(self)

        self.columnsComboBox.addItems(self.datasets[0].columns)

        self.columnsComboBox.currentTextChanged.connect(self.dataOpsWidget.updateData)

        self.layout().addWidget(self.columnsComboBox)

    def updateDataset(self, dataset):
        column = self.columnsComboBox.currentText()
        
        dfGrouped = dataset.groupby(column)

        groupedDfs = [df for _, df in dfGrouped]

        return groupedDfs

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

d = dataOpsDialog()

d.showMaximized()

app.exec_()
