from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg
import numpy     as np

class scatterItem(pg.GraphicsObject):
    def __init__(self, x, y):
        pg.GraphicsObject.__init__(self)

        self.x = x
        self.y = y

        self.plotItem = pg.ScatterPlotItem(x = self.x, y = self.y)
        self.groups = [[self]] #Nested as we can have [[item1, item2], [item3, item4, item5]]

    def addToPlotWidget(self, plotWidget):      plotWidget.addItem(self.plotItem)
    def removeFromPlotWidget(self, plotWidget): plotWidget.removeItem(self.plotItem)

    def setData(self, x, y): self.plotItem.setData(x, y)

    def setPen(self, pen):         self.plotItem.setPen(pen)
    def setSize(self, size):       self.plotItem.setSize(size)
    def setBrush(self, brush):     self.plotItem.setBrush(brush)
    def setOpacity(self, opacity):
        print("OPACITY", opacity)
        self.plotItem.setOpacity(opacity)

    def setPenColor(self, color):   self.setPen(pg.mkPen(color))
    def setBrushColor(self, color): self.setBrush(pg.mkBrush(color))

    def hide(self): self.plotItem.hide()
    def show(self): self.plotItem.show()

class lineItem(pg.GraphicsObject):
    def __init__(self, x, y):
        pg.GraphicsObject.__init__(self)

        self.x = np.array(x)
        self.y = np.array(y)

        self.plotItem = pg.PlotCurveItem(x = self.x, y = self.y)
        self.groups = [[self]]

    def addToPlotWidget(self, plotWidget): plotWidget.addItem(self.plotItem)
    def removeFromPlotWidget(self, plotWidget): plotWidget.removeItem(self.plotItem)

    def setData(self, x, y):
        self.plotItem.setData(x.tolist(), y.tolist())

    def setPen(self, pen):     self.plotItem.setPen(pen)
    def setBrush(self, brush): self.plotItem.setBrush(brush)
    def setOpacity(self, opacity):
        color = self.plotItem.opts["pen"].color()
        width = self.plotItem.opts["pen"].width()
        
        self.plotItem.setPen(pg.mkPen(color.red(), color.green(), color.blue(), int(255*opacity), width = width))

    def setPenColor(self, color):   self.setPen(pg.mkPen(color))
    def setBrushColor(self, color): self.setBrush(pg.mkBrush(color))

    def hide(self): self.plotItem.hide()
    def show(self): self.plotItem.show()

class barGraphItem(pg.GraphicsObject):
    def __init__(self, x, height, width, y=None):
        pg.GraphicsObject.__init__(self)

        self.x = x
        self.y = y
        
        self.height = height
        self.width  = width

        if self.y == None:
            self.y = [0 for i in range(len(x))]

        self.plotItem = pg.BarGraphItem(x0 = self.x, height = self.height, width = self.width, y0 = self.y)
        self.groups = [[self]]

    def addToPlotWidget(self, plotWidget): plotWidget.addItem(self.plotItem)
    def removeFromPlotWidget(self, plotWidget): plotWidget.removeItem(self.plotItem)

    def setData(self, x0 = None, y0 = None, height = None, width = None):
        if type(x0) != type(None): self.plotItem.opts["x0"] = x0
        if type(y0) == type(None): y0 = [0 for i in x0]

        if type(height) != type(None): self.plotItem.opts["height"] = height
        if type(width)  != type(None):  self.plotItem.opts["width"] = width

        self.plotItem.opts["y0"] = y0

        self.plotItem.setOpts(**self.plotItem.opts)

    def setPen(self, pen):
        self.plotItem.opts["pen"] = pen
        self.plotItem.setOpts(**self.plotItem.opts)

    def setBrush(self, brush):
        rgb = brush.color()

        print("BARBRUSH", (rgb.red(), rgb.green(), rgb.blue()))
        
        self.plotItem.opts["brush"] = brush
        self.plotItem.setOpts(**self.plotItem.opts)

    def setOpacity(self, opacity):
        self.plotItem.setOpacity(opacity)

    def setPenColor(self, color):   self.setPen(pg.mkPen(color))
    def setBrushColor(self, color): self.setBrush(pg.mkBrush(color))

    def hide(self): self.plotItem.hide()
    def show(self): self.plotItem.show()

class groupedBarGraphItem(pg.GraphicsObject):
    def __init__(self, groupedDF, width, spacing=1):
        pg.GraphicsObject.__init__(self)

        self.groupedDF = groupedDF

        self.x = self.groupedDF["x"].unique()

        self.groups = self.groupedDF["groups"].unique()

        self.height = self.groupedDF["height"].unique()
        self.width  = width
        self.spacing = spacing

        self.setBars()

    def setBars(self):
        self.bars = []

        groupNums = np.arange(0, len(self.x))

        for i in range(len(self.groups)):
            data = self.groupedDF[self.groupedDF["groups"] == self.groups[i]]["height"]

            self.bars.append(barGraphItem(x = (len(self.x)+self.spacing)*groupNums + i, height = data.tolist(), width = self.width))

        self.plotItem = self.bars
        self.groups   = [[i] for i in self.bars]

    def addToPlotWidget(self, plotWidget):
        for i in self.bars: i.addToPlotWidget(plotWidget)
            
    def removeFromPlotWidget(self, plotWidget): 
        for i in self.bars: plotWidget.removeItem(i)

    def setData(self, groupedDF, width, spacing=1):
        self.x = groupedDF["x"].unique()
        self.height = groupedDF["height"]
        self.width = width
        self.spacing = spacing
        self.groups = groupedDF["groups"].unique()

        self.setBars()

    def setPen(self, pen): return
    def setBrush(self, brush): return

    def setPenColor(self, color): return
    def setBrushColor(self, color): return

    def hide(self):
        for i in self.bars: i.hide()
        
    def show(self):
        for i in self.bars: i.show()

class scatterLineItem(pg.GraphicsObject):
    def __init__(self, scatterX, scatterY, lineX, lineY):
        pg.GraphicsObject.__init__(self)

        self.scatterX = scatterX
        self.scatterY = scatterY

        self.lineX = lineX
        self.lineY = lineY

        self.scatter = scatterItem(x=self.scatterX, y=self.scatterY)
        self.line    = lineItem(x=lineX, y=lineY)

    def addToPlotWidget(self, plotWidget):
        plotWidget.addItem(self.line)
        plotWidget.addItem(self.scatter)
        
    def removeFromPlotWidget(self, plotWidget):
        plotWidget.removeItem(self.line)
        plotWidget.removeItem(self.scatter)

    def setScatterData(self, x, y): self.scatter.setData(x=x, y=y)
    def setLineData(self, x, y):    self.line.setData(x=x, y=y)

    def setScatterPen(self, pen):     self.scatter.setPen(pen)
    def setScatterBrush(self, brush): self.scatter.setBrush(brush)
    def setScatterSize(self, size):   self.scatter.setSize(size)

    def setScatterPenColor(self, color):   self.setScatterPen(pg.mkPen(color))
    def setScatterBrushColor(self, color): self.setScatterBrush(pg.mkBrush(color))

    def setLinePen(self, pen): self.line.setPen(pen)

    def setLineColor(self, color): self.setLinePen(pg.mkPen(color))

class scatterOrLineItem(pg.GraphicsObject):
    def __init__(self, x, y, scatterLine):
        pg.GraphicsObject.__init__(self)

        self.x = x
        self.y = y

        if scatterLine == "scatter":
            self.scatterItem = scatterItem(x, y)
            self.lineItem    = lineItem([], [])
        elif scatterLine == "line":
            self.scatterItem = scatterItem([], [])
            self.lineItem    = lineItem(x, y)        

        self.groups = [[self.scatterItem, self.lineItem]]

    def addToPlotWidget(self, plotWidget):
        self.scatterItem.addToPlotWidget(plotWidget)
        self.lineItem.addToPlotWidget(plotWidget)
        
    def removeFromPlotWidget(self, plotWidget):
        self.scatterItem.removeFromPlotWidget(plotWidget)
        self.lineItem.removeFromPlotWidget(plotWidget)

    def setData(self, x, y, scatterLine):
        if scatterLine == "scatter":
            self.scatterItem.setData(x, y)
            
            self.scatterItem.show()
            self.lineItem.hide()
        elif scatterLine == "line":
            self.lineItem.setData(x, y)

            self.lineItem.show()
            self.scatterItem.hide()

    def setPen(self, pen):
        self.scatterItem.setPen(pen)
        self.lineItem.setPen(pen)
        
    def setBrush(self, brush):
        self.scatterItem.setBrush(brush)
        self.lineItem.setBrush(brush)

    def setOpacity(self, opacity):
        self.scatterItem.setOpacity(opacity)
        self.lineItem.setOpacity(opacity)

    def setSize(self, size):
        self.scatterItem.setSize(size)

    def hide(self):
        self.scatterItem.hide()
        self.lineItem.hide()

    def show(self):
        self.scatterItem.show()
        self.lineItem.show()
