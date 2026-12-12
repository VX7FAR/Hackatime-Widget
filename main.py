# USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC       "2026-12-10", "2026-12-11"
import json
import data_n_conn
import datetime
from dataclasses import dataclass

@dataclass
class Project:
    name: str
    hours: int
    minutes: int

projects = []

today_date = data_n_conn.fetch_today_date()

#                           Prints data
hackatime_Data = data_n_conn.get_Data_from_hackatime("detailed_stats", "MediScene")

with open("Stats.json", "w") as file:
    json.dump(hackatime_Data, file, indent=4)

with open("Stats.json", "r") as file:
    user_Data = json.load(file)

# data = user_Data["data"][0]["projects"]

# for temp_project in data:
#     projects.append(Project(temp_project["name"], temp_project["hours"], temp_project["minutes"]))

# print(projects)