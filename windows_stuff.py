import keyring
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QApplication, QWidget, QLabel, QVBoxLayout
import sys
import graphics

class systemtray(QSystemTrayIcon):
    def __init__(self, setting_func: object):
        super().__init__()

        self.trayicon = QIcon("concept.png")
        self.setIcon(self.trayicon)
        self.setVisible(True)
        self.menu = QMenu()
        
        self.settings_action = QAction("Settings")
        self.settings_action.triggered.connect(setting_func)
        self.exit_Action = QAction("Exit")
        self.exit_Action.triggered.connect(sys.exit)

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