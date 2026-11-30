from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pandas as pd

import sys

from abstractDragArea import abstractDragArea

class dataTransformDialog(QDialog):
    def __init__(self):
        QDialog.__init__(self)

        self.setLayout(QHBoxLayout())

        self.dataTransformWidget = dataTransformWidget(self)

        self.layout().addWidget(self.dataTransformWidget)

class dataTransformWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.initUI()

    def initUI(self):
        self.selectDatasetButton = QPushButton(self)
        self.dataTable           = QTableWidget(self)
        self.transformScrollArea = transformScrollArea(self)
        self.addTransformButton  = QPushButton(self)

        self.selectDatasetButton.setText("Select dataset")
        self.selectDatasetButton.clicked.connect(self.selectDataset)

        self.addTransformButton.setText("Add transform")
        self.addTransformButton.clicked.connect(self.addTransform)

        self.layout().addWidget(self.selectDatasetButton)
        self.layout().addWidget(self.dataTable)
        self.layout().addWidget(self.transformScrollArea)
        self.layout().addWidget(self.addTransformButton)

    def selectDataset(self):
        file = QFileDialog.getOpenFileName(self, "Open file", "../../../../../Year 3/Money/", "Data files (*.csv *.xlsx *.xls)")

        filePath = file[0]

        fileType = filePath[filePath.rfind("."):]
        fileName = filePath[filePath.rfind("/") + 1:filePath.rfind(".")]

        if fileType == ".csv":                          self.dataset = pd.read_csv(filePath)
        elif fileType == ".xlsx" or fileType == ".xls": self.dataset = pd.read_excel(filePath)
        else:                                           self.dataset = None

        self.updateTable(self.dataset)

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
        df = self.dataset

        transforms = []

        for i in range(self.transformsWidget.layout().count()):
            itemAt = self.transformsWidget.layout().itemAt(i)

            widgetAt = itemAt.widget()

            tWidget = widgetAt.tWidget
            
            df = tWidget.updateDataset(df)

        self.updateTable(df)

    def addTransform(self):
        self.transformScrollArea.addTransformsWidget.addTransform()

    @property
    def transformsWidget(self):
        return self.transformScrollArea.addTransformsWidget

class transformScrollArea(QScrollArea):
    def __init__(self, parent):
        QScrollArea.__init__(self, parent)

        self.setWidgetResizable(True)

        self.addTransformsWidget = addTransformsWidget(self)

        self.setWidget(self.addTransformsWidget)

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

        self.transforms = ["Sort", "Filter", "Select", "Group by"]

        self.initUI()

    def initUI(self):
        self.selectTransformComboBox = QComboBox(self)

        self.selectTransformComboBox.addItems(self.transforms)

        self.selectTransformComboBox.currentIndexChanged.connect(self.updateTransformWidget)

        self.updateTransformWidget(0)

    def updateTransformWidget(self, index):
        transform = self.transforms[index]

        if   transform == "Sort":     self.tWidget = sortWidget(self)
        elif transform == "Filter":   self.tWidget = filterWidget(self)
        elif transform == "Select":   self.tWidget = selectWidget(self)
        elif transform == "Group by": self.tWidget = groupByWidget(self)

        if self.layout().count() == 1:
            self.layout().removeWidget(self.layout().itemAt(0).widget())

        self.layout().addWidget(self.tWidget)

class abstractTransformWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

    @property
    def dataTransformWidget(self):
        return self.window().dataTransformWidget

    @property
    def dataset(self):
        return self.dataTransformWidget.dataset
            
class sortWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.columnComboBox = QComboBox(self)
        self.orderComboBox  = QComboBox(self)

        self.columnComboBox.addItems(["Index"] + self.dataset.columns.tolist())
        self.orderComboBox.addItems(["Ascending", "Descending"])

        self.columnComboBox.currentTextChanged.connect(self.dataTransformWidget.updateData)
        self.orderComboBox.currentTextChanged.connect(self.dataTransformWidget.updateData)

        self.layout().addWidget(self.columnComboBox)
        self.layout().addWidget(self.orderComboBox)

    def updateDataset(self, dataset):
        column = self.columnComboBox.currentText()
        order  = self.orderComboBox.currentText()

        if column == "Index": dfSorted = dataset.sort_index(ascending = (order == "Ascending"))
        else:                 dfSorted = dataset.sort_values(by = [column], ascending = (order == "Ascending"))

        return dfSorted

class filterWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.ops = ["=", "≠", ">", "≥", "<", "≤"]

        self.opsMap = {"=": lambda x, y: x == y,
                       "≠": lambda x, y: x != y,
                       ">": lambda x, y: x > y,
                       "≥": lambda x, y: x >= y,
                       "<": lambda x, y: x < y,
                       "≤": lambda x, y: x <= y}

        self.initUI()

    def initUI(self):
        self.columnComboBox = QComboBox(self)
        self.opsComboBox    = QComboBox(self)
        self.valueLineEdit  = QLineEdit(self)

        self.columnComboBox.addItems(self.dataset.columns)
        self.opsComboBox.addItems(self.ops)

        self.columnComboBox.currentTextChanged.connect(self.dataTransformWidget.updateData)
        self.opsComboBox.currentTextChanged.connect(self.dataTransformWidget.updateData)
        self.valueLineEdit.editingFinished.connect(self.dataTransformWidget.updateData)

        self.layout().addWidget(self.columnComboBox)
        self.layout().addWidget(self.opsComboBox)
        self.layout().addWidget(self.valueLineEdit)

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

            checkBox.stateChanged.connect(lambda checked, i=i: self.dataTransformWidget.updateData())

            self.checkBoxes.append(checkBox)

            self.layout().addWidget(checkBox)

    def updateDataset(self, dataset):
        columns = []
        
        for i in self.checkBoxes:
            if i.checkState():
                columns.append(i.text())

        dfSelected = dataset[columns]

        return dfSelected

class groupByWidget(abstractTransformWidget):
    def __init__(self, parent):
        abstractTransformWidget.__init__(self, parent)

        self.initUI()

    def initUI(self):
        self.columnComboBox = QComboBox(self)

        self.columnComboBox.addItems(self.dataset.columns)

        self.columnComboBox.currentTextChanged.connect(self.dataTransformWidget.updateData)

        self.layout().addWidget(self.columnComboBox)

    def updateDataset(self, dataset):
        dfGrouped = dataset.groupby(self.columnComboBox.currentText())

        allDfs = [df for _, df in dfGrouped]

        print(allDfs)

        return allDfs

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

qss = open("../qdarkstyle/dark/darkstyle.qss", "r").read()

##app.setStyleSheet(qss)

d = dataTransformDialog()

d.showMaximized()

app.exec_()
