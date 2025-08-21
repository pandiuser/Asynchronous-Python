**🌦️ Async Weather Aggregator:**

A Python project that demonstrates the power of asynchronous programming using asyncio and aiohttp.
It fetches live weather data for multiple cities concurrently, stores results in JSON, and visualizes them with Pandas + Matplotlib.

This project also compares synchronous vs asynchronous execution time to show the performance boost with async.

**🚀 Features:**

Fetch weather data from Open-Meteo API using async API calls

Concurrent execution with asyncio + aiohttp

Save results in JSON format

Pandas DataFrame for analysis

Matplotlib visualization (weather_plot.png)

Benchmarking: Compare sync vs async execution time

**📂 Project Structure**
async-weather-aggregator/
│── weather_async.py       # Async program with visualization
│── weather_sync.py        # Sync version (for comparison)
│── results.json           # Output (weather data)
│── weather_plot.png       # Visualization chart
│── README.md              # Documentation
│── requirements.txt       # Dependencies

**🛠 Installation**

Clone the repo:

git clone https://github.com/yourusername/async-weather-aggregator.git
cd async-weather-aggregator

**Create and activate a virtual environment:**

python -m venv env
source env/bin/activate   # On Linux/Mac
env\Scripts\activate      # On Windows


**Install dependencies:**

pip install -r requirements.txt

**▶️ Usage**

**Run Async Version:**

python weather_async.py


**Run Sync Version (for comparison):**

python weather_sync.py

**📊 Example Output**
JSON (results.json)
[
  {
    "city": "London",
    "temperature": 20.1,
    "windspeed": 5.6
  },
  {
    "city": "New York",
    "temperature": 25.3,
    "windspeed": 3.8
  }
]

**Pandas DataFrame (console output)**
      city  temperature  windspeed
0    London        20.1        5.6
1  New York        25.3        3.8
2     Paris        21.7        4.2
3     Tokyo        28.4        2.9

**Visualization (weather_plot.png)**

📊 Bar chart showing current temperature by city.

⚡ Benchmarking
Version	Execution Time
Sync	~3.5s
Async	~0.9s

✅ Async is ~4x faster when fetching multiple cities concurrently.

**📌 Requirements**
aiohttp
pandas
matplotlib

**💡 Key Learning**

This project demonstrates:

Writing async functions in Python

Using asyncio.gather for concurrency

Comparing sync vs async performance

Turning raw API data into insightful visualizations
