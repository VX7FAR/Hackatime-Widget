import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout
import graphics

projects = [
    ("Medscene", "12h 30m"),
    ("Hackatime", "8h 15m"),
    ("Medscene", "12h 30m"),
    ("Hackatime", "8h 15m"),
    ("Unity", "5h 40m")
]

bg = graphics.theme_colours["bg"]  
main = graphics.theme_colours["main"]
border = graphics.theme_colours["border"]    
highlight = graphics.theme_colours["highlight"]
  
app = QApplication(sys.argv)

window = QWidget()
window.setWindowFlag(Qt.WindowType.FramelessWindowHint)
window.setContentsMargins(0,0,0,0)
window.setStyleSheet(f"background-color: {main}; margin: 0%")
window.setFixedWidth(547)

mainlayout = QVBoxLayout()
topbox = QHBoxLayout()
bottombox = QHBoxLayout()

# TOP SECTION OF WIDGET
topbox.setContentsMargins(0,0,0,0)
topbox.setSpacing(0)
topbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
timelabel = graphics.HeadBox("00h 00min", 75, 35, 800)
topbox.addWidget(timelabel)

#BOTTOM SECTION OF WIDGET
box1 = graphics.list_widget(projects, "PROJECTS")
box2 = graphics.list_widget(projects, "LANGUAGES")
box3 = graphics.list_widget(projects, "EDITORS")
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