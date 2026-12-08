# Country  Explorer CLI

import requests
import os

API_URL = "https://api.restcountries.com/countries/v5"  
RESPONSE_FIELDS = "names.common,capitals,region,population,area"
LIMIT =100
OFFSET =0
API_KEY = os.environ.get("api_key")


# Fetch data from the REST Countries API
#Program catches API request errors, including connection and HTTP errors, and reports invalid JSON responses
def fetch_data():
    LIMIT =100
    OFFSET =0
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    params={"fields": RESPONSE_FIELDS,"limit": LIMIT,"offset": OFFSET}
    headers ={"Authorization": f"Bearer {API_KEY}"}
      
    try:
       
        response = requests.get(API_URL, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()["data"]["objects"]
        if not data:
            print("No data found.")
            return []   
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    except ValueError as e:
        print(f"Error: could not parse JSON. {e}")
        return []
    return data
def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    records = data
    result = []
    for record in records:
        capitals = record.get("capitals") or []
        result.append({
            "name": record.get("names", {}).get("common", "Unknown"),
            "capital": capitals[0].get("name", "N/A") if capitals else "N/A",
            "population": record.get("population", 0),
            "region": record.get("region", "Unknown"),
            "area": record.get("area", {}).get("kilometers", 0),
        })
    if len(records) < LIMIT:
        return []
    return result
    
  
def display_results(results):
    """Print results to the terminal in a readable format."""
    if not results:
        print("No results found.")
        return

    print(f"\n{len(results)} result(s) fetched: ")
    print("-" * 40)
    for r in results:
        print(r["name"])
        print(f"  Region:     {r.get('region', 'Unknown')}")
        print(f"  Population: {r.get('population', 0):,}")
        print(f"  Area:       {r.get('area', 0):,} km²")
        print("-" * 40)



def main():
    data = fetch_data()
    if not data:
        return 
    records = process_data(data)
    display_results(records)

    if not records:
        print("No data returned.")
        return

    print(f"Fetched {len(records)} records.")
    print(records[0]) # Print the first record for inspection

if __name__ == "__main__":
    main()