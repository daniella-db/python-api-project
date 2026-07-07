import requests

# API URL
url = "https://api.open-meteo.com/v1/forecast?latitude=51.5&longitude=-0.1&current_weather=true"

# Send GET request
response = requests.get(url)

# Convert JSON to a Python dictionary
data = response.json()

# Print the current weather
print(data["current_weather"])