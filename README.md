# Location to Plus Code Converter

A simple Python script that converts a location name into a [Plus Code](https://maps.google.com/pluscodes/)  
using the [OpenStreetMap Nominatim API](https://nominatim.org/release-docs/develop/api/Search/) and the  
[Open Location Code](https://github.com/google/open-location-code) library.

## Features
- Input any location name  
- Fetches latitude & longitude from Nominatim  
- Converts coordinates into a Plus Code  
- Runs in a loop for multiple queries  

## Installation
Clone the repo and install requirements:

```bash
git clone https://github.com/khushi-n-murthy/location-to-pluscode.git
cd location-to-pluscode
pip install -r requirements.txt 
``` 

## Usage
Run:
```bash
python pluscode_finder.py
```

## Example:
```bash
Enter location: Taj Mahal
Retrieving: https://nominatim.openstreetmap.org/search?q=Taj+Mahal&format=json
Retrieved 1234 characters
latitude= 27.1750123
longitude= 78.042069
Plus Code: 7JVW52GR+2V
```

(Note: The number of characters retrieved may vary depending on the API response.)

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


