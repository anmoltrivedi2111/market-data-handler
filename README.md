# 📊 Market Data Handler – CANBK

## 📌 Overview
This project demonstrates the ability to fetch, process, and display stock market data using Python.

It retrieves 1-minute OHLC (Open, High, Low, Close) data for CANBK and simulates bid-ask prices to represent real-time market behavior.

---

## ⚙️ Features
- Fetch 1-minute OHLC data for CANBK
- Convert timestamps from UTC to IST
- Clean and structured output
- Extract latest market values
- Simulate Bid & Ask prices using dynamic spread

---

## 🧠 Workflow
Data Fetching → Processing → Latest Extraction → Bid/Ask Simulation → Output Display

---

## 🛠 Tech Stack
- Python
- yfinance
- pandas

---

## 📊 Output Example

Latest Market Data (CANBK)

Time: 15:29  
Open Price : 136.60  
High Price : 136.64  
Low Price  : 136.45  
Close Price: 136.60  

Bid & Ask Prices:  
Bid Price: 136.46  
Ask Price: 136.74  

---

## ⚠️ Note
- Uses yfinance for market data
- Provides near real-time data during market hours
- Returns latest available data after market close
- Bid and Ask prices are simulated using a percentage-based spread

---

## 🚀 How to Run

```bash
pip install yfinance pandas
python main.py
