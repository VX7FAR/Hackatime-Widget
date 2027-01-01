import sys
import json
from dataclasses import dataclass
import windows_stuff as wind
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout
import graphics
import data_n_conn as conn

bg = graphics.theme_colours["bg"]  
main = graphics.theme_colours["main"]
border = graphics.theme_colours["border"]    
highlight = graphics.theme_colours["highlight"]
wind.store_credentials()
frame_Delay_ms = 10000

todays_Date = conn.fetch_today_date()
settings_open = False

app = QApplication(sys.argv)

def event_func():
    if settings_open:
        print("Settings open")
        return False
    data = conn.get_total_Data(todays_Date)
    timelabel.title.setText("#" + str(data["rank"]) + " | Today: " + str(data["total_hours"]) + "h " + str(data["total_minutes"]) + "m")
    if data["data_Fetched"] == "false":
        timelabel.title.setText("INVALID API/PRIVATE ACCOUNT")
        return False
    box1.update_info(data["projects"])
    box2.update_info(data["languages"])
    return True
    pass
timer = QTimer()


# data = conn.get_total_Data(todays_Date)
# conn.write_Data_to_json(data, "Stats.json")
with open("Stats.json", "r") as file:
    data = json.load(file)

#region systemtray

def on_setting_close():
    global settings_open
    settings_open = False
    print("Setting closed")

def setting_window():
    global settings_open
    settings_open = True

    settings.show()
    print("Settings open")

tray = wind.systemtray(setting_window)
settings = graphics.Settings_QWidget()
settings.close_signal.connect(on_setting_close)
tray.setactive()

#endregion


#region uiworking



window = QWidget()
window.setWindowFlag(Qt.WindowType.FramelessWindowHint)
window.setContentsMargins(0,0,0,0)
window.setStyleSheet(f"background-color: {main}; margin: 0%")
window.setFixedWidth(600)

mainlayout = QVBoxLayout()
topbox = QHBoxLayout()
bottombox = QHBoxLayout()


# TOP SECTION OF WIDGET
topbox.setContentsMargins(0,0,0,0)
topbox.setSpacing(0)
topbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
timelabel = graphics.HeadBox("#" + str(data["rank"]) + " | Today: " + str(data["total_hours"]) + "h " + str(data["total_minutes"]) + "m",  75, 35, 800)
if data["data_Fetched"] == "false":
    timelabel.title.setText("INVALID API/PRIVATE ACCOUNT")
    
topbox.addWidget(timelabel)

#BOTTOM SECTION OF WIDGET
box1 = graphics.list_widget(data["projects"], "PROJECTS")
box2 = graphics.list_widget(data["languages"], "LANGUAGES (ALL)")
bottombox.addWidget(box1)
bottombox.addWidget(box2)
bottombox.setContentsMargins(0,0,0,0)
bottombox.setSpacing(0)

# MAIN ARRANGEMENT
mainlayout.addLayout(topbox)
mainlayout.addLayout(bottombox)
mainlayout.setSpacing(0)
mainlayout.setContentsMargins(2,2,2,2)
window.setLayout(mainlayout)
window.show()

timer.timeout.connect(event_func)
timer.start(frame_Delay_ms)


sys.exit(app.exec())

#endregion  