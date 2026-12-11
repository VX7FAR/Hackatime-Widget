import json
import data_n_conn
import datetime

today_date = data_n_conn.fetch_today_date()

# USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC USE UTC       "2026-12-10", "2026-12-11"
#                           Prints data
hackatime_Data = data_n_conn.get_Data_from_hackatime("summary", "2026-12-10")

with open("Stats.json", "w") as file:
    json.dump(hackatime_Data, file, indent=4)

with open("Stats.json", "r") as file:
    user_Data = json.load(file)

data = user_Data["data"][0]

for project in data["projects"]:
    print(project["name"])