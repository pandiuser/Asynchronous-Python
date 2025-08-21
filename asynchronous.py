import aiohttp
import asyncio
import time
import json
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

cities = {
    "London": {"lat": 51.5072, "lon": -0.1276},
    "New York": {"lat": 40.7128, "lon": -74.0060},
    "Paris": {"lat": 48.8566, "lon": 2.3522},
    "Tokyo": {"lat": 35.6895, "lon": 139.6917},
}

async def fetch_weather(session, city, lat, lon):
    url = API_URL.format(lat=lat, lon=lon)
    async with session.get(url) as resp:
        data = await resp.json()
        weather = data.get("current_weather", {})
        return {"city": city, "temperature": weather.get("temperature"), "windspeed": weather.get("windspeed")}

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_weather(session, city, info["lat"], info["lon"]) for city, info in cities.items()]
        results = await asyncio.gather(*tasks)
        
        # Save JSON output
        with open("results.json", "w") as f:
            json.dump(results, f, indent=2)

        # Convert to Pandas DataFrame
        df = pd.DataFrame(results)
        print(df)

        # Plot temperature per city
        plt.figure(figsize=(8,5))
        plt.bar(df["city"], df["temperature"], color="skyblue")
        plt.title("Current Temperature by City")
        plt.xlabel("City")
        plt.ylabel("Temperature (°C)")
        plt.savefig("weather_plot.png")
        plt.show()

if __name__ == "__main__":
    start = time.time()
    asyncio.run(main())
    print(f"Completed in {time.time()-start:.2f} seconds")
