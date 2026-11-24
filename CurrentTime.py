from countryinfo import countries
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from collections import defaultdict
import time

# Current time by continent

continents = defaultdict(list)
midnights = []

for country in countries:
    if not country["timezones"]:
        continue

    try:
        tz = ZoneInfo(country["timezones"][0])
    except Exception:
        continue

    now = datetime.now(tz)

    continents[country["continent"]].append(
        (country["name"], now.strftime("%H:%M"))
    )

    tomorrow = now.date() + timedelta(days=1)
    midnight = datetime.combine(tomorrow, datetime.min.time(), tz)

    midnights.append((midnight.timestamp(), country["name"]))


for continent, items in continents.items():
    print("\n", continent)

    for name, hour in items:
        print(name, hour)


# Midnight simulation

midnights.sort()

previous = time.time()

for midnight, name in midnights:
    delay = (midnight - previous) / 3600
    time.sleep(max(0, delay))

    print(name, "00:00")

    previous = midnight
