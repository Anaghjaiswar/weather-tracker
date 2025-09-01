# Weather Tracker

## Problem Statement
The objective was to develop a Python application that fetches and displays current weather information for multiple cities using WeatherAPI.com. This project demonstrates skills in classes, loops, modular functions, user-defined modules, API integration, and virtual environments.

## Approach
- The application is organized into modules for clean separation of concerns:
  - `weather_module.py` defines a `Weather` class to represent weather data.
  - `weather_utils.py` contains the function to fetch weather data from the API.
  - `main.py` handles user input and displays the weather report.
- The app uses the `requests` library to interact with the WeatherAPI.
- Environment variables are managed using `python-dotenv` for secure API key handling.

## Setup and Run

1. **Clone the repository** and navigate to the `weather_tracker` folder.

2. **Create and activate a virtual environment** (recommended):

   ```sh
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```sh
   pip install -r requirements.txt
   ```

4. **Set up your API key**:
   - Create a `.env` file in the `weather_tracker` folder.
   - Add your WeatherAPI key:
     ```
     WEATHER_API_KEY=your_api_key_here
     ```

5. **Run the application**:

   ```sh
   python main.py
   ```

## Example Input and Output

**Input:**
```
Enter city names (type 'done' to finish):
City: London
City: Mumbai
City: done
```

**Output:**
```
Weather Report:
London: Temp = 18°C, Condition = Partly cloudy, Humidity = 65%, Wind = 13 km/h, Last Updated = 2025-09-01 09:00
------------------------------------------------------------------------------------------------------------------------
Mumbai: Temp = 29°C, Condition = Rain, Humidity = 88%, Wind = 9 km/h, Last Updated = 2025-09-01 09:00
------------------------------------------------------------------------------------------------------------------------
```

---

**Note:** Ensure your API key is valid and you have an active internet connection.
