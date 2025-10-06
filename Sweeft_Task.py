import requests  # Used for HTTP requests
import os        # Used to create folders
import json      # Used to save data in JSON format
from datetime import date  #Used to name files with today's date

API_KEY = "PK3GL0JIIIWREGR3"
URL = 'https://www.alphavantage.co/query'
STOCKS = ['AAPL', 'GOOG', 'MSFT']
FOLDER_NAME  = 'raw_data'
 #  url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"

def stock_data(symbol):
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

for stock in STOCKS:
    stock_data(stock)
    