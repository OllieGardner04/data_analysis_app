from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

class cToolButton(QToolButton):
    def __init__(self, parent, text = "", imgFP = None, imgW = 256, imgH = 256):
        QToolButton.__init__(self, parent)

        self.setText(text)

        if imgFP:
            self.img = QIcon(imgFP)

            self.setIcon(self.img)

            self.setIconSize(QSize(imgW, imgH))

class cFrame(QWidget):
    def __init__(self, parent, shape = QFrame.VLine, spacing = 10):
        QWidget.__init__(self, parent)

        if shape == QFrame.VLine:   self.setLayout(QHBoxLayout())
        elif shape == QFrame.HLine: self.setLayout(QVBoxLayout())

        self.layout().setSpacing(spacing)

        self.frame = QFrame()

        self.frame.setFrameShape(shape)

        self.layout().addWidget(self.frame)

class cDataTable(QTableWidget):
    def __init__(self, parent, dataset):
        QTableWidget.__init__(self, parent)

        self.dataset = dataset

        self.rows = len(self.dataset.index)
        self.cols = len(self.dataset.columns)

        self.setRowCount(self.rows)
        self.setColumnCount(self.cols)

        self.setHorizontalHeaderLabels(self.dataset.columns)

        for row in range(self.rows):
            for col in range(self.cols):
                self.setItem(row, col, QTableWidgetItem(str(self.dataset.iloc[row, col])))

    def sizeHint(self):
        return QSize(min(self.cols, 4)  * self.columnWidth(0) + self.horizontalHeader().sectionSize(0),
                     min(self.rows, 12) * self.rowHeight(0)   + self.verticalHeader().sectionSize(0))

class cDialog(QDialog):
    def __init__(self, parent = None, xScale = 1/3, yScale = 2/3):
        QDialog.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint, True)

        self.setMinimumWidth(int(self.mainWindow.screenWidth   * xScale))
        self.setMinimumHeight(int(self.mainWindow.screenHeight * yScale))

        self.resize(self.minimumSize())

    @property
    def mainWindow(self):
        window = self.window()

        while window.parent() is not None:
            window = window.parent().window()

        return window

class cLabelComboBox(QWidget):
    def __init__(self, parent, text = "", items = []):
        QWidget.__init__(self, parent)

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.setLayout(QHBoxLayout())

        self.label    = QLabel(self)
        self.comboBox = QComboBox(self)

        self.label.setText(text)
        self.comboBox.addItems(items)

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.comboBox)

class cSlider(QWidget):
    def __init__(self, parent, minVal = 0, maxVal = 10, initVal = 0):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.minVal  = minVal
        self.maxVal  = maxVal
        self.initVal = initVal

        self.label  = QLabel(self)
        self.slider = QSlider(self)

        self.slider.setRange(self.minVal, self.maxVal)
        self.slider.setValue(self.initVal)
        self.slider.setOrientation(Qt.Horizontal)

        self.label.setText(str(self.slider.value()))

        self.slider.valueChanged.connect(self.updateLabel)

        self.layout().addWidget(self.slider)
        self.layout().addWidget(self.label)

    def updateLabel(self):
        self.label.setText(str(self.slider.value()))

class cLabelSlider(QWidget):
    def __init__(self, parent, text = "", minVal = 0, maxVal = 10, initVal = 0):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.label  = QLabel(self)
        self.slider = QSlider(self)

        self.label.setText(text)

        self.slider.setRange(minVal, maxVal)
        self.slider.setValue(initVal)
        self.slider.setOrientation(Qt.Horizontal)

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.slider)

class cLabelSliderSpinBox(QWidget):
    def __init__(self, parent, text = "", minVal = 0, maxVal = 10, initVal = 0):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.label   = QLabel(self)
        self.slider  = QSlider(self)
        self.spinBox = QSpinBox(self)

        self.label.setText(text)

        self.slider.setRange(minVal, maxVal)
        self.spinBox.setRange(minVal, maxVal)

        self.slider.setValue(initVal)
        self.spinBox.setValue(initVal)

        self.slider.setOrientation(Qt.Horizontal)

        self.slider.valueChanged.connect(self.updateWidgets)
        self.spinBox.valueChanged.connect(self.updateWidgets)

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.slider)
        self.layout().addWidget(self.spinBox)

    def updateWidgets(self):
        if self.sender() == self.slider:
            self.spinBox.setValue(self.slider.value())
        elif self.sender() == self.spinBox:
            self.slider.setValue(self.spinBox.value())

    def setValue(self, value):
        self.slider.setValue(value)
        self.spinBox.setValue(value)

    def value(self):
        return self.slider.value()

class cCheckBoxLabels(QWidget):
    def __init__(self, parent, labels, initStates = None):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.layout().setAlignment(Qt.AlignTop)

        if initStates == None: initStates = [2 for i in labels]

        self.checkBoxLabels = []

        for i in range(len(labels)):
            checkBoxLabel = cCheckBoxLabel(self, labels[i], initStates[i])

            self.checkBoxLabels.append(checkBoxLabel)
            
            self.layout().addWidget(checkBoxLabel)

class cCheckBoxLabel(QWidget):
    def __init__(self, parent, text, initState = 2):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.layout().setAlignment(Qt.AlignLeft)

        self.label    = QLabel(self)
        self.checkBox = QCheckBox(self)

        self.label.setText(text)
        self.checkBox.setChecked(initState)

        self.layout().addWidget(self.checkBox)
        self.layout().addWidget(self.label)

class cRadioButtonLabel(QWidget):
    def __init__(self, parent, text, initState = 1):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.layout().setAlignment(Qt.AlignLeft)

        self.label       = QLabel(self)
        self.radioButton = QRadioButton(self)

        self.label.setText(text)
        self.radioButton.setChecked(initState)

        self.layout().addWidget(self.radioButton)
        self.layout().addWidget(self.label)

class cDistributionParamsWidget(QWidget):
    def __init__(self, parent, params):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        for param in params:
            paramWidget = cDistributionParamWidget(self, param)

            self.layout().addWidget(paramWidget)

class cDistributionParamWidget(QWidget):
    def __init__(self, parent, param):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.layout().setAlignment(Qt.AlignTop)

        self.param = param

        self.label = QLabel(self)

        self.buttonGroup = QButtonGroup(self)

        self.knownRadioButtonLabel = cRadioButtonLabel(self, "Known", 0)
        self.valueLineEdit         = QLineEdit(self)

        self.unknownRadioButtonLabel = cRadioButtonLabel(self, "Unknown", 1)
##        self.methodSelectionComboBox = QComboBox(self)

        self.valueLineEdit.editingFinished.connect(self.parent().parent().createPlotItem)
        self.unknownRadioButtonLabel.radioButton.toggled.connect(self.parent().parent().createPlotItem)

        self.buttonGroup.addButton(self.knownRadioButtonLabel.radioButton)
        self.buttonGroup.addButton(self.unknownRadioButtonLabel.radioButton)

        self.label.setText(self.param)

##        self.methodSelectionComboBox.addItems(["MOM", "MLE"])

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.knownRadioButtonLabel)
        self.layout().addWidget(self.valueLineEdit)
        self.layout().addWidget(self.unknownRadioButtonLabel)
##        self.layout().addWidget(self.methodSelectionComboBox)

class cLabelLineEdit(QWidget):
    def __init__(self, parent, labelText, lineEditText = ""):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.label    = QLabel(self)
        self.lineEdit = QLineEdit(self)

        self.label.setText(labelText)
        self.lineEdit.setText(lineEditText)

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.lineEdit)

class cLabelSpinBox(QWidget):
    def __init__(self, parent, text = "", minVal = 0, maxVal = 10, initVal = 0):
        QWidget.__init__(self, parent)

        self.setLayout(QHBoxLayout())

        self.label   = QLabel(self)
        self.spinBox = QSpinBox(self)

        self.label.setText(text)

        self.spinBox.setRange(minVal, maxVal)
        self.spinBox.setValue(initVal)

        self.layout().addWidget(self.label)
        self.layout().addWidget(self.spinBox)

class cRadioButtonLabelGroup(QWidget):
    def __init__(self, parent, text, initStates = None, orientation = "vertical"):
        QWidget.__init__(self, parent)

        if orientation == "vertical":
            self.setLayout(QVBoxLayout())
        elif orientation == "horizontal":
            self.setLayout(QHBoxLayout())

        self.text = text
        self.initStates = initStates

        if self.initStates == None:
            self.initStates = [0 for i in self.text]

            self.initStates[0] = 1

        self.radioButtonLabels = []

        for i in range(len(text)):
            radioButtonLabel = cRadioButtonLabel(self, text[i], self.initStates[i])

            self.radioButtonLabels.append(radioButtonLabel)

            self.layout().addWidget(radioButtonLabel)

        self.radioButtonGroup = QButtonGroup()

        for i in self.radioButtonLabels:
            self.radioButtonGroup.addButton(i.radioButton)

class cRadioButtonGroupWidget(QWidget):
    def __init__(self, parent, text, widgets):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.text    = text
        self.widgets = widgets

        self.textButtonWidgets = []

        for i in range(len(self.text)):
            buttonWidget = cRadioButtonLabel(self, text[i])

            self.textButtonWidget.append(buttonWidget)

            self.layout().addWidget(buttonWidget)
            self.layout().addWidget(self.widgets[i])

        self.radioButtonGroup = QButtonGroup(self)

        for i in self.textButtonWidgets:
            self.radioButtonGroup.addButton(i.radioButton)
