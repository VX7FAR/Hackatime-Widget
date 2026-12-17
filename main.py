import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout

dark_clr = "#3B4E68"
light_clr = "#1A222E"

class HeadBox(QWidget):
    def __init__(self, text_label:str, sizex: int, sizey: int, font: int = 25, weight: int = 400):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.setStyleSheet(f"""
            background-color: {dark_clr};
        """)

        self.boxlayout = QHBoxLayout(self)
        self.boxlayout.setContentsMargins(4,4,4,4)

        self.title = QLabel(text_label)
        self.title.setStyleSheet(f"font-size: {font}px; font-weight: {weight}; border-radius: 5px;")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setFixedSize(sizex, sizey)

        self.boxlayout.addWidget(self.title)
        self.setLayout(self.boxlayout)

        pass
  
app = QApplication(sys.argv)
window = QWidget()
mainlayout = QVBoxLayout()
topbox = QHBoxLayout()

window.setContentsMargins(0,0,0,0)
window.setStyleSheet(f"background-color: {light_clr}; margin: 0%")
window.setFixedSize(525, 75)

timelabel = HeadBox("00h 00min", 175, 75, 25, 700)
desc = HeadBox("Across mediscene, and,a da dn,mnedd", 350, 75, 15, 400)

topbox.setContentsMargins(0,0,0,0)
topbox.setSpacing(0)

topbox.addWidget(timelabel)
topbox.addWidget(desc)
window.setLayout(topbox)
window.show()

print(window.size())

app.exit(app.exec())