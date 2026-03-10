import yfinance as yf
import pandas as pd
import sqlite3

stocks = [
"RELIANCE.NS",
"TCS.NS",
"HDFCBANK.NS",
"ICICIBANK.NS",
"INFY.NS",
"HINDUNILVR.NS",
"ITC.NS",
"SBIN.NS",
"BHARTIARTL.NS",
"KOTAKBANK.NS",
"LT.NS",
"AXISBANK.NS",
"ASIANPAINT.NS",
"BAJFINANCE.NS",
"BAJAJFINSV.NS",
"MARUTI.NS",
"NTPC.NS",
"TITAN.NS",
"POWERGRID.NS",
"NESTLEIND.NS",
"ULTRACEMCO.NS",
"TATAMOTORS.NS",
"TATASTEEL.NS",
"WIPRO.NS",
"ONGC.NS",
"JSWSTEEL.NS",
"COALINDIA.NS",
"ADANIENT.NS",
"ADANIPORTS.NS",
"INDUSINDBK.NS",
"HCLTECH.NS",
"CIPLA.NS",
"DRREDDY.NS",
"SUNPHARMA.NS",
"DIVISLAB.NS",
"HEROMOTOCO.NS",
"EICHERMOT.NS",
"BRITANNIA.NS",
"GRASIM.NS",
"UPL.NS",
"APOLLOHOSP.NS",
"SBILIFE.NS",
"HDFCLIFE.NS",
"BAJAJ-AUTO.NS",
"TATACONSUM.NS",
"TECHM.NS",
"SHREECEM.NS",
"BPCL.NS",
"IOC.NS",
"PIDILITIND.NS"
]

conn = sqlite3.connect("stocks.db")
cursor = conn.cursor()

for symbol in stocks:

    print("Downloading", symbol)

    data = yf.download(symbol, start="2015-01-01")

    for index, row in data.iterrows():

        open_price = float(row["Open"].item())
        high_price = float(row["High"].item())
        low_price = float(row["Low"].item())
        close_price = float(row["Close"].item())
        volume = int(row["Volume"].item())

        cursor.execute("""
        INSERT OR IGNORE INTO stock_prices
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            symbol,
            str(index.date()),
            open_price,
            high_price,
            low_price,
            close_price,
            volume
        ))

    conn.commit()

conn.close()

print("Historical data loaded")