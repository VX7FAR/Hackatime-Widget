import http.client
import json
import datetime

username = "VEX7FAR"


def get_Data_from_hackatime(to_fetch: str, str1: str = "", str2: str = ""):
    fetch_path = ""
    api = open("api.txt", "r").readline()
    

    match to_fetch:
        case "user_data":
            fetch_path = f"/api/hackatime/v1/users/{username}"
            print("USER DATA PROVIED")

        case "detailed_stats":
            fetch_path = f"/api/v1/users/{username}/stats"
            print("DETAILED STATS FETCHED")

        case "summary":
            if str2 == "":
                str2 = str1
            fetch_path = f"/api/hackatime/v1/users/{username}/summaries?start={str1}&end={str2}"
            print("SUMMARIES ADDED")

        case "status_bar":
            fetch_path = f"/api/hackatime/v1/users/{username}/statusbar/today"
            print("TODAY'S STATUS BAR FETCHED")

        case "a_week_stats":
            fetch_path = f"/api/hackatime/v1/users/{username}/stats/last_7_days"
            print("WEEK'S DATA FETCHED")

        case "project_stats":
            # Fetches hours and languages in a specific project on a
            fetch_path = f"/api/v1/users/{username}/stats?filter_by_project={str1}"

        case "all_projects":
            fetch_path = f"/api/v1/users/{username}/projects"
            print("PROJECTS FETCHED")

        case "test":    
            fetch_path = "/api/hackatime/v1/users/current/statusbar/today"
            # fetch_path = "/api/v1/my/heartbeats/most_recent"

        case _:
            print("Invalid input")
            return

    conn = http.client.HTTPSConnection("hackatime.hackclub.com")
    
    headers = {
    "Authorization": f"Bearer {api}"
    }

    conn.request(
        "GET", fetch_path, headers=headers,
    )

    response = conn.getresponse()
    fetched_data = json.loads(response.read().decode())
    conn.close()

    return fetched_data

def fetch_today_date():
    return datetime.datetime.utcnow().isoformat()[0:10]

def write_Data_to_json(data, filename : str, ind : int = 4):
    with open(filename, "w") as file:
        json.dump(data, file, indent=ind)


# @dataclass
# class Project:
#     name: str
#     hours: str
#     minutes: int


# data_json = {
#     "username" : "VEX7FAR",
#     "user_id" : 0,
#     "total_hours" : 0,
#     "total_minutes" : 0,
#     "projects" : []
# }

# data_json["username"] = hackatime_Data["data"]["username"]
# data_json["user_id"] = hackatime_Data["data"]["id"]

# hackatime_Data = data_n_conn.get_Data_from_hackatime("summary", today_date)
# data_json["total_hours"] = hackatime_Data["data"][0]["grand_total"]["hours"]
# data_json["total_minutes"] = hackatime_Data["data"][0]["grand_total"]["minutes"]

# for p in hackatime_Data["data"][0]["projects"]:
#     temp_project = Project(p["name"], p["hours"], p["minutes"])
#     data_json["projects"].append(dataclasses.asdict(temp_project))


# with open("temp.json", "w") as file:
#     json.dump(data_json, file, indent=4)

hackatime_Data = get_Data_from_hackatime("test")
print(hackatime_Data)