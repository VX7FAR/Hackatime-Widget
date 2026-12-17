import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout

class HeadBox(QWidget):
    def __init__(self, text_label:str, sizex: int, sizey: int, font: int = 25, weight: int = 400):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.setStyleSheet("""
            background-color: cadetblue;
            margin: 0%;
        """)

        self.layout = QHBoxLayout(self)
        # self.setContentsMargins(10,10,10,10)

        self.title = QLabel(text_label)
        self.title.setStyleSheet(f"font-size: {font}px; font-weight: 700;")

        # self.setFixedSize(sizex, sizey)
        self.layout.addWidget(self.title)
        self.setLayout(self.layout)

        pass
  
app = QApplication(sys.argv)
window = QWidget()
mainlayout = QVBoxLayout()
topbox = QHBoxLayout()

timelabel = HeadBox("00h 00min", 100, 50, 25, 700)
desc = HeadBox("Across mediscene, and,a da dn,mnedd", 200, 50, 15, 400)

topbox.setContentsMargins(0,0,0,0)
topbox.setSpacing(0)
topbox.addWidget(timelabel)
topbox.addWidget(desc)
window.setLayout(topbox)
window.show()

print(window.size())

app.exit(app.exec())