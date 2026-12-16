import json
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QApplication, QVBoxLayout, QHBoxLayout

class GUIManager(QWidget):
    def __init__(self, qapp  : QApplication):
        super().__init__()
        self.app = qapp
        self.mainlayout = QHBoxLayout()

        self.infolayout = QVBoxLayout()
        self.title = QLabel("Title")
        self.title.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
        self.title.setStyleSheet("font-weight: 700; font-size: 50px; padding: 0px;")
        self.title.setFixedSize(300, 200)

        self.desc = QLabel("Description")
        self.desc.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.desc.setStyleSheet("font-size: 25px; padding: 0px;")
        self.desc.setFixedSize(300, 200)

        self.lay = QVBoxLayout()
        self.test_text = QLabel("ANDWAWD")
        self.test_text.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.test_text.setStyleSheet("font-size: 25px; padding: 0px;")
        self.test_text.setFixedSize(300, 200)


        self.setFixedSize(600,400)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        pass

    def render(self):
        self.infolayout.addWidget(self.title)
        self.infolayout.addWidget(self.desc)
        self.lay.addWidget(self.test_text)

        self.mainlayout.addLayout(self.infolayout)
        self.mainlayout.addLayout(self.lay)

        self.setLayout(self.mainlayout)
        self.show()
        self.app.exec()



with open("temp.json", "r") as file:
    user_Data = json.load(file)

hc_app = QApplication(sys.argv)
gui = GUIManager(hc_app)
gui.render()