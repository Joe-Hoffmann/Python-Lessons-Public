import requests
from datetime import date, timedelta, datetime

SHEETY_GET_ENDPOINT = "https://api.sheety.co/1d4e7dfb678bf029d7060014869dda0f/flightDeals/prices"

sheety_header = {
    "Authorization": "Basic Some Code"
}

class DataManager:
    #This class is responsible for talking to the Google Sheet.

    def __init__(self):
        self.SHEETY_API_ID = "Some ID"
        self.SHEETY_API_KEY = "Some Key"
        self.sheety_header = {"Authorization": "Basic Some Code"}
        self.sheet_data = {}

    def get_sheet_data(self):
        response = requests.get(url=SHEETY_GET_ENDPOINT,headers=self.sheety_header)
        data = response.json()
        self.sheet_data = data["prices"]
        return self.sheet_data

    def assign_iataCodes(self, row, iatacode):
        self.SHEETY_PUT_ENDPOINT = "https://api.sheety.co/1d4e7dfb678bf029d7060014869dda0f/flightDeals/prices/"
        self.SHEETY_PUT_ENDPOINT += str(row)
        param = {
            "price": {
                "iataCode": iatacode
            }
        }
        requests.put(url=self.SHEETY_PUT_ENDPOINT, headers=self.sheety_header, json=param)
