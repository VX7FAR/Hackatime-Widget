import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QPainter, QColor, QPen, QFontMetrics
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QSizePolicy, QGridLayout
import graphics
import data_n_conn as conn
from dataclasses import dataclass
import json

todays_Date = conn.fetch_today_date()

bg = graphics.theme_colours["bg"]  
main = graphics.theme_colours["main"]
border = graphics.theme_colours["border"]    
highlight = graphics.theme_colours["highlight"]
  

temp_dict = []


data_json = {
    "username" : "VEX7FAR",
    "user_id" : 0,
    "rank" : 0,
    "total_hours" : 0,
    "total_minutes" : 0,
    "projects" : [],
    "languages" : []
}

hackatimedata = conn.get_Data_from_hackatime("user_data")
conn.username = hackatimedata["data"]["username"]

# #region datafetch
# User info
hackatimedata = conn.get_Data_from_hackatime("summary", todays_Date)
data_json["total_hours"] = hackatimedata["data"][0]["grand_total"]["hours"]
data_json["total_minutes"] = hackatimedata["data"][0]["grand_total"]["minutes"]

#Project and hours
hackatimedata = conn.get_Data_from_hackatime("summary", todays_Date)
for p in hackatimedata["data"][0]["projects"]:
    temp_dict = ({
        "name" : p["name"],
        "hours" : str(p["hours"]),
        "minutes" : str(p["minutes"])
    })
    data_json["projects"].append(temp_dict)

# Lang and userdata
hackatimedata = conn.get_Data_from_hackatime("detailed_stats")
data_json["username"] = hackatimedata["data"]["username"]
data_json["user_id"] = hackatimedata["data"]["user_id"]
for p in hackatimedata["data"]["languages"][:5]:
    temp_dict = ({
        "name" : p["name"],
        "hours" : str(p["hours"]),
        "minutes" : str(p["minutes"])
    })
    data_json["projects"].append(temp_dict)

# Rank fetcher
hackatimedata = conn.get_Data_from_hackatime("rank")
for username in hackatimedata["entries"]:
    if username["user"]["username"] == "VEX7FAR":
        data_json["rank"] = username["rank"]

conn.write_Data_to_json(data_json, "Stats.json")
#endregion

#region uiworking

# app = QApplication(sys.argv)

# window = QWidget()
# window.setWindowFlag(Qt.WindowType.FramelessWindowHint)
# window.setContentsMargins(0,0,0,0)
# window.setStyleSheet(f"background-color: {main}; margin: 0%")
# window.setFixedWidth(547)

# mainlayout = QVBoxLayout()
# topbox = QHBoxLayout()
# bottombox = QHBoxLayout()

# # TOP SECTION OF WIDGET
# topbox.setContentsMargins(0,0,0,0)
# topbox.setSpacing(0)
# topbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
# timelabel = graphics.HeadBox("00h 00min", 75, 35, 800)
# topbox.addWidget(timelabel)

# #BOTTOM SECTION OF WIDGET
# box1 = graphics.list_widget(projects, "PROJECTS")
# box2 = graphics.list_widget(projects, "LANGUAGES")
# box3 = graphics.list_widget(projects, "EDITORS")
# bottombox.addWidget(box1)
# bottombox.addWidget(box2)
# bottombox.addWidget(box3)
# bottombox.setContentsMargins(0,0,0,0)
# bottombox.setSpacing(0)

# # MAIN ARRANGEMENT
# mainlayout.addLayout(topbox)
# mainlayout.addLayout(bottombox)
# mainlayout.setSpacing(0)
# mainlayout.setContentsMargins(2,2,2,2)
# window.setLayout(mainlayout)
# window.show()

# print(window.size())
# app.exit(app.exec())

#endregion