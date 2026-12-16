""" Country  Explorer CLI"""
"""Option B- Data cleaning and CSV export"""
"""This script fetch country data from the REST Countries API, convert numeric values,
filter invalid records, and export the cleaned data to countries.csv and 
let users search for countries by name or filter them by region."""
import requests
import os
import csv

API_URL = "https://api.restcountries.com/countries/v5"  
RESPONSE_FIELDS = "names.common,region,population,area"
LIMIT =100
API_KEY = os.environ.get("api_key")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(BASE_DIR, "countries.csv")


# Fetch data from the REST Countries API
#Program catches API request errors, including connection and HTTP errors, and reports invalid JSON responses
def fetch_data():
    
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""

    if not API_KEY:
        print("Missing API key.")
        return []
        

    headers = {"Authorization": f"Bearer {API_KEY}"}
    all_countries = []
    offset = 0

    try:
        while True:
            params = {
                "response_fields": RESPONSE_FIELDS,
                "limit": LIMIT,
                "offset": offset}

            response = requests.get( API_URL,headers=headers,params=params)
            response.raise_for_status()
            data = response.json()

            countries = data.get("data",{}).get("objects",[])

            if not countries:
                break
            all_countries.extend(countries)
            offset += len(countries)

    
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    except (KeyError, TypeError,ValueError) as e:
        print(f"Error: unexpected response structure. {e}")
        return []

    if not all_countries:
        print("No data found.")
        return []

    return {"data": {"objects": all_countries}}
      
def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    try:
            
        records = data.get('data',{}).get('objects',[]) 
        result = []
        for record in records:
            
            name = record.get("names", {}).get("common")
            if not isinstance(name,str):
                continue
            name =name.strip()
            try:
                population =int(record.get("population"))
                area = float(record.get("area", {}).get("kilometers"))
            except(TypeError,ValueError,AttributeError) as e :
                print(f"Skipping records:{e}")
                continue
            region = record.get("region","Unknown")
        
            result.append({
                "name": name,
                "population": population,
                "region":region,
                "area": area
            })
            
        return result
    #The response is missing expected keys or has an unexpected structure.
    except (KeyError, TypeError) as e:
        print(f"Error processing data: {e}")
        return []
    except AttributeError as e:
        #A nested response value does not support the expected attribute access.
        print(f"Error processing data: {e}")
        return []
def display_results(results):
    """Print results to the terminal in a readable format."""
    if not results:
        print("No results found.")
        return
    print(f"\n{len(results)} result(s) found:")
    
    print("-" * 40)
    for r in results:
        print("-" * 40)
        print(r["name"])
        print(f"  Region:     {r['region']}")
        print(f"  Population: {r['population']:,}")
        print(f"  Area:       {r['area']:,} km²")
        print("-" * 40)
    
        
def run_cli(records):
    choice = ""
    while choice != "3":
        print(f"\nTotal countries fetched: {len(records)}")
        print("\n=== Country Explorer ===")
        print("1. Search for a country")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()
                
        if choice =="1":
            query = input("Enter a name: ").strip().casefold()
            if not query:
                print("Please enter a name.")
                continue
                    
            results = [r for r in records if query in r.get("name", "").casefold()]
            display_results(results)
            
            
        elif choice == "2":
            query = input("Enter a region: ").strip().casefold()
            if not query:
                print("Please enter a region.")
                continue
            results = [r for r in records if r.get("region", "").casefold()==query]
            display_results(results)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")   
            continue
def clean_data(records):
    """Filter processed records with missing or zero-valued field."""
    cleaned = []
    for record in records:
        if not record.get("name"):
            continue
        if record.get("population") == 0:
            continue
        if not record.get("region"):
            continue
        if not record.get("area"):
            continue

        cleaned.append({
            "name": record.get("name", "Unknown"),
            "population": record.get("population",0),
            "region": record.get("region","Unknown"),
            "area": record.get("area",0) })
    return cleaned

def export_to_csv(cleaned, filename):
    fieldnames = ["name", "population", "region", "area"]
    try:
        with open(filename,'w',newline='') as f:    
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(cleaned)
        print(f"{len(cleaned)} results exported to csv: {filename}")
    
    except(OSError,csv.Error) as e:
        print(f"Error writing to file:{e}")
def main():
    data = fetch_data()
    if not data:
        return
    records = process_data(data)
    cleaned =clean_data(records)
    export_to_csv(cleaned,filename)
    run_cli(cleaned) 

    
if __name__ == "__main__":
    main()