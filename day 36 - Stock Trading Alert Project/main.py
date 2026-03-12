import requests
from datetime import date, timedelta, datetime

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
API_KEY = "Some Key"
NEWS_API_KEY = ""

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

def check_day(check_date):
    mod_day = 0
    if date.today().weekday() == 0:
        mod_day = 1
    dow = check_date.weekday()#Checks the day of the week that the parameter is, 5 = Saturday and 6 = Sunday
    if dow == 5: #Saturday
        return check_date - timedelta(1 + mod_day) #Returns the previous Friday, or Thursday if you're checking on a Monday
    elif dow == 6: #Sunday
        return check_date - timedelta(2) #Returns the previous Friday
    else:
        return check_date
    
    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
params = {
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey":API_KEY
}
news_params = {

}
#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
response = requests.get(STOCK_ENDPOINT, params=params)
response.raise_for_status()
stock_data = response.json()
yesterday = check_day(date.today() - timedelta(1))
yest_closing_stock = stock_data["Time Series (Daily)"][str(yesterday)]["4. close"]


#TODO 2. - Get the day before yesterday's closing stock price
day_before = check_day(date.today() - timedelta(2))
before_closing_stock = stock_data["Time Series (Daily)"][str(day_before)]["4. close"]

#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
price_dif = abs(float(yest_closing_stock) - float(before_closing_stock))
#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
perc_dif = (price_dif / float(yest_closing_stock)) * 100

#TODO 5. - If TODO4 percentage is greater than 5 then print("Get News").

    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

#TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.
if perc_dif > 5:
    news_params = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME
    }
news_response = requests.get(NEWS_ENDPOINT, params=news_params)
articles = news_response.json()["articles"]
#TODO 7. - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation
three_articles = articles[:3]
print(three_articles)

    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 

#TODO 8. - Create a new list of the first 3 article's headline and description using list comprehension.
formatted_articles = [f"Headline: {article['title']}. \nBrief: {article['description']}" for article in three_articles]
#TODO 9. - Send each article as a separate message via Twilio. 
for article in formatted_articles:
    message = client.messages.create(
        body=article,
        from_="Twilio Number"
        to="Your Number"
    )


#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

