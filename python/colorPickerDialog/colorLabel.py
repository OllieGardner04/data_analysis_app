from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

class colorLabel(QLabel):
    def __init__(self, parent):
        QLabel.__init__(self, parent)

    def updateColor(self, color):
        red   = color.red()
        green = color.green()
        blue  = color.blue()

        alpha = color.alpha()

        self.setStyleSheet(f"background-color: rgba({red}, {green}, {blue}, {alpha}); border: 1px solid white")

        
