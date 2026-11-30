from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg
import numpy     as np
import pandas    as pd

import sys

data = pd.read_csv("../../data/example1.csv")

dataX = data[data.columns[1:]]

standardised = (dataX - dataX.mean())/dataX.std()

matrix = np.matrix(standardised).T

y = np.matrix(matrix[0].tolist()[0]).T
x = matrix[1:]

x = np.insert(x, 0, [[1]], axis=0).T

xTx = np.matmul(x.T, x)
xTy = np.matmul(x.T, y)

beta = np.matmul(xTx.I, xTy).T.tolist()[0]

var = np.var(y)

vcv = var * xTx.I

se = np.sqrt(np.diag(vcv))

class w(QWidget):
    def __init__(self):
        QWidget.__init__(self)

        self.setLayout(QHBoxLayout())

        self.plotWidget = pg.PlotWidget(self)

        scatter = pg.ScatterPlotItem(beta, range(len(beta)))

        for i in range(len(beta)):
            textItem = pg.TextItem(dataX.columns[i])

            textItem.setPos(beta[i], i)

            self.plotWidget.addItem(textItem)

        self.plotWidget.addItem(scatter)

        self.layout().addWidget(self.plotWidget)

        self.showMaximized()

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

w = w()

app.exec_()
