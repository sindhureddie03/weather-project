import requests
import os
from dotenv import load_dotenv

load_dotenv()

city = "Hyderabad"

API_KEY = os.getenv("API_KEY")

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

response = requests.get(url)
data = response.json()

print("City:", data["location"]["name"])
print("Country:", data["location"]["country"])
print("Temperature:", data["current"]["temp_c"])



print("City:", data["location"]["name"])
print("Country:", data["location"]["country"])
print("Temperature:", data["current"]["temp_c"], "°C")
print("Condition:", data["current"]["condition"]["text"])
print("Humidity:", data["current"]["humidity"], "%")
print("Wind Speed:", data["current"]["wind_kph"], "km/h")

