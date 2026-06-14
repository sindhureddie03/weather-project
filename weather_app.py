import mysql.connector 

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Sindhureddy@3",
    database = "weather_db"
)

if conn.is_connected():
    print("Connected to mysql successfully")



import requests
from datetime import datetime

city = input("Enter City: ")

API_KEY = "aed0666b66e144ddb8a92036261306"

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

response = requests.get(url)
print("Status Code:", response.status_code)
print("Response Text:")
print(response.text)

data = response.json()


cursor = conn.cursor()
cursor = conn.cursor()

cursor.execute("SELECT DATABASE()")
print("Connected Database:", cursor.fetchone())

cursor.execute("DESC weather_reports")
for row in cursor.fetchall():
    print(row)

query = """
INSERT INTO weather_reports
(city,country,temperature,humidity,wind_speed,weather_condition,search_date,search_time)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
"""

now = datetime.now()

values = (
    data["location"]["name"],
    data["location"]["country"],
    data["current"]["temp_c"],
    data["current"]["humidity"],
    data["current"]["wind_kph"],
    data["current"]["condition"]["text"],
    now.date(),
    now.time()
)

print("Values being inserted:")
print(values)
cursor.execute(query, values)
conn.commit()

print("Weather data saved successfully")