import urllib.request
import urllib.parse
import json
from openlocationcode import (
    openlocationcode as olc,
)  # Import OLC for Plus Code operations

# Base URL for OpenStreetMap Nominatim API
serviceurl = "https://nominatim.openstreetmap.org/search?"

# Infinite loop to allow multiple location lookups
while True:
    # Ask user for a location (empty input quits the program)
    address = input("Enter location: ")
    if len(address) < 1:
        print("Exiting program.")
        break

    # Prepare query parameters for Nominatim
    address = address.strip()
    parms = dict()
    parms["q"] = address  # the location string to search for
    parms["format"] = "json"  # response format
    parms["limit"] = 1  # return only the best match

    # Build final URL with query string
    url = serviceurl + urllib.parse.urlencode(parms)
    print("Retrieving", url)

    # Send HTTP request and read response
    uh = urllib.request.urlopen(url)
    data = uh.read().decode()
    print("Retrieved", len(data), "characters")

    # Try parsing the response JSON
    try:
        js = json.loads(data)
    except:
        js = None

    # Handle errors or empty results
    if not js or len(js) == 0:
        print("==== Download error ====")
        print(data)
        continue

    # Extract latitude and longitude from API result
    lat = float(js[0]["lat"])
    lon = float(js[0]["lon"])

    print("Latitude:", lat)
    print("Longitude:", lon)

    # Convert coordinates to a Plus Code using OLC
    plus_code = olc.encode(lat, lon)
    print("Plus Code:", plus_code)
    # Add a break here if you want the program to stop after one search
    # break
