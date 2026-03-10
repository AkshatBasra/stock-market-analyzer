import yfinance as yf
import sqlite3
import time

print("Running Daily Update")

conn = sqlite3.connect("stocks.db")
cursor = conn.cursor()

# get all symbols already in database
cursor.execute("SELECT DISTINCT symbol FROM stock_prices")
symbols = [row[0] for row in cursor.fetchall()]

print("Found", len(symbols), "symbols")

for symbol in symbols:

    print("Updating", symbol)

    try:
        data = yf.download(symbol, period="7d", progress=False)

        if data.empty:
            print("No data:", symbol)
            continue

        data = data.dropna()

        for index, row in data.iterrows():

            cursor.execute("""
            INSERT OR IGNORE INTO stock_prices
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                symbol,
                str(index.date()),
                float(row["Open"].item()),
                float(row["High"].item()),
                float(row["Low"].item()),
                float(row["Close"].item()),
                int(row["Volume"].item())
            ))

        conn.commit()

    except Exception as e:
        print("Skipped", symbol, e)

    time.sleep(1)

conn.close()

print("Daily update finished")