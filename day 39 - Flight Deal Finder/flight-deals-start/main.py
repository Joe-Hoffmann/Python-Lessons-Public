#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

import requests
from datetime import date, timedelta, datetime
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight

data_manager = DataManager()
flights = FlightSearch()
sheet_data = data_manager.get_sheet_data()
#print(sheet_data)

check_date = date.today() + timedelta(days=1)
check_date_fmtd = check_date.strftime("%Y-%m-%d")

for destination in sheet_data:
    city = destination["city"]
    row = destination["id"]
    if destination["iataCode"] == "":
        iatacode = flights.get_iatacode(city)
        data_manager.assign_iataCodes(row, iatacode)
    #check_date_fmtd = check_date.strftime("%Y-%m-%d")    
    flight_data = flights.get_flights(destination["iataCode"], check_date_fmtd)
    cheapest_flight = find_cheapest_flight(city, flight_data)  
    
#print(sheet_data)