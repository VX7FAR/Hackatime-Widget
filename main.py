import json
import data_n_conn
import datetime

#                           Prints data
hackatime_Data = data_n_conn.get_Data_from_hackatime("summary", "2026-12-12", "2026-12-12")
with open("Stats.json", "w") as file:
    json.dump(hackatime_Data, file, indent=4)

# today_Date = datetime.datetime.now().isoformat()[0:10]
# print(today_Date)