import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout

projects = [
    ("Medscene", "12h 30m"),
    ("Hackatime", "8h 15m"),
    ("Unity", "5h 40m")
]

light_clr = "#3B4E68"
dark_clr = "#1A222E"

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
        """)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(sizey)

        self.boxlayout = QHBoxLayout(self)
        self.boxlayout.setContentsMargins(2,2,2,2)

        self.title = QLabel(text_label)
        self.title.setStyleSheet(f"font-size: {font}px; font-weight: {weight}; border-radius: 5px;")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.boxlayout.addWidget(self.title)
        self.setLayout(self.boxlayout)

        pass

class list_widget(QWidget):
    def __init__(self, data: dict):
        super().__init__()

        self.listbg = QWidget(self)
        self.listbg.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        # self.listbg.setContentsMargins(0,0,0,0)
        listarrangement = QVBoxLayout(self)
        # listarrangement.setSpacing(0)
        listarrangement.setContentsMargins(3,3,3,3)

        self.setStyleSheet(f"background-color:{light_clr}; border-radius: 5px;")
        self.listlayout = QGridLayout(self)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        # self.listlayout.addWidget(QLabel("MEDISCENE"), 0,0)
        # self.listlayout.addWidget(QLabel("10hr 20m"), 0,1, Qt.AlignmentFlag.AlignRight)
        # self.listlayout.addWidget(QLabel("MEDISCENE"), 1,0)
        # self.listlayout.addWidget(QLabel("10hr 20m"), 1,1, Qt.AlignmentFlag.AlignRight)
        # self.listlayout.addWidget(QLabel("MEDISCENE"), 2,0)
        # self.listlayout.addWidget(QLabel("10hr 20m"), 2,1, Qt.AlignmentFlag.AlignRight)

        for index, (key, value) in enumerate(data):
            self.listlayout.addWidget(QLabel(key), index,0)
            self.listlayout.addWidget(QLabel(value), index,1, Qt.AlignmentFlag.AlignRight)


        self.listlayout.setColumnStretch(0,2.5)
        self.listlayout.setColumnStretch(1,1.5)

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
timelabel = HeadBox("00h 00min", 50, 25, 700)
topbox.addWidget(timelabel)

#BOTTOM SECTION OF WIDGET
box1 = list_widget(projects)
box2 = list_widget(projects)
box3 = list_widget(projects)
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