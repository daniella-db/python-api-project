# Weather API Script

This script loads an API key from a `.env` file, calls the OpenWeatherMap API, parses the JSON response, and saves a clean weather report to `weather_output.txt`.

## Environment Variable

The `.env` file must contain:

API_KEY=your_openweathermap_api_key

## How to Run

Install dependencies:

python3 -m pip install requests python-dotenv

Run the script:

python3 dotenv_test.py