import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

investment_capital = 1000

tickers = ["1155.KL", "1295.KL", "1023.KL", "5347.KL", "5225.KL"]

stock_names = {
    "1155.KL": "Maybank",
    "1295.KL": "Public Bank",
    "1023.KL": "CIMB",
    "5347.KL": "Tenaga Nasional",
    "5225.KL": "IHH Healthcare"
}

analysis_period = ("1mo", "1d")

sectors = {"Banking", "Utilities", "Healthcare"}

def analyse_stock(ticker):
    stock = yf.Ticker(ticker)
    data = stock.history(period="1mo", interval="1d")
    data = data.dropna()

    yesterday_close = data["Close"].iloc[-2]
    today_close = data["Close"].iloc[-1]

    daily_return = today_close - yesterday_close
    shares_purchasable = int(investment_capital // yesterday_close)
    estimated_total_return = shares_purchasable * daily_return
    return_percentage = (estimated_total_return / investment_capital) * 100

     # Dividend information during the recent 1-month period
    recent_dividend = data["Dividends"].sum()

    return {
        "Ticker": ticker,
        "Company Name": stock_names[ticker],
        "Previous Closing Price": round(yesterday_close, 2),
        "Latest Closing Price": round(today_close, 2),
        "Daily Return": round(daily_return, 2),
        "Shares Purchasable": shares_purchasable,
        "Estimated Total Return": round(estimated_total_return, 2),
        "Return Percentage": round(return_percentage, 2),
        "Recent Dividend": round(recent_dividend, 4)
    }

results = []

for ticker in tickers:
    stock_result = analyse_stock(ticker)
    results.append(stock_result)

df = pd.DataFrame(results)

print(df)

portfolio_summary = df[
    [
        "Ticker",
        "Previous Closing Price",
        "Latest Closing Price",
        "Estimated Total Return",
        "Return Percentage"
    ]
]

print("\nQuestion 2(a): Portfolio Summary Table")
print(portfolio_summary)

def classify_performance(return_percentage):
    if return_percentage < 0:
        return "Negative Return"
    elif return_percentage <= 2:
        return "Moderate Return"
    else:
        return "High Return"


df["Performance Category"] = df["Return Percentage"].apply(classify_performance)

print("\nDataFrame with Performance Category")
print(df)

groupby_result = df.groupby("Performance Category")["Estimated Total Return"].mean().round(2)

print("\nQuestion 2(b): Average Estimated Total Return by Performance Category")
print(groupby_result)

# Question 3: Chart 1 - Closing Price Trend
plt.figure(figsize=(12, 6))

for ticker in tickers:
    stock = yf.Ticker(ticker)
    data = stock.history(period="1mo", interval="1d")
    data = data.dropna()

    plt.plot(data.index, data["Close"], label=stock_names[ticker])

plt.title("Closing Price Trend of Selected Bursa Malaysia Stocks")
plt.xlabel("Date")
plt.ylabel("Closing Price (RM)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("closing_price_trend.png", dpi=300)
plt.show()

# Question 3: Chart 2 - Portfolio Performance Comparison
plt.figure(figsize=(10, 6))

plt.bar(df["Company Name"], df["Return Percentage"])

plt.title("Return Percentage Comparison")
plt.xlabel("Company")
plt.ylabel("Return Percentage (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("return_percentage_comparison.png", dpi=300)
plt.show()

df.to_csv("bursa_stock_analysis_result.csv", index=False)
portfolio_summary.to_csv("portfolio_summary.csv", index=False)

print("\nCSV files saved successfully.")