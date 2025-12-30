# Flask Timezone Converter App - Detailed Plan

## Project Overview
A Flask web application that converts multiple times across different timezones. Users input a base timezone, one or more times, and one or more target timezones, then the app displays a conversion grid.

## Architecture

### Backend (app.py)
Single Python file with modular structure containing:

1. **Flask Setup**
   - Initialize Flask app
   - Load geonames username from env var, file, or default
   - Configure routes

2. **Helper Functions**
   - `get_geonames_username()`: Read geonames username from environment or file
   - `lookup_city_timezone(city_name)`: 
     - Use OpenStreetMap API to get latitude/longitude from city name
     - Use Geonames API to get timezone from lat/long
     - Return timezone or None if not found
   - `convert_times(base_tz, times, target_tzs)`:
     - Parse input times (24-hour and 12-hour with AM/PM)
     - Create datetime objects
     - Convert to each target timezone
     - Return conversion results as structured data

3. **Routes**
   - `GET /`: Render main page with form
   - `POST /convert`: Handle conversion request
     - Accept JSON with base_tz, times[], target_tzs[]
     - Call conversion function
     - Return grid data as JSON

### Frontend (templates/index.html)

1. **Layout Sections**
   - Base Timezone selector
   - Times input section (dynamic)
   - Target Timezones section (dynamic)
   - Action buttons (Convert, Clear)
   - Results grid (initially hidden)

2. **Base Timezone Input**
   - Autocomplete dropdown with all pytz timezones
   - Filter by typing (case-insensitive)
   - JavaScript to detect browser timezone and set as default

3. **Times Section**
   - Initial datetime input for current time
   - "Add a time" button to add more inputs
   - Each time has:
     - Date input (HTML5 date picker)
     - Time input (HTML5 time picker)
     - Remove button ("-")

4. **Target Timezones Section**
   - Multiple timezone input fields (like base timezone)
   - Each field is autocomplete with all pytz timezones
   - "Add a timezone" button to add more inputs
   - Each timezone field has:
     - Timezone/city name input
     - Remove button ("-")

5. **Results Grid**
   - Table with:
     - First column: base timezone label and converted times
     - Subsequent columns: each target timezone label (or city name) with converted times
   - Empty initially, populated after conversion
   - Remains on screen after conversion

6. **Styling**
   - Bootstrap 5 for responsive design
   - Clean, organized layout
   - Input groups for timezone selectors

### JavaScript Functionality

1. **Timezone Detection**
   - Use Intl API to get browser's timezone
   - Set as default in base timezone field

2. **Dynamic Input Management**
   - Add time input with default to current datetime
   - Remove time input
   - Add timezone input with default empty
   - Remove timezone input

3. **Autocomplete for Timezone Fields**
   - Fetch all pytz timezones on page load
   - Implement case-insensitive filtering
   - Display filtered list as user types
   - Allow selection from list or custom entry

4. **Conversion Handling**
   - Validate inputs (at least one time and one timezone)
   - Send POST request with form data
   - Parse response and display results grid
   - Keep input fields intact after conversion

5. **Clear Button**
   - Reset times to single empty (except first defaults to now)
   - Reset timezones to single empty
   - Clear results grid
   - Clear base timezone to browser default

### API Integration

1. **OpenStreetMap API**
   - Endpoint: https://nominatim.openstreetmap.org/search
   - Query: city name
   - Returns: latitude, longitude

2. **Geonames API**
   - Endpoint: http://api.geonames.org/timezoneJSON
   - Query: latitude, longitude, username
   - Returns: timezone name

3. **Error Handling**
   - Invalid city returns "Unknown location" for all columns
   - Network errors handled gracefully
   - Blank inputs ignored

### File Structure
```
/workspaces/codespaces-blank/
├── app.py
├── templates/
│   └── index.html
├── .gitignore
├── README.md
└── AppPlan.md
```

### Data Flow

1. **Initial Load**
   - GET / renders template
   - JavaScript detects browser timezone
   - JavaScript loads timezone list for autocomplete

2. **User Interaction**
   - User fills base timezone, times, target timezones
   - User clicks "Convert" button

3. **Conversion Request**
   - JavaScript collects form data
   - POST /convert with JSON payload:
     ```json
     {
       "base_tz": "America/New_York",
       "times": ["2025-12-30T14:30", "2025-12-30T09:15"],
       "target_tzs": ["Asia/Tokyo", "Europe/London", "Sydney"]
     }
     ```

4. **Server Processing**
   - Parse request data
   - For each city name in target_tzs:
     - Lookup timezone using OpenStreetMap + Geonames
   - For each time in times:
     - Parse time string
     - Convert to each target timezone
   - Build results grid structure

5. **Response & Display**
   - Return JSON with conversion results
   - JavaScript builds HTML table
   - Display grid on page
   - Keep input fields unchanged

### Dependencies
- Flask
- pytz (timezone handling)
- requests (API calls)
- python-dateutil (time parsing)

### Key Implementation Details

1. **Time Parsing**
   - Use python-dateutil to parse flexible time formats
   - Support: "14:30", "2:30 PM", "2:30pm", "02:30 PM"
   - Combine with date input

2. **Timezone Validation**
   - Check against pytz.all_timezones
   - Try to parse as city using APIs if not in timezone list

3. **Results Structure**
   - Grid format: rows = times, columns = timezones
   - First column = base timezone
   - Cell value = converted time in HH:MM 24-hour format

4. **Geonames Username**
   - Check: GEONAMES_USERNAME env variable
   - Check: ./geonames.user file
   - Default: "demo"

5. **Error Messages**
   - Invalid city: "Unknown location"
   - Invalid time: Show error (don't convert)
   - Network error: Show error message

### Bootstrap Components Used
- Container and grid system
- Form groups and input groups
- Buttons (primary, danger)
- Table (striped, bordered)
- Alerts for errors
