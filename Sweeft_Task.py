import requests  # Used for HTTP requests
import os        # Used to create folders
import json      # Used to save data in JSON format
from datetime import date  #Used to name files with today's date
import pandas as pd

API_KEY = "PK3GL0JIIIWREGR3"
URL = 'https://www.alphavantage.co/query'
STOCKS = ['AAPL', 'GOOG', 'MSFT']
FOLDER_NAME  = 'raw_data'
# url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"

def stock_data(symbol):    #Fetch Stock Data
    stock = {
        'function': 'TIME_SERIES_DAILY',  # API function to get daily data
        'symbol': symbol,
        'apikey': API_KEY
    }

    response = requests.get(URL, params=stock) #Make a GET Request
    data = response.json()  #Convert to a Python Dictionary

    #Save the data to a JSON file
    today = date.today().isoformat()  # Format: '2025-10-06'
    filename = f"{symbol}_{today}.json"
    filepath = os.path.join(FOLDER_NAME, filename)

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)  # Save nicely formatted JSON

    print(f"Saved {symbol} data to {filepath}")


def transform(symbol):      # Transform to Dataframe
    today = date.today().isoformat()
    filename = f"{symbol}_{today}.json"
    filepath = os.path.join(FOLDER_NAME, filename)

    with open(filepath, 'r') as f:
        data = json.load(f)

    daily_data = data.get("Time Series (Daily)", {})   #Extract daily data from dict

    if not daily_data:
        print(f"no data for {symbol}")
        return None     
    
    df = pd.DataFrame.from_dict(daily_data, orient="index")

    df = df.rename(columns={
        "1. open": "open",
        "2. high": "high",
        "3. low": "low",
        "4. close": "close",
        "5. volume": "volume"
    })

    df = df.astype(float)
    df = df.reset_index().rename(columns={"index": "date"})

    df["daily_change_percentage"] = ((df["close"] - df["open"]) / df["open"]) * 100

    print(f"Succesfully Transformed data for {symbol}")
    return df

for stock in STOCKS:
    stock_data(stock)
    df = transform(stock)
    print(df.head())
