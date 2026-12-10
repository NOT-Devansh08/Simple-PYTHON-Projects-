#currency converter
rates = {
    "USD": 84.0,
    "EUR": 90.0,
    "JPY": 0.55,
    "GBP": 107.0,
}

try:
  amount = float(input("Enter amount (numbers only): "))
  currency = input("Enter currency (USD, EUR, JPY, GBP): ").upper()

  if currency in rates:
    inr = amount * rates[currency]
    print(f"{amount} {currency} = {inr:.2f} INR")
  else:
    print("Currency not supported.")

except ValueError:
  print("Invalid input! Please enter numbers only for the amount.")
