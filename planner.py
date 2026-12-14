# World Meeting Planner by Katra
# Find the best time to meet across timezones

print("🌍 WORLD MEETING PLANNER by Katra")
print("----------------------------------")

# Timezones: City -> UTC offset
cities = {
    "Nairobi": 3,
    "London": 0,
    "New York": -5,
    "Los Angeles": -8,
    "Dubai": 4,
    "Tokyo": 9,
    "Sydney": 11,
    "Paris": 1,
    "Toronto": -5,
    "Mumbai": 5
}

print("Available cities:", ", ".join(cities.keys()))

your_city = input("\nWhere are you? Type your city: ").title()
client_city = input("Where is your client? Type their city: ").title()

if your_city in cities and client_city in cities:
    your_time = int(input(f"What time do you want to meet in {your_city}? (0-23, e.g. 17): "))
    
    # Convert to client's time
    difference = cities[client_city] - cities[your_city]
    client_time = your_time + difference
    
    # Fix if over 24 or under 0
    if client_time >= 24:
        client_time = client_time - 24
    if client_time < 0:
        client_time = client_time + 24

    print(f"\n✅ RESULT:")
    print(f"If you meet at {your_time}:00 in {your_city},")
    print(f"It will be {client_time}:00 in {client_city}.")

    # Best time advice
    if 9 <= client_time <= 17:
        print(f"Perfect! {client_city} is at work, good time to meet.")
    elif client_time < 9:
        print(f"Too early for {client_city}, they are still sleeping. Try later.")
    else:
        print(f"Too late for {client_city}, they are off work. Try earlier.")
else:
    print("Sorry, city not found. Try Nairobi, New York, London, Tokyo...")
