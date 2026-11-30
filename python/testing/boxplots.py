from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg
import numpy     as np

import sys

class boxPlotItem():
    def __init__(self, data, boxHeight = 10):
        self.data      = data
        self.quartiles = np.quantile(self.data, [0, 0.25, 0.5, 0.75, 1])
        self.boxHeight = boxHeight

        self.lines = []

        for i in self.quartiles:
            vline = pg.PlotCurveItem([i, i], [-self.boxHeight/2, self.boxHeight/2])

            self.lines.append(vline)

        hline1 = pg.PlotCurveItem([self.quartiles[0], self.quartiles[1]], [0, 0])
        hline2 = pg.PlotCurveItem([self.quartiles[3], self.quartiles[4]], [0, 0])
        hline3 = pg.PlotCurveItem([self.quartiles[1], self.quartiles[3]], [self.boxHeight/2, self.boxHeight/2])
        hline4 = pg.PlotCurveItem([self.quartiles[1], self.quartiles[3]], [-self.boxHeight/2, -self.boxHeight/2])

        self.hlines = [hline1, hline2, hline3, hline4]

        for i in self.hlines:
            self.lines.append(i)

        self.bars = pg.BarGraphItem(x0 = [self.quartiles[1], self.quartiles[2]],
                                    y0 = -self.boxHeight/2, y1 = self.boxHeight/2,
                                    width = [self.quartiles[2]-self.quartiles[1], self.quartiles[3]-self.quartiles[2]], brush="white", pen="white")

    def addToPlot(self, plot):
        for i in self.lines:
            plot.addItem(i)

        plot.addItem(self.bars)

    def setPen(self, pen):
        for i in self.lines:
            i.setPen(pen)

        self.bars.setOpts(**{"pen":pen})

    def setBrush(self, brush):
        self.bars.setOpts(**{"brush":brush})

class boxplot(QWidget):
    def __init__(self):
        QWidget.__init__(self)

        self.setLayout(QHBoxLayout())

        self.plotWidget = pg.PlotWidget(self)

        self.layout().addWidget(self.plotWidget)

        self.theta = 3
        self.n     = 100

        self.data = np.random.poisson(self.theta, self.n)

        boxPlot = boxPlotItem(self.data)

        boxPlot.addToPlot(self.plotWidget)

        boxPlot.setPen("red")
        boxPlot.setBrush("green")

        self.showMaximized()

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

b = boxplot()

app.exec_()
