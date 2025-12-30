# Timezone Converter

A Flask web application that converts multiple times across different timezones. Enter a base timezone, one or more times, and one or more target timezones, and the app will display a conversion grid showing the input times converted to each target timezone.

## Features

- **Base Timezone Selection**: Choose your base timezone with an autocomplete dropdown. The app automatically detects your browser's timezone as the default.
- **Multiple Times**: Enter as many times as you need to convert. Each time consists of a date and time.
  - Supports both 24-hour format (e.g., 14:30) and 12-hour format with AM/PM (e.g., 2:30 PM)
  - Add or remove time inputs on the fly
  - First time defaults to the current time
- **Multiple Target Timezones**: Specify as many target timezones as needed.
  - Enter a timezone name (e.g., "America/New_York")
  - Enter a city name and the app will look up its timezone (e.g., "Tokyo", "London", "Sydney")
  - Autocomplete filtering as you type (case-insensitive)
  - Add or remove timezone inputs on the fly
- **Conversion Results**: View results in a grid format:
  - Each row represents an entered time
  - Each column represents a target timezone
  - The first column shows the base timezone with the converted time
  - Subsequent columns show the converted times for each target timezone
- **Persistent UI**: Input fields remain on screen after conversion, so you can see both inputs and results simultaneously
- **Clear Functionality**: Reset the form to start over
- **Error Handling**: 
  - Invalid city names display "Unknown location" in the results
  - Form validates required fields before conversion

## How to Use

1. **Set Base Timezone** (optional - defaults to your browser's timezone):
   - Click on the "Base Timezone" field
   - Either select from the dropdown or start typing to filter
   - You can enter a timezone name (e.g., "America/Los_Angeles") or a city name (e.g., "Los Angeles")

2. **Add Times to Convert**:
   - The first time input defaults to the current date and time
   - Set the date and time for each conversion you want to perform
   - Click "Add a time" to add more time inputs
   - Click the "-" button to remove a time input

3. **Add Target Timezones**:
   - Enter timezone names or city names in each field
   - Click "Add a timezone" to add more timezone inputs
   - Click the "-" button to remove a timezone input

4. **Convert**:
   - Click the "Convert" button to see the conversion results
   - Results will appear in a grid below the input form

5. **Clear**:
   - Click the "Clear" button to reset the form and start over

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. Clone or download this repository

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install flask pytz requests python-dateutil
   ```

4. (Optional) Set up Geonames username for city lookups:
   - Get a free account at https://www.geonames.org/
   - Either:
     - Set the environment variable: `export GEONAMES_USERNAME=your_username`
     - Or create a file called `geonames.user` in the app directory with your username
   - If not configured, the app defaults to "demo" (limited API access)

## Running the App

1. Activate the virtual environment (if not already activated):
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Run the Flask app:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## How City Lookup Works

When you enter a city name (e.g., "Tokyo", "New York"), the app performs the following steps:

1. **Location Lookup**: Uses the OpenStreetMap Nominatim API to find the latitude and longitude of the city
2. **Timezone Lookup**: Uses the Geonames API to find the timezone for that latitude and longitude
3. **Display**: Shows the resolved timezone in the results

If a city cannot be found, the result will display "Unknown location".

## API Dependencies

The app uses two external APIs:

- **OpenStreetMap Nominatim API** (https://nominatim.openstreetmap.org/):
  - Free, no authentication required
  - Used for city-to-coordinates lookup

- **Geonames API** (http://api.geonames.org/):
  - Requires a username (free account available)
  - Used for coordinates-to-timezone lookup
  - Defaults to "demo" user if not configured

## Project Structure

```
.
├── app.py                 # Main Flask application with all Python code
├── templates/
│   └── index.html        # HTML template with Bootstrap styling and JavaScript
├── .gitignore           # Git ignore file
├── README.md            # This file
└── AppPlan.md           # Project planning document
```

## Code Organization (app.py)

The `app.py` file is organized into three main sections:

### 1. Helper Functions
- `get_geonames_username()`: Retrieves Geonames API username from environment, file, or default
- `lookup_city_timezone(city_name)`: Looks up timezone for a city using OpenStreetMap and Geonames APIs
- `parse_time(time_str, date_str)`: Parses flexible time formats (24-hour and 12-hour)
- `convert_times()`: Main conversion function that coordinates the timezone conversions

### 2. Flask Routes
- `GET /`: Renders the main page with all timezones for autocomplete
- `POST /convert`: Handles conversion requests and returns results

### 3. Main
- Starts the Flask development server

## Timezone Format

The app uses the IANA timezone format (used by pytz). Examples:
- America/New_York
- Europe/London
- Asia/Tokyo
- Australia/Sydney
- UTC
- etc.

All valid pytz timezone names are supported. See the full list at: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

## Troubleshooting

### "Unknown location" appears for a timezone
- This means the city name couldn't be found
- Try:
  - Using the full city name (e.g., "New York" instead of just "NY")
  - Adding the country or state (e.g., "New York, USA" or "Sydney, Australia")
  - Using a timezone name directly instead

### City lookup is slow
- The app makes external API calls to OpenStreetMap and Geonames
- Network latency may cause delays
- Consider using timezone names directly for known timezones

### "demo" API rate limit exceeded
- If you're getting rate limit errors, set up your own Geonames account:
  1. Create an account at https://www.geonames.org/
  2. Enable the free web service
  3. Set `export GEONAMES_USERNAME=your_username`

## Browser Compatibility

The app works in all modern browsers that support:
- HTML5 date and time inputs
- ES6 JavaScript
- Intl API (for timezone detection)

## Notes

- The app respects blank fields in times and timezones (they are ignored)
- Times are validated - invalid time formats will show an error
- The first column always shows the base timezone
- Input fields retain their values after conversion for easy adjustments
- All conversions happen in real-time (no round-trip to server required for simple operations)

## License

This project is provided as-is for educational and personal use.
