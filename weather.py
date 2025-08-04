import requests
import time

#List of 5 Canadian Cities
towns = [
    "Calgary, Alberta",
    "Lethbridge, Alberta",
    "Elko, British Columbia",
    "Nelson, British Columbia",
    "Iqaluit, Nunavut"
]

# Number of fetches (2 times every 30 seconds = 1 minute)
fetches = 2
delay_seconds = 30

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url)
        data = response.json()
        temp = data['current_condition'][0]['FeelsLikeC']
        print(f"{city}: Feels like {temp}°C")
    except Exception as e:
        print(f"Failed to get weather for {city}: {e}")

for i in range(fetches):
    print(f"\n--- Fetch #{i + 1} ---")
    for town in towns:
        get_weather(town)
    if i < fetches - 1:
        print(f"Waiting {delay_seconds} seconds...\n")
        time.sleep(delay_seconds)

