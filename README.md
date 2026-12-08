# [Country Explorer]

Country Explorer fetches countries data from the REST Countries API and processes each country’s name,region, population, and area. .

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

Describe what happens when the program runs — what prompt(s) appear and what the user can do.
The program fetches up to 100 country records from the REST Countries API and displays each country’s name, region, population, and area. It then shows a menu so you can search or filter the records.
## CLI Interactions
1.Search for a country — Enter a country name when prompted. The current search works with a full country name, not a partial name.
2.Filter by region — Enter a region, such as Asia, Europe or Africa. Matching is case-insensitive.
Quit — Enter 3 to exit.
No matches or invalid choices — The program displays a message and returns to the menu.

Describe each interaction your CLI supports. For example:

- **Filter by region** — enter a region name to see all matching records
- **Look up by name** — enter a name to see details for one specific record
