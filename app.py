import os
import pytz
import requests
from datetime import datetime
from dateutil import parser as date_parser
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ============================================================================
# Helper Functions
# ============================================================================

def get_geonames_username():
    """
    Get the geonames API username from environment variable, file, or default.
    Priority:
    1. GEONAMES_USERNAME environment variable
    2. geonames.user file in app directory
    3. "demo" as default
    """
    # Check environment variable
    username = os.environ.get('GEONAMES_USERNAME')
    if username:
        return username
    
    # Check geonames.user file
    username_file = os.path.join(os.path.dirname(__file__), 'geonames.user')
    if os.path.exists(username_file):
        with open(username_file, 'r') as f:
            username = f.read().strip()
            if username:
                return username
    
    # Default
    return "demo"


def lookup_city_timezone(city_name):
    """
    Look up the timezone for a city using OpenStreetMap and Geonames APIs.
    
    Args:
        city_name: Name of city (may include state/country)
    
    Returns:
        Timezone string (e.g., "Asia/Tokyo") or None if not found
    """
    if not city_name or not city_name.strip():
        return None
    
    try:
        # Step 1: Get latitude and longitude from OpenStreetMap
        osm_url = "https://nominatim.openstreetmap.org/search"
        osm_params = {
            'q': city_name,
            'format': 'json',
            'limit': 1
        }
        osm_headers = {
            'User-Agent': 'Timezone-convert'
        }
        osm_response = requests.get(osm_url, params=osm_params, headers=osm_headers, timeout=5)
        osm_response.raise_for_status()
        
        osm_data = osm_response.json()
        if not osm_data:
            return None
        
        lat = float(osm_data[0]['lat'])
        lon = float(osm_data[0]['lon'])
        
        # Step 2: Get timezone from Geonames
        geonames_url = "http://api.geonames.org/timezoneJSON"
        geonames_username = get_geonames_username()
        geonames_params = {
            'lat': lat,
            'lng': lon,
            'username': geonames_username
        }
        geonames_response = requests.get(geonames_url, params=geonames_params, timeout=5)
        geonames_response.raise_for_status()
        
        geonames_data = geonames_response.json()
        if 'timezoneId' in geonames_data:
            return geonames_data['timezoneId']
        
        return None
    
    except Exception as e:
        print(f"Error looking up city '{city_name}': {str(e)}")
        return None


def parse_time(time_str, date_str):
    """
    Parse a time string that may be in 24-hour or 12-hour format.
    
    Args:
        time_str: Time string (e.g., "14:30" or "2:30 PM")
        date_str: Date string from HTML date input (YYYY-MM-DD)
    
    Returns:
        datetime object or None if parsing fails
    """
    if not time_str or not date_str:
        return None
    
    try:
        # Try to parse the time string
        combined_str = f"{date_str} {time_str}"
        dt = date_parser.parse(combined_str)
        return dt
    except Exception as e:
        print(f"Error parsing time '{time_str}' with date '{date_str}': {str(e)}")
        return None


def convert_times(base_tz_str, times_data, target_tzs_input):
    """
    Convert times from base timezone to target timezones.
    
    Args:
        base_tz_str: Base timezone string (must be valid pytz timezone)
        times_data: List of dicts with 'date' and 'time' keys
        target_tzs_input: List of timezone strings or city names
    
    Returns:
        Dict with keys:
        - 'success': bool
        - 'error': error message if success is False
        - 'base_tz': base timezone (or "Unknown" if not found)
        - 'target_tzs': list of dicts with 'name' (timezone or city) and 'timezone' (or None)
        - 'rows': list of converted times per row
    """
    result = {
        'success': True,
        'error': None,
        'base_tz': None,
        'target_tzs': [],
        'rows': []
    }
    
    # Validate and resolve base timezone
    base_tz = None
    if base_tz_str and base_tz_str.strip():
        if base_tz_str in pytz.all_timezones:
            base_tz = pytz.timezone(base_tz_str)
            result['base_tz'] = base_tz_str
        else:
            # Try to look it up as a city
            resolved_tz = lookup_city_timezone(base_tz_str)
            if resolved_tz:
                base_tz = pytz.timezone(resolved_tz)
                result['base_tz'] = resolved_tz
            else:
                result['base_tz'] = "Unknown location"
                return result
    else:
        result['error'] = "Base timezone is required"
        result['success'] = False
        return result
    
    # Resolve target timezones (store timezone names, not objects)
    target_tz_objects = []  # Keep timezone objects separately for conversion
    
    for tz_input in target_tzs_input:
        if not tz_input or not tz_input.strip():
            continue
        
        tz_obj = None
        tz_name = None
        tz_display = tz_input
        
        if tz_input in pytz.all_timezones:
            tz_obj = pytz.timezone(tz_input)
            tz_name = tz_input
        else:
            # Try to look it up as a city
            resolved_tz = lookup_city_timezone(tz_input)
            if resolved_tz:
                tz_obj = pytz.timezone(resolved_tz)
                tz_name = resolved_tz
            else:
                # Invalid city - still add it but mark timezone as None
                tz_obj = None
                tz_name = None
        
        result['target_tzs'].append({
            'name': tz_display,
            'timezone': tz_name
        })
        target_tz_objects.append(tz_obj)
    
    if not result['target_tzs']:
        result['error'] = "At least one target timezone is required"
        result['success'] = False
        return result
    
    # Parse and convert times
    for time_data in times_data:
        if not time_data.get('date') or not time_data.get('time'):
            continue
        
        dt = parse_time(time_data['time'], time_data['date'])
        if dt is None:
            result['error'] = f"Could not parse time: {time_data['time']}"
            result['success'] = False
            return result
        
        # Localize to base timezone
        try:
            dt_base = base_tz.localize(dt.replace(tzinfo=None))
        except Exception as e:
            result['error'] = f"Error localizing time: {str(e)}"
            result['success'] = False
            return result
        
        # Convert to each target timezone
        row = {
            'base_time': dt_base.strftime('%H:%M')
        }
        
        for idx, tz_info in enumerate(result['target_tzs']):
            tz_obj = target_tz_objects[idx]
            if tz_obj is None:
                # Invalid city
                row[tz_info['name']] = "Unknown location"
            else:
                dt_target = dt_base.astimezone(tz_obj)
                row[tz_info['name']] = dt_target.strftime('%H:%M')
        
        result['rows'].append(row)
    
    if not result['rows']:
        result['error'] = "At least one valid time is required"
        result['success'] = False
        return result
    
    return result


# ============================================================================
# Flask Routes
# ============================================================================

@app.route('/')
def index():
    """Render the main page."""
    # Get all available timezones for the autocomplete
    timezones = list(pytz.all_timezones)
    return render_template('index.html', timezones=timezones)


@app.route('/convert', methods=['POST'])
def convert():
    """Handle timezone conversion request."""
    try:
        data = request.get_json()
        
        if data is None:
            raise ValueError("Request body is not valid JSON")
        
        base_tz = data.get('base_tz', '').strip()
        times_data = data.get('times', [])
        target_tzs = [tz.strip() for tz in data.get('target_tzs', []) if tz.strip()]
        
        # Call the conversion function
        result = convert_times(base_tz, times_data, target_tzs)
        
        return jsonify(result)
    
    except Exception as e:
        error_msg = f"Server error: {str(e)}"
        print(f"ERROR in /convert: {error_msg}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': error_msg
        }), 500


if __name__ == '__main__':
    app.run(debug=True)
