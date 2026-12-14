# World Meeting Planner V2 by Katra
# Now works for everywhere in the world

from datetime import datetime
from zoneinfo import ZoneInfo

print("🌍 WORLD MEETING PLANNER by Katra - V2")
print("Works for everywhere now")
print("----------------------------------")

# City name -> real world timezone
cities = {
    # Africa
    "nairobi": "Africa/Nairobi", "lagos": "Africa/Lagos", "cairo": "Africa/Cairo",
    "johannesburg": "Africa/Johannesburg", "accra": "Africa/Accra", "addis ababa": "Africa/Addis_Ababa",
    # USA / Canada
    "new york": "America/New_York", "los angeles": "America/Los_Angeles", "chicago": "America/Chicago",
    "toronto": "America/Toronto", "vancouver": "America/Vancouver", "houston": "America/Chicago",
    "miami": "America/New_York", "san francisco": "America/Los_Angeles",
    # Europe
    "london": "Europe/London", "paris": "Europe/Paris", "berlin": "Europe/Berlin",
    "madrid": "Europe/Madrid", "rome": "Europe/Rome", "amsterdam": "Europe/Amsterdam",
    "moscow": "Europe/Moscow", "dublin": "Europe/Dublin",
    # Asia / Middle East
    "dubai": "Asia/Dubai", "tokyo": "Asia/Tokyo", "mumbai": "Asia/Kolkata",
    "singapore": "Asia/Singapore", "hong kong": "Asia/Hong_Kong", "seoul": "Asia/Seoul",
    "bangkok": "Asia/Bangkok", "jakarta": "Asia/Jakarta", "manila": "Asia/Manila",
    # Australia / Oceania
    "sydney": "Australia/Sydney", "melbourne": "Australia/Melbourne", "auckland": "Pacific/Auckland",
    # South America
    "sao paulo": "America/Sao_Paulo", "mexico city": "America/Mexico_City", "buenos aires": "America/Argentina/Buenos_Aires",
    "bogota": "America/Bogota", "lima": "America/Lima"
}

print("Try any city: Berlin, Lagos, Chicago, Sydney, Tokyo, etc.")

your_city = input("\nWhere are you? ").lower().strip()
client_city = input("Where is your client? ").lower().strip()

if your_city in cities and client_city in cities:
    your_time = int(input(f"What time do you want to meet? (0-23, e.g. 17): "))

    # Get real time difference using real world timezones
    now = datetime.now()
    your_tz = ZoneInfo(cities[your_city])
    client_tz = ZoneInfo(cities[client_city])

    # Calculate offset difference
    your_offset = datetime.now(your_tz).utcoffset().total_seconds() / 3600
    client_offset = datetime.now(client_tz).utcoffset().total_seconds() / 3600
    diff = int(client_offset - your_offset)

    client_time = your_time + diff
    if client_time >= 24:
        client_time -= 24
    if client_time < 0:
        client_time += 24

    print(f"\n✅ RESULT:")
    print(f"{your_time}:00 in {your_city.title()} = {client_time}:00 in {client_city.title()}")

    if 9 <= client_time <= 17:
        print("Perfect! They are at work.")
    elif client_time < 9:
        print("Too early for them, they are still sleeping. Try later.")
    else:
        print("Too late for them, they are off work. Try earlier.")
else:
    print("Hmm, I don't have that city yet. Try another big city - Lagos, Berlin, Chicago, Sydney...")
    print(f"Available: {', '.join([c.title() for c in cities.keys()][:10])}... and 30+ more")
