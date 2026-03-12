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
    if destination["iataCode"] == "":
        iatacode = flights.get_iatacode(destination["city"])
        data_manager.assign_iataCodes(destination["id"], iatacode)
    #check_date_fmtd = check_date.strftime("%Y-%m-%d")    
    flight_data = flights.get_flights(destination["iataCode"], check_date_fmtd, nonStop="true")
    if flight_data is None or not flight_data['data']:
        flight_data = flights.get_flights(destination["iataCode"], check_date_fmtd, nonStop="false")
    cheapest_flight = find_cheapest_flight(destination["city"], flight_data)  
    
#print(sheet_data)