"""
Project 153: Procedural Weather Forecast Generator
Concepts: random generation, list iteration, tabular formatted reporting.
"""
import random
import datetime

CONDITIONS = [
    ("Sunny / Clear", "[Sunny]", 22, 35),
    ("Partly Cloudy", "[Partly Cloudy]", 18, 28),
    ("Overcast", "[Overcast]", 15, 24),
    ("Showers", "[Rain]", 12, 20),
    ("Thunderstorm", "[Thunderstorm]", 14, 22)
]

def main():
    print("=== 5-DAY WEATHER FORECAST SIMULATOR ===")
    city = input("Enter City Name (e.g. San Francisco, Tokyo): ").strip() or "Metropolis"

    today = datetime.date.today()
    print(f"\nWeather Forecast for {city}:")
    print("-" * 55)
    print(f"{'Date':<12} | {'Condition':<18} | {'Temp (°C)':<10} | {'Humidity'}")
    print("-" * 55)

    for i in range(5):
        day = today + datetime.timedelta(days=i)
        cond_name, icon, min_t, max_t = random.choice(CONDITIONS)
        temp = random.randint(min_t, max_t)
        humidity = random.randint(40, 85)
        day_label = day.strftime("%a %b %d")
        print(f"{day_label:<12} | {icon} {cond_name:<15} | {temp:>3}°C      | {humidity}%")
    print("-" * 55)

if __name__ == "__main__":
    main()
