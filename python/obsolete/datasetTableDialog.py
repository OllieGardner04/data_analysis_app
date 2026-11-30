from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pandas as pd

from cWidgets import *

class datasetTableDialog(QDialog):
    def __init__(self, parent, dataset):
        QDialog.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.datasetTableWidget = datasetTableWidget(self, dataset)

        self.layout().addWidget(self.datasetTableWidget)

class datasetTableWidget(QWidget):
    def __init__(self, parent, dataset):
        QWidget.__init__(self, parent)

        self.dataset = dataset

        self.setLayout(QGridLayout())

        self.table = cDataTable(self, self.dataset)
        
        self.okButton     = QPushButton("Ok",     self)
        self.cancelButton = QPushButton("Cancel", self)
        
        self.okButton.clicked.connect(self.submitInput)
        self.cancelButton.clicked.connect(self.cancelInput)

        self.layout().addWidget(self.table, 0, 0, 1, 2)
        self.layout().addWidget(self.okButton, 1, 0, 1, 1)
        self.layout().addWidget(self.cancelButton, 1, 1, 1, 1)

    def setData(self):
        self.tempData = pd.DataFrame(columns = self.dataset.columns,
                                     index   = self.dataset.index)

        for row in range(self.table.rows):
            for col in range(self.table.cols):
                self.tempData.iloc[row, col] = self.table.item(row, col).data(0)

    def submitInput(self):
        self.dataset = pd.DataFrame(columns = self.dataset.columns,
                                    index   = self.dataset.index)
        
        for row in range(self.table.rows):
            for col in range(self.table.cols):
                self.dataset.iloc[row, col] = self.table.item(row, col).data(0)

        self.window().hide()

    def cancelInput(self):
        for row in range(self.table.rows):
            for col in range(self.table.cols):
                self.table.setItem(row, col, QTableWidgetItem(str(self.tempData.iloc[row, col])))

        self.window().hide()
