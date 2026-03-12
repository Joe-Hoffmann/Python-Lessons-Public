from flight_search import FlightSearch
import requests

class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, departure_date):
        self.price = price
        self.departure_date = departure_date

def find_cheapest_flight(city, flight_data):
    if flight_data is None or not flight_data['data']:
        print("No flight data")
        return FlightData("N/A", "N/A")
    
    lowest_price = float(flight_data["data"][0]["price"]["total"])
    departure = flight_data["data"][0]["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]

    cheapest_flight = FlightData(lowest_price, departure)

    for flights in flight_data["data"]:
        price = float(flights["price"]["total"])
        if price < lowest_price:
            lowest_price = price
            departure = flights["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
            cheapest_flight = FlightData(lowest_price, departure)
    print(f"{city}: £{lowest_price}")

    return cheapest_flight


