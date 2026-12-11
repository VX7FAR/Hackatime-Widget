import http.client
import json
import datetime

def get_Data_from_hackatime(to_fetch: str, start_time: str, end_time: str = ""):
    fetch_path = ""
    api = open("api.txt", "r").readline()
    

    match to_fetch:
        case "user_data":
            fetch_path = "/api/hackatime/v1/users/current"
            print("USER DATA PROVIED")

        case "summary":
            if end_time == "":
                end_time = start_time
            fetch_path = f"/api/hackatime/v1/users/current/summaries?start={start_time}&end={end_time}"
            print("SUMMARIES ADDED")

        case "status_bar":
            fetch_path = "/api/hackatime/v1/users/current/statusbar/today"
            print("TODAY'S STATUS BAR FETCHED")

        case "a_week_stats":
            fetch_path = "/api/hackatime/v1/users/current/stats/last_7_days"
            print("WEEK'S DATA FETCHED")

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
