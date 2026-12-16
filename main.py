import json
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QApplication, QVBoxLayout

with open("temp.json", "r") as file:
    user_Data = json.load(file)

app = QApplication(sys.argv)
window = QWidget()
layout = QVBoxLayout()
window.setFixedSize(600,400)
window.setWindowFlags(
    Qt.WindowType.FramelessWindowHint
)

label = QLabel("Text")
layout.addWidget(label)
label.setStyleSheet("color: #092941; font-size : 50px;")
label.setAlignment(Qt.AlignmentFlag.AlignCenter)

window.setLayout(layout)
window.show()
app.exec()