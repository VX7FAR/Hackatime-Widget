import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy

light_clr = "#3B4E68"
dark_clr = "#1A222E"

def new_elided_text(title: str, width: int):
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

class List_box(QWidget):
    def __init__(self):
        super().__init__()

        self.setStyleSheet(f"background-color: {light_clr}; border-radius: 5px;")

        self.list_layout = QVBoxLayout(self)
        self.list_layout.setContentsMargins(2,2,2,2)
        # self.setFixedSize(100, 50)

        self.title = "ABCDEFadwbnadmab"
        self.label = new_elided_text("aa", 50)

        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.list_layout.addWidget(self.label)
        self.setLayout(self.list_layout)
        
  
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
box1 = List_box()
box2 = List_box()
box3 = List_box()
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