from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

import random
import sys

class asdajfbasjf(QWidget):
    def __init__(self):
        QWidget.__init__(self)

        self.screenWidth  = app.primaryScreen().geometry().width()
        self.screenHeight = app.primaryScreen().geometry().height()

        self.cPixmap = QPixmap(self.screenWidth, self.screenHeight)
        self.cLabel  = QLabel(self)

        self.cLabel.setPixmap(self.cPixmap)
        self.cLabel.move(0, 0)
        self.cLabel.setFixedSize(self.screenWidth, self.screenHeight)

        self.button = QPushButton("change color", self)

        self.button.clicked.connect(self.updateColor)

        self.paintLabel()

        self.showMaximized()

    def updateColor(self):
        color = QColor(random.randint(0, 255),
                       random.randint(0, 255),
                       random.randint(0, 255))

        effect = QGraphicsColorizeEffect()

        effect.setColor(color)

        self.cLabel.setGraphicsEffect(effect)

    def paintLabel(self):
        painter = QPainter(self.cPixmap)
        pen     = QPen(QColor(255, 0, 0))

        pen.setWidth(10)

        painter.setPen(pen)

        painter.drawEllipse(1000, 1000, 50, 50)

        self.cLabel.setPixmap(self.cPixmap)

    def paintEvent(self, event):
        painter = QPainter(self)
        pen     = QPen()

        pen.setWidth(10)

        painter.setPen(pen)

        painter.drawEllipse(1000, 1000, 50, 50)

def excepthook(e, v, t):
    return sys.__excepthook__(e, v, t)

sys.excepthook = excepthook

app = QApplication([])

p = asdajfbasjf()

app.exec_()
