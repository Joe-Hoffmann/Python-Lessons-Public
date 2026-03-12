import requests
from datetime import date, timedelta, datetime
import os

APP_ID = "Some ID"
APP_KEY = "Some Key"
EXERCISE_ENDPOINT = "https://trackapi.nutritionix.com/v2/natural/exercise"
POST_WORKSHEET = "https://api.sheety.co/1d4e7dfb678bf029d7060014869dda0f/copyOfMyWorkouts/workouts"

header = {
    "Content-Type":"application/json",
    "x-app-id": APP_ID,
    "x-app-key": APP_KEY
}

workout_header = {
    "Authorization": "Basic Some Code"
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