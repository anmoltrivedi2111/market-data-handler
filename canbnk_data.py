#importing libraries
import yfinance as yf


#creating dataframe of CANBK stock with open high low and close values with 1 day period and 1 minute time interval
data = yf.download(tickers="CANBK.NS", period="1d", interval="1m", multi_level_index=False)

if data.empty:
    print("Error: No data fetched")
    exit()
    
data = data[['Open','High','Low','Close']]

#renaming columns of dataframe
data.index.name = "Time"

data = data.rename(columns={
    'Open': 'Open Price',
    'High': 'High Price',
    'Low': 'Low Price',
    'Close': 'Close Price'
})

#convertring UTC to IST
data.index = data.index.tz_convert('Asia/Kolkata')
#Format Time
data.index = data.index.strftime('%H:%M')

#taking latest rows and its data
latest_row = data.iloc[-1]

latest_time = str(data.index[-1])

#creating variables for each data
open_price = latest_row["Open Price"]
high_price = latest_row['High Price']
low_price = latest_row['Low Price']
close_price = latest_row['Close Price']



#creating artificial spread for bidding and asking

spread = close_price * 0.001
bid = close_price - spread
ask = close_price + spread


#Printing results
print("Latest Market Data (CANBK) \n")

print(f"Time : {latest_time}")
print(f"Open Price : {open_price:.2f}")
print(f"High Price : {high_price:.2f}")
print(f"Low Price : {low_price:.2f}")
print(f"Close Price : {close_price:.2f}")

print("\nBid & Ask Prices")
print(f"Bid Price : {bid:.2f}")
print(f"Ask Price : {ask:.2f}")

