import windows_stuff as wind
import keyring
import data_n_conn as conn
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout, QLineEdit, QPushButton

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

class Settings_QWidget(QWidget):
    close_signal = Signal()
    api = keyring.get_password("HackatimeExtension", "api") or ""
    uname = keyring.get_password("HackatimeExtension", "username") or ""

    def __init__(self):
        super().__init__()
        # self.setFixedSize(400, 120)

        self.api_bar = inputbar("ENTER API HERE")
        self.api_bar.text_input.setText(self.api)
        self.api_bar.text_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.username_bar = inputbar("ENTER USERNAME")
        self.username_bar.text_input.setText(self.uname)

        self.info_button = QPushButton(self)
        self.info_button.setText("Check & Save")
        self.info_button.setFixedWidth(350)

        self.windowlayout = QVBoxLayout(self)

        self.api_input_layout = QVBoxLayout(self)
        self.api_input_layout.addWidget(self.api_bar)
        self.api_input_layout.addWidget(self.username_bar)
        self.api_input_layout.addWidget(self.info_button)

        self.info_button.pressed.connect(self.manage_Cred)

        self.windowlayout.addLayout(self.api_input_layout)
        self.setLayout(self.windowlayout)
        pass

    def manage_Cred(self):
        self.api = self.api_bar.text_input.text()
        self.uname = self.username_bar.text_input.text()
        wind.store_credentials(self.uname, self.api)
        pass

    def closeEvent(self, event):
        self.close_signal.emit()
        event.accept()

class inputbar(QWidget):
    def __init__(self, placeholdertext: str):
        super().__init__()

        self.text_input = QLineEdit(self)
        self.text_input.setPlaceholderText(placeholdertext)
        self.text_input.setFixedWidth(350)
        # self.text_input.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.text_input.returnPressed.connect(self.enter_pressed)


    def enter_pressed(self):
        print("Text is: " + self.text_input.text())
