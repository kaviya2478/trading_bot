from bot.client import client

balance = client.futures_account_balance()

print("Connection successful!")

for asset in balance:
    if asset["asset"] == "USDT":
        print("USDT Balance:", asset["balance"])

ticker = client.futures_symbol_ticker(symbol="BTCUSDT")
print(ticker)