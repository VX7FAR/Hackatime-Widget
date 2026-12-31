import keyring
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QApplication, QWidget, QLabel, QVBoxLayout
import sys

def set_cred():
    print("SETTINGS")

def exit():
    print("Exit")
    sys.exit()

class systemtray(QSystemTrayIcon):
    def __init__(self):
        super().__init__()

        self.trayicon = QIcon("concept.png")
        self.setIcon(self.trayicon)
        self.setVisible(True)
        self.menu = QMenu()
        
        self.settings_action = QAction("Settings")
        self.settings_action.triggered.connect(set_cred)
        self.exit_Action = QAction("Exit")
        self.exit_Action.triggered.connect(exit)

        self.menu.addAction(self.settings_action)
        self.menu.addAction(self.exit_Action)
        pass

    def setactive(self):
        self.setContextMenu(self.menu)

def store_credentials():
    keyring.set_password(
        "HackatimeExtension", "username", "VEX7FAR"
    )

    keyring.set_password(
        "HackatimeExtension", "api", open("api.txt", "r").readline()
    )