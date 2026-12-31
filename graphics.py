import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout

theme_colours = {
    "bg" : "#1A1B27",
    "main" : "#10111A",
    "border" : "#434556",
    "highlight" : "#CBA7F7"
}


class HeadBox(QWidget):
    def __init__(self, text_label:str, sizey: int, font: int = 25, weight: int = 400):
        super().__init__()

        self.setStyleSheet(f"""
            background-color: {theme_colours["bg"]};
            border: 2px solid {theme_colours["border"]};
        """)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(sizey)

        self.boxlayout = QHBoxLayout(self)
        self.boxlayout.setContentsMargins(2,2,2,2)

        self.title = QLabel(text_label)
        self.title.setStyleSheet(f"font-size: {font}px; font-weight: {weight}; border-radius: 5px; color: " + theme_colours["highlight"] + ";")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.boxlayout.addWidget(self.title)
        self.setLayout(self.boxlayout)

        pass

class list_widget(QWidget):
    toptext = ""
    def __init__(self, data: dict, topbar_text: str):
        super().__init__()
        self.toptext = topbar_text

        self.listbg = QWidget(self)
        self.listbg.setObjectName("gridborder")
        self.listbg.setStyleSheet("#gridborder { border: 2px solid " + theme_colours["border"] + ";}")
        self.listbg.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        listarrangement = QVBoxLayout(self)
        listarrangement.setContentsMargins(3,3,3,3)

        self.setStyleSheet(f"background-color: " + theme_colours["bg"] + "; border-radius: 5px; border:")
        self.listlayout = QGridLayout(self)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self.title = QLabel(self.toptext)
        self.title.setStyleSheet(f"font-size: 20px; color:" + theme_colours['highlight'] + "; font-weight: 600;")
        self.listlayout.addWidget(self.title, 0, 0, 1, 2, Qt.AlignmentFlag.AlignCenter)
        self.listlayout.setColumnStretch(0, 2.5)
        self.listlayout.setColumnStretch(1, 1.5)

        # print(data)
        for index, (key, value) in enumerate(data.items()):
            self.listlayout.addWidget(QLabel(key), index + 1, 0)
            self.listlayout.addWidget(QLabel(value), index + 1, 1, Qt.AlignmentFlag.AlignRight)

        self.listlayout.setSpacing(7)

        self.listbg.setLayout(self.listlayout)
        listarrangement.addWidget(self.listbg)
        listarrangement.addWidget(self)
        self.setLayout(listarrangement)
        pass

    def update_info(self, data : dict):
        self.title.setText(self.toptext)
        for index, (key, value) in enumerate(data.items()):
            self.listlayout.addWidget(QLabel(key), index + 1, 0)
            self.listlayout.addWidget(QLabel(value), index + 1, 1, Qt.AlignmentFlag.AlignRight)

class InputBar(QWidget):
    def __init__(self):
        super().__init__()
        self.menuname = "Settings - Hackatime Widget"
        self.label = QLabel("text")
        self.setStyleSheet("background-color: #547851;")

        self.boxlayout = QHBoxLayout(self)
        self.boxlayout.addWidget(self.label)
        self.setLayout(self.boxlayout)
        # self.show()
        
        pass