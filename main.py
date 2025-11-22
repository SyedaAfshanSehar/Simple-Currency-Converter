# Simple Currency Converter
print("💰 Welcome to the Currency Converter 💰")

# Conversion rates (you can update these)
rates = {
    "USD": 1.0,       # Base currency
    "EUR": 0.92,
    "GBP": 0.81,
    "JPY": 150.0,
    "PKR": 285.0
}

# Show available currencies
print("Available currencies:", ", ".join(rates.keys()))

# Get user input
from_currency = input("Convert from (currency code): ").upper()
to_currency = input("Convert to (currency code): ").upper()
amount = float(input(f"Enter amount in {from_currency}: "))

# Check if currencies exist
if from_currency not in rates or to_currency not in rates:
    print("Error: One of the currency codes is invalid!")
else:
    # Convert
    usd_amount = amount / rates[from_currency]      # Convert to USD first
    converted_amount = usd_amount * rates[to_currency]
    print(f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}")
