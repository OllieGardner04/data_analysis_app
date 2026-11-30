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

        self.dataset = pd.DataFrame()

        self.initUI()

    def initUI(self):
        self.selectDatasetButton = QPushButton(self)
        self.dataTable           = QTableWidget(self)
        self.dataTransformWidget = transformWidget(self, self.dataset)

        self.selectDatasetButton.setText("Select dataset")
        self.selectDatasetButton.clicked.connect(self.selectDataset)

        self.layout().addWidget(self.selectDatasetButton)
        self.layout().addWidget(self.dataTable)
        self.layout().addWidget(self.dataTransformWidget)

    def selectDataset(self):
        file = QFileDialog.getOpenFileName(self, "Open file", "../../../../../Year 3/Money/", "Data files (*.csv *.xlsx *.xls)")

        filePath = file[0]

        fileType = filePath[filePath.rfind("."):]
        fileName = filePath[filePath.rfind("/") + 1:filePath.rfind(".")]

        if fileType == ".csv":                          dataset = pd.read_csv(filePath)
        elif fileType == ".xlsx" or fileType == ".xls": dataset = pd.read_excel(filePath)
        else:                                           dataset = None

        self.dataset = dataset

        self.dataTransformWidget.setDataset(self.dataset)

        self.dataTable.setHorizontalHeaderLabels(self.dataset.columns)

        rows = len(self.dataset.index)
        cols = len(self.dataset.columns)

        self.dataTable.setRowCount(rows)
        self.dataTable.setColumnCount(cols)

        for row in range(rows):
            for col in range(cols):
                self.dataTable.setItem(row, col, QTableWidgetItem(str(self.dataset.iloc[row, col])))

class transformWidget(QWidget):
    def __init__(self, parent, dataset):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.dataset = dataset

        self.initUI()

    def initUI(self):
        self.filterLabel = QLabel(self)
        self.selectLabel = QLabel(self)

        self.addFilterButton = addTransformButton(self, self.dataset, filterDatasetWidget)
        self.addSelectButton = addTransformButton(self, self.dataset, selectDatasetWidget)

        self.filterLabel.setText("Filter")
        self.selectLabel.setText("Select")

        self.layout().addWidget(self.filterLabel)
        self.layout().addWidget(self.addFilterButton)
        self.layout().addWidget(self.selectLabel)
        self.layout().addWidget(self.addSelectButton)

    def setDataset(self, dataset):
        self.dataset = dataset

class addTransformButton(QPushButton):
    def __init__(self, parent, dataset, transformWidget):
        QPushButton.__init__(self, parent)

        self.transformWidget = transformWidget(self, dataset)

        self.setText("+")

        self.clicked.connect(self.insertTransformWidget)

    def insertTransformWidget(self):
        for i in range(self.parent().layout().count()):
            if self.parent().layout().itemAt(i).widget() == self:
                index = i - 1

        self.parent().layout().insertWidget(index, self.transformWidget)

class filterDatasetWidget(QWidget):
    def __init__(self, parent, dataset):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.dataset = dataset

        self.initUI()

    def initUI(self):
        self.colsComboBox   = QComboBox(self)
        self.relOpsComboBox = QComboBox(self)
        self.valLineEdit    = QLineEdit(self)

        self.relOps = ["=", "≠", ">", "≥", "<", "≤"]

        self.colsComboBox.addItems(self.dataset.columns)
        self.relOpsComboBox.addItems(self.relOps)

        self.layout().addWidget(self.colsComboBox)
        self.layout().addWidget(self.relOpsComboBox)
        self.layout().addWidget(self.valLineEdit)

class selectDatasetWidget(QWidget):
    def __init__(self, parent, dataset):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.dataset = dataset

        self.initUI()

    def initUI(self):
        return

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

d = dataTransformDialog()

d.show()

app.exec_()
