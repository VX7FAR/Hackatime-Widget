# USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC       "2026-12-10", "2026-12-11"
import json
import data_n_conn
import datetime
import dataclasses
from dataclasses import dataclass

@dataclass
class Project:
    name: str
    hours: str
    minutes: int

data_json = {
    "username" : "VEX7FAR",
    "user_id" : 0,
    "total_hours" : 0,
    "total_minutes" : 0,
    "projects" : []
}

today_date = data_n_conn.fetch_today_date()#
test_Date = "2026-12-10"

#                           Prints data
hackatime_Data = data_n_conn.get_Data_from_hackatime("user_data", test_Date)
with open("Stats.json", "w") as file:
    json.dump(hackatime_Data, file, indent=4)

data_json["username"] = hackatime_Data["data"]["username"]
data_json["user_id"] = hackatime_Data["data"]["id"]

hackatime_Data = data_n_conn.get_Data_from_hackatime("summary", test_Date)
data_json["total_hours"] = hackatime_Data["data"][0]["grand_total"]["hours"]
data_json["total_minutes"] = hackatime_Data["data"][0]["grand_total"]["minutes"]

for p in hackatime_Data["data"][0]["projects"]:
    temp_project = Project(p["name"], p["hours"], p["minutes"])
    data_json["projects"].append(dataclasses.asdict(temp_project))


with open("temp.json", "w") as file:
    json.dump(data_json, file, indent=4)