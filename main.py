import http.client

conn = http.client.HTTPSConnection("hackatime.hackclub.com")

headers = {
  "Authorization": "Bearer "
}

conn.request(
    "GET",
    "/api/hackatime/v1/users/%7Bid%7D?api_key=YOUR_SECRET_TOKEN",
    headers=headers,
)

response = conn.getresponse()
print(response.read().decode())

conn.close()