from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import pyqtgraph as pg

from cWidgets   import *
from cPlotItems import *

from colorPickerDialog.colorPickerDialog import colorPickerDialog

class settingsWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.plotItem = pg.ScatterPlotItem([], [])

        self.layout().setAlignment(Qt.AlignTop)

        self.penColor   = QColor(255, 255, 255)
        self.brushColor = QColor(37, 154, 233)

        self.initPenColors   = [QColor(255, 255, 255)]
        self.initBrushColors = [QColor(253, 231, 37),
                                QColor(94,  201, 98),
                                QColor(33,  145, 140),
                                QColor(59,  82,  139),
                                QColor(68,  1,   84)]

        self.penColors = self.initPenColors
        self.brushColors = self.initBrushColors

        self.window().analysisItemWidget.createPlotItem()

    def setPlotItem(self):        
        #self.window() is the dialog for plotting a graph type, e.g. plotScatterDialog
        self.plotItem = self.window().analysisItemWidget.plotItem

        #Get the groups of plotItems within the plotItem
        self.groups   = self.plotItem.groups
        
        self.initUI()

    def initUI(self):
        #Loop over groups
        #Add pen and brush for each set of plotItems
        #Append to list of pen and brush widgets

        for i in reversed(range(self.layout().count())): 
            self.layout().itemAt(i).widget().setParent(None)

        self.penColorDialogs   = []
        self.brushColorDialogs = []
        self.penWidthSliders   = []
        self.pointSizeSliders  = []

        for i in range(len(self.groups)):
            groupLabel = QLabel(self)
            
            penLabel   = QLabel(self)
            brushLabel = QLabel(self)

            penColorDialog   = colorPickerDialog(self)
            brushColorDialog = colorPickerDialog(self)

            penWidthLabelSlider  = cLabelSliderSpinBox(self, "Pen width: ", 1, 10, 1)
            pointSizeLabelSlider = cLabelSliderSpinBox(self, "Point size: ", 1, 30, 8)

            self.penColorDialogs.append(penColorDialog)
            self.brushColorDialogs.append(brushColorDialog)

            self.penWidthSliders.append(penWidthLabelSlider)
            self.pointSizeSliders.append(pointSizeLabelSlider)

            penColorDialog.colorPickerWidget.setColor(self.penColors[i % len(self.penColors)])
            brushColorDialog.colorPickerWidget.setColor(self.brushColors[i % len(self.brushColors)])

            groupLabel.setText(f"Group {i}")
            penLabel.setText("Pen")
            brushLabel.setText("Brush")

            penButton   = QPushButton(self)
            brushButton = QPushButton(self)

            penButton.setText("Pick pen color")
            brushButton.setText("Pick brush color")

            penButton.clicked.connect(penColorDialog.show)
            brushButton.clicked.connect(brushColorDialog.show)

            self.layout().addWidget(groupLabel)

            self.layout().addWidget(penLabel)
            self.layout().addWidget(penButton)
            self.layout().addWidget(penWidthLabelSlider)
            self.layout().addWidget(pointSizeLabelSlider)

            self.layout().addWidget(brushLabel)
            self.layout().addWidget(brushButton)

        try:
            for i in range(len(self.penWidthSliders)):
                self.penWidthSliders[i].setValue(self.penWidths[i])
                self.pointSizeSliders[i].setValue(self.pointSizes[i])
        except:
            pass

        self.okButton = QPushButton(self)

        self.okButton.setText("Ok")
        self.okButton.clicked.connect(self.okPressed)

        self.layout().addWidget(self.okButton)

    def okPressed(self):
        self.updatePlotItem()
        self.window().hide()

    def setColors(self):
        self.penColors   = [i.colorPickerWidget.getColor() for i in self.penColorDialogs]
        self.brushColors = [i.colorPickerWidget.getColor() for i in self.brushColorDialogs]
        self.penWidths   = [i.slider.value() for i in self.penWidthSliders]
        self.pointSizes  = [i.slider.value() for i in self.pointSizeSliders]

    def updatePlotItem(self):        
        self.setColors()
        self.setPlotItem()

##        print([(i.red(), i.blue(), i.green()) for i in self.brushColors])

        #Loop over range to length of groups
        #Get current pen, brush, and group
        #Update all items within a group

##        print("PlotItem:", self.plotItem)

        for i in range(len(self.groups)):
            pen   = pg.mkPen(QColor(self.penColors[i]), width = self.penWidths[i])
            brush = pg.mkBrush(QColor(self.brushColors[i]))

            for item in self.groups[i]:
##                print("Widget:", widget)
                
                item.setPen(pen)
                item.setBrush(brush)

                if isinstance(item, scatterItem) or isinstance(item, scatterOrLineItem):
                    item.setSize(self.pointSizes[i])
        
##        width = self.penWidthSlider.slider.value()
##        size  = self.pointSizeSlider.slider.value()
        
##        pen   = pg.mkPen(QColor(self.penColor))#, width = width)
##        brush = pg.mkBrush(QColor(self.brushColor))
##
##        self.plotItem.setPen(pen)
##        self.plotItem.setBrush(brush)
            
##        if type(self.plotItem.plotItem) in [pg.ScatterPlotItem]:
##            self.plotItem.setSize(size)
