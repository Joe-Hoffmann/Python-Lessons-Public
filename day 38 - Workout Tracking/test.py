import requests
from datetime import date, timedelta, datetime
import os

APP_ID = os.environ.get("APP_ID")
APP_KEY = os.environ.get("APP_KEY")
EXERCISE_ENDPOINT = os.environ.get("EXERCISE_ENDPOINT")
POST_WORKSHEET = os.environ.get("POST_WORKSHEET")

header = {
    "Content-Type":"application/json",
    "x-app-id": APP_ID,
    "x-app-key": APP_KEY
}

workout_header = {
    "Authorization": "Basic Sm9lY29kYTpwUjBnckBtTTFuR0FjYzBVbjdzODIh"
}

today = date.today().strftime("%d/%m/%Y")
time = datetime.now()
current_time = time.strftime("%H:%M:%S")

what_exercise = str(input("Tell me which exercises you did: "))

param = {
    "query": what_exercise
}

response = requests.post(url=EXERCISE_ENDPOINT,json=param, headers=header)
result = response.json()

workout = result["exercises"][0]["name"]
duration = result["exercises"][0]["duration_min"]
calories = result["exercises"][0]["nf_calories"]

workout_params = {
    "workout": {
        "date": today,
        "time": current_time,
        "exercise": workout,
        "duration": duration,
        "calories": calories
    }
}

requests.post(POST_WORKSHEET, headers=workout_header, json=workout_params)