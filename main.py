import requests
import os

API_URL = "https://api.restcountries.com/countries/v5"  # Replace with your chosen API endpoint
RESPONSE_FIELDS = "names.common,capitals,region,population,area"
LIMIT =100
OFFSET =0
API_KEY = os.environ.get("api_key")

# 

def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    params={"fields": RESPONSE_FIELDS,"limit": LIMIT,"offset": OFFSET}
    headers ={"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.get(API_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    except ValueError as e:
        print(f"Error: could not parse JSON. {e}")
        return []

def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    pass


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data()
    if not data:
        return
    
        
       
    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()