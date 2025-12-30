I want to build a flask app in Python that will create a webpage where a user can input choose a base timezone and enter a number of times, and a list of target timezones. The app will convert the listed times to each time zone. It needs to have the following properties:

- The app asks for the base timezone (defaulting to the user's browser's timezone), then the times to convert, then the timezones, then a button labeled "Convert" to run the conversion. There should also be a button labeled "Clear" to empty any entered times and timezones, effectively resetting back to a fresh start.
- For the times, it should start with a box for entering a date and time, and have a button to add additional boxes (one at a time - this button should be labeled "Add a time"), to allow for entering as many times as the user desires. The user should be able to enter either 24-hour time or 12-hour time with AM/PM. They should also be able to remove any box if desired (place a button on the right hand side of the box labeled "-" that removes it). Default the first box to the current time, additional boxes should default to being empty.
- For the timezones, it should start with a box for entering a target timezone, and have a button to add additional boxes (one at a time - this button should be labeled "Add a timezone"), to allow for entering as many timezones as the user desires. Users should also be able to remove any box if desired (place a button on the right hand side of the box labeled "-" that removes it).
- The timezone boxes (including the base timezone) should allow for the following options:
    * Select from a list of all available timezones
    * Type to filter that list (so if they start typing "Tokyo" it should filter down to just "Asia/Tokyo"). This should be case-insensitive
    * Enter the name of a city (potentially including US state or country if needed). When this has been submitted, it will use the geonames.org API to look up the appropriate timezone. Since that API requires a latitude and longitude, use the openstreetmap.org API to look them up from the city name
    * Default to empty
- For the geonames.org API, read the needed username from the env variable GEONAMES_USERNAME if available, if not then from a file called geonames.user in the same directory as the app.py, and if that's not present default to demo
- The .gitignore should include geonames.user
- The output should be a grid, with each row an entered time and each column a target timezone. The first column should be labeled with the base timezone, and each subsequent column labeled with either the entered target timezone or the entered city name, as appropriate.
- The output should be displayed on the same screen as the input and the inputs should remain on the screen as entered (so they are not cleared when the "Convert" button is pressed).
- Any blank time or timezone box should be ignored. Any invalid city should return "Unknown location" for each row in its column.
- Use bootstrap to improve the appearance of the app. The defaults are fine.
- The Flask app code should be modular. At minimum, there should be separate functions for the city lookup and the timezone conversion.
- Keep all of the Python code in a single app.py file.
- There should be a descriptive README.md that explains the idea and how to use the app, how to run the app

Please create a detailed plan for how to execute this, and save it as AppPlan.md for future reference. Build the app.