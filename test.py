import json
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QApplication

with open("temp.json", "r") as file:
    data = json.load(file)

app = QApplication(sys.argv)
app.setQuitOnLastWindowClosed(False)

window = QWidget()
window.setFixedSize(400,500)

window.setWindowFlag(
    # Qt.WindowType.FramelessWindowHint |
    # Qt.WindowType.WindowStaysOnTopHint |
    Qt.WindowType.Widget
)

layout = QVBoxLayout()

label = QLabel("label")
layout.addWidget(label)
# label.show()
window.setLayout(layout)
window.show()

sys.exit(app.exec())