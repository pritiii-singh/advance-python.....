"""
Project 199: Fleet & Car Rental Management System
Concepts: class models, billing math, daily rates, reservation tracking.
"""
CARS = {
    "1": {"model": "Toyota Corolla", "type": "Economy", "rate": 45.0},
    "2": {"model": "Ford Explorer", "type": "SUV", "rate": 80.0},
    "3": {"model": "Tesla Model 3", "type": "Electric Sedan", "rate": 95.0}
}

def main():
    print("=== CAR RENTAL FLEET MANAGER ===")
    print("Available Vehicles:")
    for k, v in CARS.items():
        print(f" {k}. {v['model']:<18} ({v['type']:<14}) - ${v['rate']:.2f}/day")

    choice = input("\nSelect car ID (1-3): ").strip()
    if choice in CARS:
        car = CARS[choice]
        days = int(input("Rental duration in days: ") or 1)
        insurance = input("Add insurance ($15/day)? (y/n): ").strip().lower() == 'y'

        base = car["rate"] * days
        ins_cost = (15.0 * days) if insurance else 0.0
        total = base + ins_cost

        print(f"\nReservation Confirmed for {car['model']}!")
        print(f"Duration: {days} days")
        print(f"Total Cost: ${total:.2f}")

if __name__ == "__main__":
    main()
