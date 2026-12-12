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
            fetch_path = "/api/hackatime/v1/users/{username}/stats/last_7_days"
            print("WEEK'S DATA FETCHED")

        case "project_details":
            fetch_path = f"/api/v1/users/{username}/project/{str1}"
            print(f"PROJECT DETAILS FETCHED FOR {str1}")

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
