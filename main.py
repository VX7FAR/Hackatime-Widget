import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout

projects = [
    ("Medscene", "12h 30m"),
    ("Hackatime", "8h 15m"),
    ("Unity", "5h 40m")
]

light_clr = "#1A1B27"
dark_clr = "#10111A"
border_clr = "#434556"
highlight_text = "#CBA7F7"

def new_elided_qlabel(title: str, width: int):
    label = QLabel(title)
    metric = QFontMetrics(label.font())
    shortened = metric.elidedText(label.text(), Qt.TextElideMode.ElideRight, width)
    label.setText(shortened)
    return label

class HeadBox(QWidget):
    def __init__(self, text_label:str, sizey: int, font: int = 25, weight: int = 400):
        super().__init__()

        self.setStyleSheet(f"""
            background-color: {light_clr};
            border: 2px solid {border_clr};
        """)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(sizey)

        self.boxlayout = QHBoxLayout(self)
        self.boxlayout.setContentsMargins(2,2,2,2)

        self.title = QLabel("Today: " + text_label)
        self.title.setStyleSheet(f"font-size: {font}px; font-weight: {weight}; border-radius: 5px; color: {highlight_text}")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.boxlayout.addWidget(self.title)
        self.setLayout(self.boxlayout)

        pass

class list_widget(QWidget):
    def __init__(self, data: dict, topbar_text: str):
        super().__init__()

        self.listbg = QWidget(self)
        self.listbg.setObjectName("gridborder")
        self.listbg.setStyleSheet("#gridborder { border: 2px solid " + border_clr + ";}")
        self.listbg.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        listarrangement = QVBoxLayout(self)
        listarrangement.setContentsMargins(3,3,3,3)

        self.setStyleSheet(f"background-color:{light_clr}; border-radius: 5px; border:")
        self.listlayout = QGridLayout(self)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        title = QLabel(topbar_text)
        title.setStyleSheet(f"font-size: 20px; color: {highlight_text}; font-weight: 600;")
        self.listlayout.addWidget(title, 0, 0, 1, 2, Qt.AlignmentFlag.AlignCenter)
        self.listlayout.setColumnStretch(0, 2.5)
        self.listlayout.setColumnStretch(1, 1.5)

        for index, (key, value) in enumerate(data):
            self.listlayout.addWidget(QLabel(key), index + 1,0)
            self.listlayout.addWidget(QLabel(value), index + 1,1, Qt.AlignmentFlag.AlignRight)
        self.listlayout.setSpacing(7)

        self.listbg.setLayout(self.listlayout)
        listarrangement.addWidget(self.listbg)
        listarrangement.addWidget(self)
        self.setLayout(listarrangement)
        pass
        
  
app = QApplication(sys.argv)

window = QWidget()
# window.setWindowFlag(Qt.WindowType.FramelessWindowHint)
window.setContentsMargins(0,0,0,0)
window.setStyleSheet(f"background-color: {dark_clr}; margin: 0%")
window.setFixedWidth(547)

mainlayout = QVBoxLayout()
topbox = QHBoxLayout()
bottombox = QHBoxLayout()

# TOP SECTION OF WIDGET
topbox.setContentsMargins(0,0,0,0)
topbox.setSpacing(0)
topbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
timelabel = HeadBox("00h 00min", 75, 35, 800)
topbox.addWidget(timelabel)

#BOTTOM SECTION OF WIDGET
box1 = list_widget(projects, "PROJECTS")
box2 = list_widget(projects, "LANGUAGES")
box3 = list_widget(projects, "EDITORS")
bottombox.addWidget(box1)
bottombox.addWidget(box2)
bottombox.addWidget(box3)
bottombox.setContentsMargins(0,0,0,0)
bottombox.setSpacing(0)

# MAIN ARRANGEMENT
mainlayout.addLayout(topbox)
mainlayout.addLayout(bottombox)
mainlayout.setSpacing(0)
mainlayout.setContentsMargins(2,2,2,2)
window.setLayout(mainlayout)
window.show()


print(window.size())
app.exit(app.exec())