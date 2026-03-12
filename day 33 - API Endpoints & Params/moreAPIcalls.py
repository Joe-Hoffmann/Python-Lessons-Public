import requests
from datetime import datetime

LAT = 38.257256
LONG = -85.762172


parameters = {
    "lat": LAT,
    "lng": LONG,
    "formatted": 0
}

response = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters)
#print(response)
response.raise_for_status()
data = response.json()
sunrise = data["results"]["sunrise"]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]
print(sunrise.split("T")[1].split(":")[0])
print(sunset)
time_now = datetime.now()
print(time_now.hour)