from PyQt5.QtCore    import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui     import *

from cWidgets import *

class slidersWidget(QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)

        self.setLayout(QVBoxLayout())

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.color = QColor(0, 0, 0)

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

        self.redSlider.slider.sliderMoved.connect(self.updateHsv)
        self.greenSlider.slider.sliderMoved.connect(self.updateHsv)
        self.blueSlider.slider.sliderMoved.connect(self.updateHsv)

        self.alphaSlider.slider.sliderMoved.connect(self.updateColor)

        self.hueSlider.slider.sliderMoved.connect(self.updateRgb)
        self.satSlider.slider.sliderMoved.connect(self.updateRgb)
        self.valSlider.slider.sliderMoved.connect(self.updateRgb)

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

    def updateHsv(self):
        red   = self.redSlider.value()
        green = self.greenSlider.value()
        blue  = self.blueSlider.value()

        color = QColor(red, green, blue)

        self.hueSlider.setValue(color.hue())
        self.satSlider.setValue(color.saturation())
        self.valSlider.setValue(color.value())

        self.updateColor()

    def updateRgb(self):
        hue = self.hueSlider.value()
        sat = self.satSlider.value()
        val = self.valSlider.value()

        color = QColor.fromHsv(hue, sat, val)

        self.redSlider.setValue(color.red())
        self.greenSlider.setValue(color.green())
        self.blueSlider.setValue(color.blue())

        self.updateColor()

    def updateColor(self):
        hue = self.hueSlider.value()
        sat = self.satSlider.value()
        val = self.valSlider.value()

        alpha = self.alphaSlider.value()

        self.color = QColor.fromHsv(hue, sat, val, alpha)

        self.parent().updateColorWheel(self.color)

    def updateSliders(self, color):
        red   = color.red()
        green = color.green()
        blue  = color.blue()

        alpha = color.alpha()

        hue = color.hue()
        sat = color.saturation()
        val = color.value()

        self.redSlider.setValue(red)
        self.greenSlider.setValue(green)
        self.blueSlider.setValue(blue)

        self.alphaSlider.setValue(alpha)

        self.hueSlider.setValue(hue)
        self.satSlider.setValue(sat)
        self.valSlider.setValue(val)
