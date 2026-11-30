from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import numpy as np

import sys

from cWidgets import *

class colorPickerDialog(QDialog):
    def __init__(self, parent = None):
        QDialog.__init__(self, parent)

        self.screenWidth  = app.primaryScreen().geometry().width()
        self.screenHeight = app.primaryScreen().geometry().height()

        self.xScale = 1/2
        self.yScale = 1/2

        self.setLayout(QHBoxLayout())

        self.colorPickerWidget = colorPickerWidget(self)

        self.layout().addWidget(self.colorPickerWidget)

        self.resize(int(self.xScale * self.screenWidth),
                    int(self.yScale * self.screenHeight))

        self.show()

class colorPickerWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.slidersWidget    = slidersWidget(self)
        self.colorWheelWidget = colorWheelWidget(self)
        self.colorWidget      = colorWidget(self)

        self.layout().addWidget(self.slidersWidget,    0, 0, 1, 1)
        self.layout().addWidget(self.colorWheelWidget, 0, 1, 2, 1)
        self.layout().addWidget(self.colorWidget,      1, 0, 1, 2)

        self.setColor(QColor(0, 0, 0))

    def setColor(self, color):
        hue = color.hue()
        sat = color.saturation()
        val = color.value()

        color = QColor.fromHsv(hue, sat, val)
        
        self.slidersWidget.setColor(color)

        self.colorWidget.setColor(color)

class colorWidget(QLabel):
    def __init__(self, parent):
        QLabel.__init__(self, parent)

        self.setColor(QColor(0, 0, 0))

    def setColor(self, color):
        red   = color.red()
        green = color.green()
        blue  = color.blue()

        alpha = color.alpha()

        self.setStyleSheet(f"background-color: rgba({red}, {green}, {blue}, {alpha})")

class slidersWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.initUI()

    def initUI(self):
        self.rgbLabel = QLabel(self)
        
        self.redSlider   = cLabelSliderSpinBox(self, "R: ",     0, 255)
        self.greenSlider = cLabelSliderSpinBox(self, "G: ",     0, 255)
        self.blueSlider  = cLabelSliderSpinBox(self, "B: ",     0, 255)

        self.alphaLabel = QLabel(self)

        self.alphaSlider = cLabelSliderSpinBox(self, "Alpha: ", 0, 255)

        self.hsvLabel = QLabel(self)

        self.hueSlider = cLabelSliderSpinBox(self, "Hue: ",        0, 359)
        self.satSlider = cLabelSliderSpinBox(self, "Saturation: ", 0, 255)
        self.valSlider = cLabelSliderSpinBox(self, "Value: ",      0, 255)

        self.rgbLabel.setText("RGB")
        self.alphaLabel.setText("Alpha")
        self.hsvLabel.setText("HSV")

        self.redSlider.slider.sliderMoved.connect(self.updateColor)
        self.greenSlider.slider.sliderMoved.connect(self.updateColor)
        self.blueSlider.slider.sliderMoved.connect(self.updateColor)

        self.alphaSlider.slider.sliderMoved.connect(self.updateColor)

        self.hueSlider.slider.sliderMoved.connect(self.updateColor)
        self.satSlider.slider.sliderMoved.connect(self.updateColor)
        self.valSlider.slider.sliderMoved.connect(self.updateColor)

        self.layout().addWidget(self.rgbLabel)

        self.layout().addWidget(self.redSlider)
        self.layout().addWidget(self.greenSlider)
        self.layout().addWidget(self.blueSlider)

        self.layout().addWidget(self.alphaLabel)

        self.layout().addWidget(self.alphaSlider)

        self.layout().addWidget(self.hsvLabel)

        self.layout().addWidget(self.hueSlider)
        self.layout().addWidget(self.satSlider)
        self.layout().addWidget(self.valSlider)

    def setColor(self, color):
        hue = color.hue()
        sat = color.saturation()
        val = 255 - color.value()

        color = QColor.fromHsv(hue, sat, val)
        
        red   = color.red()
        green = color.green()
        blue  = color.blue()

        alpha = color.alpha()

        self.redSlider.setValue(red)
        self.greenSlider.setValue(green)
        self.blueSlider.setValue(blue)

        self.alphaSlider.setValue(alpha)

        self.hueSlider.setValue(hue)
        self.satSlider.setValue(sat)
        self.valSlider.setValue(val)

    def updateColor(self):
        if self.sender().parent() in [self.redSlider, self.greenSlider, self.blueSlider, self.alphaSlider]:
            color = QColor(self.redSlider.slider.value(),
                           self.greenSlider.slider.value(),
                           self.blueSlider.slider.value(),
                           self.alphaSlider.slider.value())

            self.hueSlider.setValue(color.hue())
            self.satSlider.setValue(color.saturation())
            self.valSlider.setValue(color.value())
            
        elif self.sender().parent() in [self.hueSlider, self.satSlider, self.valSlider]:
            color = QColor.fromHsv(self.hueSlider.slider.value(),
                                   self.satSlider.slider.value(),
                                   self.valSlider.slider.value(),
                                   self.alphaSlider.slider.value())

            self.redSlider.setValue(color.red())
            self.greenSlider.setValue(color.green())
            self.blueSlider.setValue(color.blue())

        self.parent().colorWidget.setColor(color)

        colorWheelWidget = self.parent().colorWheelWidget

        colorWheelWidget.hue   = self.hueSlider.slider.value()
        colorWheelWidget.sat   = self.satSlider.slider.value()
        colorWheelWidget.val   = 255 - self.valSlider.slider.value()
        colorWheelWidget.alpha = self.alphaSlider.slider.value()

        colorWheelWidget.update()

class colorWheelWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.widgetWidth  = app.primaryScreen().geometry().width()
        self.widgetHeight = app.primaryScreen().geometry().height()

        self.colorCirclePixmap = QPixmap(self.widgetWidth, self.widgetHeight)

        self.colorCirclePixmap.fill(Qt.transparent)

        self.changing = None

        self.r = 250

        self.hue   = 0
        self.sat   = 255
        self.val   = 255
        self.alpha = 255

        self.penWidthC = 50
        self.penWidthS = 1
        self.penWidthB = 5

        self.paintCircle()

    def resizeEvent(self, event):
        size = event.size()

        self.widgetWidth  = size.width()
        self.widgetHeight = size.height()
        
        self.colorCirclePixmap = QPixmap(self.widgetWidth, self.widgetHeight)

        self.colorCirclePixmap.fill(Qt.transparent)

        self.paintCircle()

        QWidget.resizeEvent(self, event)

    def paintCircle(self):
        painter = QPainter(self.colorCirclePixmap)
        pen     = QPen()

        pen.setWidth(self.penWidthC)
        pen.setCapStyle(Qt.RoundCap)

        painter.setRenderHint(QPainter.Antialiasing)

        for hue in range(360):
            angle = hue - 90

            x0 = self.r * np.cos(np.radians(angle))
            y0 = self.r * np.sin(np.radians(angle))

            x1 = self.r * np.cos(np.radians(angle + 1))
            y1 = self.r * np.sin(np.radians(angle + 1))

            color = QColor.fromHsv(hue, 255, 255)

            pen.setColor(color)
            painter.setPen(pen)

            painter.drawLine(QPointF(self.widgetWidth/2  + x0,
                                     self.widgetHeight/2 + y0),
                             QPointF(self.widgetWidth/2  + x1,
                                     self.widgetHeight/2 + y1))

        painter.end()

    def getSatValSquare(self, hue):
        size    = int(self.squareLen)
        image   = QImage(size, size, QImage.Format_RGB32)
        painter = QPainter(image)
        hueCol  = QColor.fromHsv(hue, 255, 255)

        painter.fillRect(0, 0, size, size, hueCol)

        satGrad = QLinearGradient(0, 0, size, 0)

        satGrad.setColorAt(0, Qt.white)
        satGrad.setColorAt(1, Qt.transparent)

        painter.setCompositionMode(QPainter.CompositionMode_Screen)
        painter.fillRect(0, 0, size, size, satGrad)

        valGrad = QLinearGradient(0, 0, 0, size)

        valGrad.setColorAt(0, Qt.transparent)
        valGrad.setColorAt(1, Qt.black)

        painter.setCompositionMode(QPainter.CompositionMode_Multiply)
        painter.fillRect(0, 0, size, size, valGrad)

        return image

    def getAlphaSlider(self, color):
        image   = QImage(self.r * 2, self.penWidthC, QImage.Format_ARGB32)
        painter = QPainter(image)

        image.fill(Qt.transparent)

        alphaGrad = QLinearGradient(0, 0, self.r * 2, 0)

        alphaGrad.setColorAt(0, Qt.transparent)
        alphaGrad.setColorAt(1, color)

        painter.fillRect(0, 0, self.r * 2, self.penWidthC, alphaGrad)

        painter.end()

        return image

    def paintEvent(self, event):
        painter = QPainter(self)
        pen     = QPen()

        painter.setRenderHint(QPainter.Antialiasing)

        painter.drawPixmap(0, 0, self.colorCirclePixmap)

        self.squareTopLeftX = self.widgetWidth/2  + (self.r - self.penWidthC/2) * np.cos(np.radians(225))
        self.squareTopLeftY = self.widgetHeight/2 + (self.r - self.penWidthC/2) * np.sin(np.radians(225))

        self.squareBottomRightX = self.widgetWidth/2  + (self.r - self.penWidthC/2) * np.cos(np.radians(45))
        self.squareBottomRightY = self.widgetHeight/2 + (self.r - self.penWidthC/2) * np.sin(np.radians(45))

        self.squareLen = abs(self.squareTopLeftX - self.squareBottomRightX)

        satValSquare = self.getSatValSquare(self.hue)

        painter.drawPixmap(int(self.squareTopLeftX), int(self.squareTopLeftY), QPixmap.fromImage(satValSquare))

        alphaSlider = self.getAlphaSlider(QColor.fromHsv(self.hue, self.sat, 255 - self.val))

        painter.drawPixmap(int(self.widgetWidth/2 - self.r), int(self.penWidthC + self.widgetHeight/2 + self.r), QPixmap.fromImage(alphaSlider))

        pen.setColor(QColor(0, 0, 0))
        pen.setWidth(self.penWidthB)

        painter.setPen(pen)

        xHue = self.r * np.cos(np.radians(self.hue - 90)) + self.widgetWidth/2
        yHue = self.r * np.sin(np.radians(self.hue - 90)) + self.widgetHeight/2

        painter.drawEllipse(QPointF(xHue, yHue), self.penWidthC/2, self.penWidthC/2)

        pen.setColor(QColor(self.val, self.val, self.val))
        pen.setWidth(self.penWidthB)

        painter.setPen(pen)

        rectX = min(max(self.squareTopLeftX     + self.sat*(self.squareLen/255)       - self.penWidthC/2, 0),
                        self.squareTopLeftX     + self.squareLen                      - self.penWidthC/2)
        rectY = min(max(self.squareBottomRightY - (255-self.val)*(self.squareLen/255) - self.penWidthC/2, 0),
                        self.squareBottomRightY                                       - self.penWidthC/2)

        painter.drawRect(QRectF(min(max(rectX, self.squareTopLeftX), self.squareTopLeftX + self.squareLen - self.penWidthC),
                                min(max(rectY, self.squareTopLeftY), self.squareTopLeftY + self.squareLen - self.penWidthC),
                                self.penWidthC,
                                self.penWidthC))

        pen.setColor(QColor(0, 0, 0))

        painter.setPen(pen)

        rectX = min(self.widgetWidth/2 - self.r + self.alpha*(2*self.r/255) - self.penWidthC/2, self.widgetWidth/2 + self.r - self.penWidthC)

        painter.drawRect(QRectF(rectX,
                                self.widgetHeight/2 + self.r + self.penWidthC,
                                self.penWidthC,
                                self.penWidthC))

    def mouseMoveEvent(self, event):
        eventX = event.x()
        eventY = event.y()

        x = eventX - self.widgetWidth/2
        y = eventY - self.widgetHeight/2

        r     = np.sqrt(x**2 + y**2)
        theta = np.angle(x + 1j*y)

        if self.changing == "hue":
            self.hue = int(np.degrees(theta) + 90) % 360
        elif self.changing == "satVal":
            self.sat = min(max(0, int((x + self.squareLen/2) * 255/self.squareLen)), 255)
            self.val = min(max(0, int((y + self.squareLen/2) * 255/self.squareLen)), 255)
        elif self.changing == "alpha":
            self.alpha = min(max(0, int((x + self.r) * 255/(2*self.r))), 255)

        self.parent().setColor(QColor.fromHsv(self.hue, self.sat, self.val, self.alpha))

        self.update()

    def mousePressEvent(self, event):
        eventX = event.x()
        eventY = event.y()

        x = eventX - self.widgetWidth/2
        y = eventY - self.widgetHeight/2

        r = np.sqrt(x**2 + y**2)

        if r < (self.r + self.penWidthC/2) and r > (self.r - self.penWidthC/2):
            self.changing = "hue"
        elif eventX > self.squareTopLeftX and eventX < self.squareBottomRightX and eventY > self.squareTopLeftY and eventY < self.squareBottomRightY:
            self.changing = "satVal"
        elif eventX > self.widgetWidth/2 - self.r and eventX < self.widgetWidth/2 + self.r and eventY > self.penWidthC + self.widgetHeight/2 + self.r and eventY < self.penWidthC*2 + self.widgetHeight/2 + self.r:
            self.changing = "alpha"
        else:
            self.changing = None

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook
            
app = QApplication([])

c = colorPickerDialog()

app.exec_()
