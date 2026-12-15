# [Country Explorer]

Country Explorer fetches countries data from the REST Countries API and processes each country’s name,region, population, and area.Users can search for a country by name or filter countries by region.After each search or region filter, the displayed results are saved to 'countries.csv' in the project folder, replacing the previous export.

## API

This project uses the [Rest Countries](https://api.restcountries.com/countries/v5) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

Describe what happens when the program runs — what prompt(s) appear 
After fetching and displaying the country records, the program shows a menu:
## CLI Interactions
Total countries fetched: 100

=== Country Explorer ===
1. Search for a country
2. Filter by region
3. Quit
Choose an option (1-3): 

1.Search by country name — Enter a full or partial country name to see matching records. For example, searching land may return Finland, Iceland, Ireland, and other matches.
2.Filter by region — Enter a region, such as Americas, Asia, Europe, Africa, Oceania or Antarctic . Matching is case-insensitive.
3.Quit — Enter 3 to exit.
No matches or invalid choices — The program displays a message and returns to the menu.
CSV export — After each search or region filter, the displayed results are saved to 'countries.csv' in the project folder, replacing the previous export.

Describe each interaction your CLI supports. For example:
Total countries fetched: 100

=== Country Explorer ===
1. Search for a country
2. Filter by region
3. Quit
Choose an option (1-3): 2
- **Filter by region** — 
Enter a region: oceania
8 result(s) found:
----------------------------------------
----------------------------------------
American Samoa
  Region:     Oceania
  Population: 43,268
  Area:       199 km²
----------------------------------------
----------------------------------------
Australia
  Region:     Oceania
  Population: 27,921,150
  Area:       7,692,024 km²
----------------------------------------
----------------------------------------
Christmas Island
  Region:     Oceania
  Population: 1,692
  Area:       135 km²
----------------------------------------
----------------------------------------
Cocos (Keeling) Islands
  Region:     Oceania
  Population: 593
  Area:       14 km²
----------------------------------------
----------------------------------------
Cook Islands
  Region:     Oceania
  Population: 15,040
  Area:       236 km²
----------------------------------------
----------------------------------------
Fiji
  Region:     Oceania
  Population: 902,623
  Area:       18,272 km²
----------------------------------------
----------------------------------------
French Polynesia
  Region:     Oceania
  Population: 278,786
  Area:       4,167 km²
----------------------------------------
----------------------------------------
Guam
  Region:     Oceania
  Population: 153,836
  Area:       549 km²
----------------------------------------

- **Look up by name** — 
Choose an option (1-3): 1       
Enter a name: land

13 result(s) found:
----------------------------------------
----------------------------------------
Bouvet Island
  Region:     Antarctic
  Population: 0
  Area:       49 km²
----------------------------------------
----------------------------------------
British Virgin Islands
  Region:     Americas
  Population: 38,984
  Area:       151 km²
----------------------------------------
----------------------------------------
Caribbean Netherlands
  Region:     Americas
  Population: 31,980
  Area:       328 km²
----------------------------------------
----------------------------------------
Cayman Islands
  Region:     Americas
  Population: 90,577
  Area:       264 km²
----------------------------------------
----------------------------------------
Christmas Island
  Region:     Oceania
  Population: 1,692
  Area:       135 km²
----------------------------------------
----------------------------------------
Cocos (Keeling) Islands
  Region:     Oceania
  Population: 593
  Area:       14 km²
----------------------------------------
----------------------------------------
Cook Islands
  Region:     Oceania
  Population: 15,040
  Area:       236 km²
----------------------------------------
----------------------------------------
Falkland Islands
  Region:     Americas
  Population: 3,662
  Area:       12,173 km²
----------------------------------------
----------------------------------------
Faroe Islands
  Region:     Europe
  Population: 55,466
  Area:       1,393 km²
----------------------------------------
----------------------------------------
Finland
  Region:     Europe
  Population: 5,664,010
  Area:       338,424 km²
----------------------------------------
----------------------------------------
French Southern and Antarctic Lands
  Region:     Antarctic
  Population: 400
  Area:       7,747 km²
----------------------------------------
----------------------------------------
Greenland
  Region:     Americas
  Population: 56,945
  Area:       2,166,086 km²
----------------------------------------
----------------------------------------
Heard Island and McDonald Islands
  Region:     Antarctic
  Population: 0
  Area:       412 km²
----------------------------------------
## Data Cleaning Decisions
The exported csv includes 'name','population','region' and 'area'.
I used type coercion to convert population values to integers and area values to decimal numbers. If conversion failed, I used zero as the default. I also normalized user input with .strip() and .casefold() so extra spaces and capital letters did not affect searches.

- Name :use 'name.common',if there is missing 'name' key return as empty dictionary';use 'unknown' if the 'common' key is missing.
- Population : Convert the value to integer; replace with  0 if conversion fails.
- Region: Use the API value; use unknown if the field is missing.
- Area : Convert area.kilometers to a float ; replace with 0 if conversion fails. 