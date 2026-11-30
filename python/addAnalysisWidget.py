from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from analysisDialog import analysisDialog

class addAnalysisWidget(QWidget):
    def __init__(self, parent, pos = None):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())
        self.setStyleSheet("border: 1px solid #455364")

        self.label     = QLabel(self)
        self.layoutPos = pos

        self.label.setText("+")
        
        self.label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.label.setAlignment(Qt.AlignCenter)

        self.layout().setAlignment(Qt.AlignCenter)
        self.layout().addWidget(self.label)

    def mousePressEvent(self, event):
        self.analysisDialog = analysisDialog(self)

        self.analysisDialog.show()
