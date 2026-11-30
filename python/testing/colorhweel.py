from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import numpy as np

import sys

class colorwheel(QWidget):
    def __init__(self):
        QWidget.__init__(self)

        self.setStyleSheet("background-color: #19232d")

        self.screenWidth  = app.primaryScreen().geometry().width()
        self.screenHeight = app.primaryScreen().geometry().height()

        self.colorCirclePixmap = QPixmap(self.screenWidth, self.screenHeight)

        self.colorSquareLabel  = QLabel(self)

        self.colorCirclePixmap.fill(Qt.transparent)

        self.colorSquareLabel.setStyleSheet("background-color: rgba(0, 0, 0, 0)")

        self.changing = None

        self.r = 500

        self.hue = 359
        self.sat = 255
        self.val = 255

        self.penWidthC = 100
        self.penWidthS = 1
        self.penWidthB = 5

        self.paintCircle()

        self.showMaximized()

    def paintCircle(self):
        painter = QPainter(self.colorCirclePixmap)
        pen     = QPen()
        
        painter.setRenderHint(QPainter.Antialiasing)

        for i in range(360):
            hue = i - 90
            
            x0 = self.r * np.cos(np.radians(hue))
            y0 = self.r * np.sin(np.radians(hue))

            x1 = self.r * np.cos(np.radians(hue + 1))
            y1 = self.r * np.sin(np.radians(hue + 1))

            color = QColor.fromHsv(i, 255, 255)
            
            pen.setColor(color)

            pen.setWidth(self.penWidthC)
            pen.setCapStyle(Qt.RoundCap)

            painter.setPen(pen)

            painter.drawLine(QPointF(self.screenWidth/2  + x0,
                                     self.screenHeight/2 + y0),
                             QPointF(self.screenWidth/2  + x1,
                                     self.screenHeight/2 + y1))

    def SVSquare(self, hue):
        size = int(self.diff + self.penWidthS)
        
        image = QImage(size, size, QImage.Format_RGB32)

        painter = QPainter(image)

        hueCol = QColor.fromHsv(hue, 255, 255)

        painter.fillRect(0, 0, size, size, hueCol)

        satGrad = QLinearGradient(0, 0, size, 0)

        satGrad.setColorAt(0, Qt.white)
        satGrad.setColorAt(1, Qt.transparent)

        painter.setCompositionMode(QPainter.CompositionMode_Screen)
        painter.fillRect(0, 0, size, size, satGrad)

        valGrad = QLinearGradient(0, 0, 0, self.diff)

        valGrad.setColorAt(0, Qt.transparent)
        valGrad.setColorAt(1, Qt.black)

        painter.setCompositionMode(QPainter.CompositionMode_Multiply)

        painter.fillRect(0, 0, size, size, valGrad)

        painter.end()

        return image

    def paintEvent(self, event):
        painter = QPainter(self)
        pen     = QPen(QColor(255, 255, 255))

        painter.setRenderHint(QPainter.Antialiasing)

        painter.drawPixmap(0, 0, self.colorCirclePixmap)

        self.topLeftX = self.screenWidth/2  + (self.r - self.penWidthC - self.penWidthS) * np.cos(np.radians(225))
        self.topLeftY = self.screenHeight/2 + (self.r - self.penWidthC - self.penWidthS) * np.sin(np.radians(225))

        self.bottomRightX = self.screenWidth/2  + (self.r - self.penWidthC - self.penWidthS) * np.cos(np.radians(45))
        self.bottomRightY = self.screenHeight/2 + (self.r - self.penWidthC - self.penWidthS) * np.sin(np.radians(45))

        self.diff = self.bottomRightX - self.topLeftX

        pen.setCapStyle(Qt.SquareCap)

        SVSquare = self.SVSquare(self.hue)

        painter.drawPixmap(int(self.screenWidth/2 - self.diff/2), int(self.screenHeight/2 - self.diff/2),
                           QPixmap.fromImage(SVSquare))

        pen.setColor(QColor(0, 0, 0))
        pen.setWidth(self.penWidthB)

        painter.setPen(pen)

        xHue = self.r * np.cos(np.radians(self.hue - 90)) + self.screenWidth/2
        yHue = self.r * np.sin(np.radians(self.hue - 90)) + self.screenHeight/2

        painter.drawEllipse(QPointF(xHue, yHue), self.penWidthC/2, self.penWidthC/2)

        pen.setColor(QColor(self.val, self.val, self.val))
        pen.setWidth(self.penWidthB)

        painter.setPen(pen)

        topLeftRectX = min(max(self.topLeftX + self.sat*(self.diff/255) - self.penWidthC/2, 0), self.topLeftX + self.diff - self.penWidthC/2)
        topLeftRectY = min(max(self.bottomRightY - (255-self.val)*(self.diff/255) - self.penWidthC/2, 0), self.bottomRightY - self.penWidthC/2)

        painter.drawRect(QRectF(min(max(topLeftRectX, self.topLeftX), self.topLeftX + self.diff - self.penWidthC),
                                min(max(topLeftRectY, self.topLeftY), self.topLeftY + self.diff - self.penWidthC),
                                self.penWidthC,
                                self.penWidthC))

    def mouseMoveEvent(self, event):
        pos = event.pos()

        x = event.x()
        y = event.y()

        xD = x - self.screenWidth/2 + self.diff/2
        yD = y - self.screenHeight/2 + self.diff/2

        xD2 = x - self.screenWidth/2
        yD2 = y - self.screenHeight/2
        
        r     = np.sqrt(xD2**2 + yD2**2)
        theta = np.angle(xD2 + 1j*yD2)

        if self.changing == "hue":
            self.hue = int(np.degrees(theta) + 90) % 360
        elif self.changing == "satVal":
            self.sat = min(max(0, int(xD * 255/self.diff)), 255)
            self.val = min(max(0, int(yD * 255/self.diff)), 255)

        self.update()

    def mousePressEvent(self, event):
        pos = event.pos()

        x = event.x()
        y = event.y()

        xD = x - self.screenWidth/2 + self.diff/2
        yD = y - self.screenHeight/2 + self.diff/2

        xD2 = x - self.screenWidth/2
        yD2 = y - self.screenHeight/2
        
        r     = np.sqrt(xD2**2 + yD2**2)
        theta = np.angle(xD2 + 1j*yD2)
        
        if r < (self.r + self.penWidthC/2) and r > (self.r - self.penWidthC/2):
            self.changing = "hue"
        elif x > self.topLeftX - self.penWidthS and x < self.bottomRightX + self.penWidthS and y > self.topLeftY - self.penWidthS and y < self.bottomRightY + self.penWidthS:
            self.changing = "satVal"
        else:
            self.chaing = None

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

c = colorwheel()

app.exec_()
