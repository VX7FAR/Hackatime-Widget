import http.client
import json
import datetime
import keyring
import windows_stuff as wind


def get_Data_from_hackatime(to_fetch: str, str1: str = "", str2: str = ""):
    fetch_path = ""
    username = keyring.get_password("HackatimeExtension", "username")
    api = keyring.get_password("HackatimeExtension", "api")
    # api = open("api.txt", "r").readline()

    match to_fetch:
        case "user_data":
            fetch_path = f"/api/hackatime/v1/users/%7Bid%7D"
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

        case "rank":
            fetch_path = "/api/v1/leaderboard/daily"
            print("RANK FETCHED")

        case "test":    
            fetch_path = "/api/v1/leaderboard/daily"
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

def write_Data_to_json(data, filename : str = "Stats.json", ind : int = 4):
    with open(filename, "w") as file:
        json.dump(data, file, indent=ind)

def verify_user(_api: str, _username: str):
    conn = http.client.HTTPSConnection("hackatime.hackclub.com")
    
    headers = {
    "Authorization": f"Bearer {_api}"
    }

    conn.request(
        "GET", "/api/hackatime/v1/users/%7Bid%7D", headers=headers,
    )

    response = conn.getresponse()
    fetched_data = json.loads(response.read().decode())
    conn.close()

    if "data" in fetched_data:
        if _username == fetched_data["data"]["username"]:
            wind.store_credentials(_username, _api)
            return True

    return False

def get_total_Data(todays_Date: str):
    data_json = {
        "data_Fetched": "false",
        "username": "",
        "user_id": "",
        "rank": 0,
        "total_hours": 0,
        "total_minutes": 0,
        "projects": {},
        "languages": {}
    }
    
    hackatimedata = get_Data_from_hackatime("user_data")

    if "data" not in hackatimedata:
        print("INVALID API")
        while(len(data_json["languages"]) < 5):
            index = len(data_json["languages"])
            data_json["languages"]["----" + " " * index] = "--h --m"
        while(len(data_json["projects"]) < 5):
            index = len(data_json["projects"])
            data_json["projects"]["----" + " " * index] = "--h --m"
        return data_json
        pass 
    else:
        data_json["data_Fetched"] = "true"
    
    username = hackatimedata["data"]["username"]
    data_json["username"] = username

    hackatimedata = get_Data_from_hackatime("summary", todays_Date)
    data_json["total_hours"] = hackatimedata["data"][0]["grand_total"]["hours"]
    data_json["total_minutes"] = hackatimedata["data"][0]["grand_total"]["minutes"]

    #Project and hours
    hackatimedata = get_Data_from_hackatime("summary", todays_Date)
    temp_dict = {}
    for p in hackatimedata["data"][0]["projects"]:
        data_json["projects"][p["name"]] = str(p["hours"]) + "h " + str(p["minutes"]) + "m"

    while(len(data_json["projects"]) < 5):
        index = len(data_json["projects"])
        data_json["projects"]["----" + " " * index] = "--h --m"

    # Lang and userdata
    hackatimedata = get_Data_from_hackatime("detailed_stats")
    data_json["username"] = hackatimedata["data"]["username"]
    data_json["user_id"] = hackatimedata["data"]["user_id"]
    temp_dict = {}
    for p in hackatimedata["data"]["languages"][:5]:
        data_json["languages"][p["name"]] = str(p["hours"]) + "h " + str(p["minutes"]) + "m"

    while(len(data_json["languages"]) < 5):
        index = len(data_json["languages"])
        data_json["languages"]["----" + " " * index] = "--h --m"

    # Rank fetcher
    hackatimedata = get_Data_from_hackatime("rank")
    for rankdat in hackatimedata["entries"]:
        if rankdat["user"]["username"] == username:
            data_json["rank"] = rankdat["rank"]
            break

    return data_json
    pass