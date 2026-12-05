"""
Project 148: Compound Interest & Wealth Simulator
Concepts: financial growth formulas, yearly accumulation table, power functions.
"""
def main():
    print("=== COMPOUND INTEREST & WEALTH SIMULATOR ===")
    principal = float(input("Initial Investment ($): "))
    annual_rate = float(input("Annual Interest Rate (%) (e.g. 7.0): ")) / 100.0
    years = int(input("Duration in years (e.g. 10): "))
    annual_contrib = float(input("Annual additional contribution ($): ") or 0)

    balance = principal
    print("\n" + "-" * 55)
    print(f"{'Year':<5} | {'Start Balance':<14} | {'Interest Earned':<16} | {'End Balance'}")
    print("-" * 55)

    total_contributed = principal
    for yr in range(1, years + 1):
        start = balance
        interest = start * annual_rate
        balance = start + interest + annual_contrib
        total_contributed += annual_contrib
        print(f"{yr:<5} | ${start:>12.2f} | ${interest:>14.2f} | ${balance:>12.2f}")

    print("-" * 55)
    print(f"Total Invested: ${total_contributed:.2f}")
    print(f"Total Interest: ${balance - total_contributed:.2f}")
    print(f"Final Balance:  ${balance:.2f}")

if __name__ == "__main__":
    main()
