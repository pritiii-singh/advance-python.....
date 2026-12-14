"""
Project 166: Haversine Great-Circle Distance Calculator
Concepts: math module (sin, cos, radians), spherical coordinates trigonometry.
"""
import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0 # Earth's radius in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    km = R * c
    miles = km * 0.621371
    return km, miles

def main():
    print("=== HAVERSINE DISTANCE CALCULATOR ===")
    print("Example: Distance from London (51.5074 N, 0.1278 W) to New York (40.7128 N, 74.0060 W)")
    lat1, lon1 = 51.5074, -0.1278
    lat2, lon2 = 40.7128, -74.0060

    km, mi = haversine(lat1, lon1, lat2, lon2)
    print(f"Distance: {km:,.1f} km ({mi:,.1f} miles)")

if __name__ == "__main__":
    main()
