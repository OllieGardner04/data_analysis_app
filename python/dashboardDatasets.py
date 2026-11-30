from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

##from datasetTableDialog import datasetTableDialog
from dataManipulation   import dataManipulationDialog

from cWidgets import *

class dashboardDatasets(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.datasets     = []
        self.datasetNames = []

        self.counter = 0

        self.layout().setAlignment(Qt.AlignTop)

        self.initUI()

    def initUI(self):
        self.headerLabel = QLabel(self)
        self.headerFrame = cFrame(self, QFrame.HLine)

        self.headerLabel.setText("Datasets")
        self.headerLabel.setAlignment(Qt.AlignCenter)

        self.layout().addWidget(self.headerLabel)
        self.layout().addWidget(self.headerFrame)
        
    def addDataset(self, dataset, filePath, fileName, fileType):
        fileNameCount = 0

        for i in self.datasetNames:
            if i.startswith(fileName):
                fileNameCount += 1

        if fileNameCount > 0:
            fileName += f"({fileNameCount})"
            
        self.datasets.append(dataset)
        self.datasetNames.append(fileName)
        
        self.datasetWidget = datasetWidget(self, dataset, filePath, fileName, fileType, self.counter)

        self.counter += 1
        
        self.layout().addWidget(self.datasetWidget)

class datasetWidget(QWidget):
    def __init__(self, parent, dataset, filePath, fileName, fileType, index):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.label = QLabel(self)

##        self.label.setFixedWidth(self.parent().width())
        self.label.setText(fileName + fileType)
        self.label.setToolTip(filePath)

        self.layout().addWidget(self.label)

        self.dataManipulationDialog = dataManipulationDialog(self, dataset, index)

    def mouseDoubleClickEvent(self, event):
        self.dataManipulationDialog.show()
        self.dataManipulationDialog.dataManipulationWidget.setData()

    def updateDataset(self, dataset, index):        
        self.parent().datasets[index] = dataset
