import requests
from datetime import date, timedelta, datetime

USERNAME = "some username"
TOKEN = "some token"
GRAPH_ID = "graph1"
PIXELA_ENDPOINT = "https://pixe.la/v1/users"
CREATE_GRAPH_ENDPOINT = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"
UPDATE_GRAPH_ENDPOINT = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor":"yes"
}

graph_header = {
    "X-USER-TOKEN": TOKEN
}
create_graph_params = {
    "id": GRAPH_ID,
    "name":"Programming Graph",
    "unit":"Hours",
    "type":"int",
    "color":"sora"
}
today = date.today().strftime("%Y%m%d")
graph_params = {
    "date": str(today),
    "quantity": "2",
}


# response = requests.post(PIXELA_ENDPOINT, json=user_params)

# response = requests.post(CREATE_GRAPH_ENDPOINT, headers=graph_header, json=create_graph_params)

#response = requests.post(UPDATE_GRAPH_ENDPOINT, headers=graph_header, json=graph_params)

