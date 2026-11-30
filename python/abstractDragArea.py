from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

class abstractDragArea(QWidget):
    def __init__(self, parent = None):
        QWidget.__init__(self, parent)

        self.setLayout(QGridLayout())

        self.setAcceptDrops(True)
        self.target = None       

    def getIndex(self, pos):
        for i in range(self.layout().count()):
            if self.layout().itemAt(i).geometry().contains(pos) and i != self.target:
                return i

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.target = self.getIndex(event.windowPos().toPoint())
        else:
            self.target = None

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton and self.target is not None:
            drag     = QDrag(self.layout().itemAt(self.target).widget())
            pixmap   = self.layout().itemAt(self.target).widget().grab()
            mimeData = QMimeData()
            
            mimeData.setImageData(pixmap)
            
            drag.setMimeData(mimeData)
            drag.setPixmap(pixmap)
            drag.setHotSpot(event.pos() - drag.parent().pos())
            
            drag.exec_()

    def mouseReleaseEvent(self, event):
        self.target = None

    def dragEnterEvent(self, event):
        if event.mimeData().hasImage():
            event.accept()
        else:
            event.ignore()

    def dropEvent(self, event):
        if not event.source().geometry().contains(event.pos()):
            source = self.getIndex(event.pos())
            
            if source is None:
                return

            i = max(self.target, source)
            j = min(self.target, source)
            
            p1 = self.layout().getItemPosition(i) 
            p2 = self.layout().getItemPosition(j)

            self.layout().addItem(self.layout().takeAt(i), *p2)
            self.layout().addItem(self.layout().takeAt(j), *p1)
