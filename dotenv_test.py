from dotenv import load_dotenv
import os
import requests

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    print("Error: API_KEY is missing. Check your .env file.")
    exit()

url = f"https://api.openweathermap.org/data/2.5/weather?q=London&appid={api_key}&units=metric"

response = requests.get(url)

if response.status_code != 200:
    print("Error: API request failed.")
    print(response.json())
    exit()

data = response.json()

if not data:
    print("Error: Empty response from API.")
    exit()

result = (
    f"City: {data['name']}\n"
    f"Temperature: {data['main']['temp']} °C\n"
    f"Weather: {data['weather'][0]['description']}\n"
    f"Humidity: {data['main']['humidity']}%\n"
)

print(result)

with open("weather_output.txt", "w") as file:
    file.write(result)

print("Saved to weather_output.txt")