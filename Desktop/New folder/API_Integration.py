import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# 1. API CONFIGURATION
# -------------------------------
API_KEY = "4627116814d12a27380c4ae6c2f2ccec"
CITY = "Hyderabad"

URL = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"

# -------------------------------
# 2. FETCH DATA
# -------------------------------
response = requests.get(URL)

# Debug info
print("Status Code:", response.status_code)

if response.status_code != 200:
    print("Error:", response.text)
    exit()

data = response.json()

# -------------------------------
# 3. PROCESS DATA
# -------------------------------
records = []

for item in data['list']:
    records.append({
        "datetime": item['dt_txt'],
        "temperature": item['main']['temp'],
        "humidity": item['main']['humidity'],
        "weather": item['weather'][0]['main']
    })

df = pd.DataFrame(records)
df['datetime'] = pd.to_datetime(df['datetime'])

# -------------------------------
# 4. VISUALIZATION
# -------------------------------
sns.set()

# Temperature Plot
plt.figure()
plt.plot(df['datetime'], df['temperature'])
plt.title("Temperature Forecast")
plt.xlabel("Date Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Humidity Plot
plt.figure()
sns.lineplot(x='datetime', y='humidity', data=df)
plt.title("Humidity Forecast")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Weather Distribution
plt.figure()
sns.countplot(x='weather', data=df)
plt.title("Weather Condition Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# 5. SAVE OUTPUT
# -------------------------------
df.to_csv("weather_data.csv", index=False)
print("✅ Data saved to weather_data.csv")