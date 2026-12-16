# [Country Explorer]
# Option B- Data cleaning and CSV export

Country Explorer fetches country data from the REST Countries API. It processes each country’s name, region, population, and area, then exports the processed data to a CSV file. Users can search for countries by name or filter them by region.
## API

This project uses the [Rest Countries](https://api.restcountries.com/countries/v5) API.
This project uses the REST Countries API to fetch country names, regions, populations, and areas. I store the API key in an environment variable named 'api_key' so it is not written in my code.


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
After fetching and processing the data it export the country records to csv file and then the program shows a menu:
## CLI Interactions
Total countries fetched: 252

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
252 results exported to csv:{file_directory}
Total countries fetched: 252

=== Country Explorer ===
1. Search for a country
2. Filter by region
3. Quit
Choose an option (1-3): 2
- **Filter by region** — 
Enter a region: oceania

27 result(s) found:
----------------------------------------
----------------------------------------
American Samoa
  Region:     Oceania
  Population: 43,268
  Area:       199.0 km²
----------------------------------------
----------------------------------------
Australia
  Region:     Oceania
  Population: 27,921,150
  Area:       7,692,024.0 km²
----------------------------------------
----------------------------------------
Christmas Island
  Region:     Oceania
  Population: 1,692
  Area:       135.0 km²
----------------------------------------
----------------------------------------
Cocos (Keeling) Islands
  Region:     Oceania
  Population: 593
  Area:       14.0 km²
----------------------------------------
----------------------------------------
Cook Islands
  Region:     Oceania
  Population: 15,040
  Area:       236.0 km²
----------------------------------------
----------------------------------------
Fiji
  Region:     Oceania
  Population: 902,623
  Area:       18,272.0 km²
----------------------------------------
----------------------------------------
French Polynesia
  Region:     Oceania
  Population: 278,786
  Area:       4,167.0 km²
----------------------------------------
----------------------------------------
Guam
  Region:     Oceania
  Population: 153,836
  Area:       549.0 km²
----------------------------------------
----------------------------------------
Kiribati
  Region:     Oceania
  Population: 120,740
  Area:       811.0 km²
----------------------------------------
----------------------------------------
Marshall Islands
  Region:     Oceania
  Population: 37,548
  Area:       181.0 km²
----------------------------------------
----------------------------------------
Micronesia
  Region:     Oceania
  Population: 75,817
  Area:       702.0 km²
----------------------------------------
----------------------------------------
Naoero
  Region:     Oceania
  Population: 11,680
  Area:       21.0 km²
----------------------------------------
----------------------------------------
New Caledonia
  Region:     Oceania
  Population: 264,596
  Area:       18,575.0 km²
----------------------------------------
----------------------------------------
New Zealand
  Region:     Oceania
  Population: 4,993,923
  Area:       270,467.0 km²
----------------------------------------
----------------------------------------
Niue
  Region:     Oceania
  Population: 1,681
  Area:       260.0 km²
----------------------------------------
----------------------------------------
Norfolk Island
  Region:     Oceania
  Population: 2,188
  Area:       36.0 km²
----------------------------------------
----------------------------------------
Northern Mariana Islands
  Region:     Oceania
  Population: 46,078
  Area:       464.0 km²
----------------------------------------
----------------------------------------
Palau
  Region:     Oceania
  Population: 16,733
  Area:       459.0 km²
----------------------------------------
----------------------------------------
Papua New Guinea
  Region:     Oceania
  Population: 11,781,559
  Area:       462,840.0 km²
----------------------------------------
----------------------------------------
Pitcairn Islands
  Region:     Oceania
  Population: 35
  Area:       47.0 km²
----------------------------------------
----------------------------------------
Samoa
  Region:     Oceania
  Population: 205,557
  Area:       2,842.0 km²
----------------------------------------
----------------------------------------
Solomon Islands
  Region:     Oceania
  Population: 828,857
  Area:       28,896.0 km²
----------------------------------------
----------------------------------------
Tokelau
  Region:     Oceania
  Population: 1,411
  Area:       12.0 km²
----------------------------------------
----------------------------------------
Tonga
  Region:     Oceania
  Population: 100,179
  Area:       747.0 km²
----------------------------------------
----------------------------------------
Tuvalu
  Region:     Oceania
  Population: 10,643
  Area:       26.0 km²
----------------------------------------
----------------------------------------
Vanuatu
  Region:     Oceania
  Population: 343,320
  Area:       12,189.0 km²
----------------------------------------
----------------------------------------
Wallis and Futuna
  Region:     Oceania
  Population: 11,151
  Area:       142.0 km²
----------------------------------------


- **Look up by name** — 
Choose an option (1-3): 1       

Enter a name: france

1 result(s) found:
----------------------------------------
----------------------------------------
France
  Region:     Europe
  Population: 69,081,996
  Area:       551,695.0 km²
----------------------------------------


## Data Cleaning Decisions
The exported CSV includes name, population, region, and area.
- Name: Remove surrounding spaces. Skip non-text or blank names because a name is needed to identify and search for a country.
- Population: Convert to an integer. Skip records if conversion fails or the population is zero.
- Region: If no region . Skip records where the value is empty or None.
- Area: Convert to a float to preserve decimals. Skip records if conversion fails or the area is zero.
I export the cleaned records to countries.csv so they can be opened in a spreadsheet or used for further analysis.

## Video link
https://www.loom.com/share/17ef5df0117c496c893cec996fb6e5dd