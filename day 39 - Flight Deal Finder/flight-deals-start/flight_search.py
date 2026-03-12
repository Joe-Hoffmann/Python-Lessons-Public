import requests

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self._api_key = "Some Key"
        self._api_secret = "Some Secret"
        self._token = self._get_new_token()
        self.org_loc = "LON"
        self.adults = 1
        self.nonStop = "true"
        self.currCode = "GBP"

    def _get_new_token(self):
        flight_token_endpoint = "https://test.api.amadeus.com/v1/security/oauth2/token"
        token_header = {
            "Content-Type":"application/x-www-form-urlencoded"
        }
        token_param = {
            "grant_type":"client_credentials",
            "client_id":self._api_key,
            "client_secret": self._api_secret
        }
        response = requests.post(url=flight_token_endpoint,headers=token_header,data=token_param)
        return response.json()["access_token"]

    def get_iatacode(self, city):
        flight_data_endpoint = "https://test.api.amadeus.com/v1/reference-data/locations/cities"
        header = {
            "Authorization":f"Bearer {self._token}"
        }
        params = {
            "keyword": city,
            "max": "2",
            "include":"AIRPORTS"
        }
        response = requests.get(url=flight_data_endpoint, headers=header, params=params)
        try:
            code = response.json()["data"][0]['iataCode']
        except IndexError:
            print(f"IndexError: No airport code found for {city}.")
            return "N/A"
        except KeyError:
            print(f"KeyError: No airport code found for {city}.")
            return "Not Found"
        return code
    
    def get_flights(self, location, when):
        flight_offers_endpoint = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        header = {
            "Authorization":f"Bearer {self._token}"
        }
        params = {
            "originLocationCode":self.org_loc,
            "destinationLocationCode":location,
            "departureDate":when,
            "adults":self.adults,
            "nonStop":self.nonStop,
            "currencyCode":self.currCode
        }

        response = requests.get(url=flight_offers_endpoint, headers=header, params=params)
        
        if response.status_code != 200:
            print(f"get_flights() response code: {response.status_code}")
            print("There was a problem with the flight search.\n"
                  "For details on status codes, check the API documentation:\n"
                  "https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search/api"
                  "-reference")
            print("Response body:", response.text)
            return None

        return response.json()
