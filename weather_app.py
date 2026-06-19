import re
import requests
import os
import mysql.connector
from datetime import datetime



# VALIDATION FUNCTIONS
def validate_city(city):
    pattern = r"^[A-Za-z ]+$"
    return bool(re.fullmatch(pattern, city))


def validate_country(country):
    pattern = r"^[A-Za-z ]+$"
    return bool(re.fullmatch(pattern, country))


def validate_temperature(temp):
    pattern = r"^-?\d+(\.\d+)?$"
    return bool(re.fullmatch(pattern, str(temp)))


def validate_humidity(humidity):
    pattern = r"^\d+$"
    return bool(re.fullmatch(pattern, str(humidity)))


def validate_wind_speed(speed):
    pattern = r"^\d+(\.\d+)?$"
    return bool(re.fullmatch(pattern, str(speed)))


def validate_condition(condition):
    pattern = r"^[A-Za-z ]+$"
    return bool(re.fullmatch(pattern, condition))



# MASTER VALIDATION FUNCTION
def validate_weather_data(city, country, temp, humidity, wind_speed, condition):

    city_valid = validate_city(city)
    country_valid = validate_country(country)
    temp_valid = validate_temperature(temp)
    humidity_valid = validate_humidity(humidity)
    wind_valid = validate_wind_speed(wind_speed)
    condition_valid = validate_condition(condition)

    print("\nVALIDATION REPORT")
    print("--------------------")
    print("CITY VALIDATION :", "PASSED" if city_valid else "FAILED")
    print("COUNTRY VALIDATION :", "PASSED" if country_valid else "FAILED")
    print("TEMPERATURE VALIDATION :", "PASSED" if temp_valid else "FAILED")
    print("HUMIDITY VALIDATION :", "PASSED" if humidity_valid else "FAILED")
    print("WIND SPEED VALIDATION :", "PASSED" if wind_valid else "FAILED")
    print("CONDITION VALIDATION :", "PASSED" if condition_valid else "FAILED")

    return (
        city_valid and
        country_valid and
        temp_valid and
        humidity_valid and
        wind_valid and
        condition_valid
    )



# VALIDATION LOG FILE
def write_validation_log(city, status):

    with open("validation_log.txt", "a") as file:
        file.write(
            f"{datetime.now()}\n"
            f"{city}\n"
            f"{status}\n\n"
        )



# FAILED VALIDATION COUNTER
failed_count = 0



# MYSQL CONNECTION
conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

if conn.is_connected():
    print("Connected to MySQL Successfully")


cursor = conn.cursor()

cursor.execute("SELECT DATABASE()")
print("Connected Database:", cursor.fetchone())



# WEATHER API
city_input = input("Enter City: ")

API_KEY = os.getenv("API_KEY")

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city_input}"

response = requests.get(url)

if response.status_code != 200:
    print("Failed to fetch weather data")
    exit()

data = response.json()



# EXTRACT WEATHER DATA
city = data["location"]["name"]
country = data["location"]["country"]
temp = data["current"]["temp_c"]
humidity = data["current"]["humidity"]
wind_speed = data["current"]["wind_kph"]
condition = data["current"]["condition"]["text"]

now = datetime.now()



# VALIDATION CHECK
if validate_weather_data(
        city,
        country,
        temp,
        humidity,
        wind_speed,
        condition):

    query = """
    INSERT INTO weather_reports
    (
        city,
        country,
        temperature,
        humidity,
        wind_speed,
        weather_condition,
        search_date,
        search_time
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        city,
        country,
        temp,
        humidity,
        wind_speed,
        condition,
        now.date(),
        now.time()
    )

    cursor.execute(query, values)
    conn.commit()

    write_validation_log(city, "PASSED")

    print("\nWeather Data Saved Successfully")

else:

    failed_count += 1

    write_validation_log(city, "FAILED")

    print("\nVALIDATION FAILED")
    print("RECORD NOT SAVED")



# FAILED COUNT
print("\nTOTAL FAILED VALIDATIONS :", failed_count)


# CLOSE CONNECTION
cursor.close()
conn.close()