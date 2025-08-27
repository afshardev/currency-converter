from datetime import date

# Sample exchange rates (can be updated manually)
RATES = {
    "USD": 1.0,
    "EUR": 0.92,   # 1 USD ≈ 0.92 EUR (sample)
    "IRR": 580000, # 1 USD ≈ 580,000 IRR (sample)
}

def convert(amount: float, from_code: str, to_code: str) -> float:
    fc = from_code.upper()
    tc = to_code.upper()
    if fc not in RATES or tc not in RATES:
        raise ValueError("Unsupported currency code.")
    # Convert from source to USD, then USD to target
    usd_amount = amount / RATES[fc]
    return usd_amount * RATES[tc]

def main():
    print("=== Currency Converter ===")
    print(f"(sample rates, editable) — {date.today()}\n")
    print("Supported:", ", ".join(sorted(RATES.keys())))
    try:
        amount = float(input("Amount: ").strip())
        from_code = input("From (e.g., USD): ").strip()
        to_code = input("To (e.g., EUR): ").strip()
        result = convert(amount, from_code, to_code)
        print(f"\n{amount} {from_code.upper()} = {result:,.2f} {to_code.upper()}")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
