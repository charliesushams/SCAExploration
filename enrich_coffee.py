import pandas as pd
import requests
import time

def get_region(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    r = requests.get(url)
    
    if r.status_code == requests.codes.ok:
        return r.json()[0]["region"]
    else:
        return "Unknown"

def main():
    df = pd.read_csv("data/filter_coffee_cleaned.csv")

    unique_countries = df["loc_country"].dropna().unique()

    # Create an empty dictionary to store findings
    region_map = {}

    print("Engaging API to fetch regions...")

    for country in unique_countries:
        
        region = get_region(country) 
        region_map[country] = region
        
        time.sleep(0.5) 
        print(f"Fetched region for {country}")

    # map regions onto original dataset
    df["region"] = df["loc_country"].map(region_map)

    df.to_csv("data/coffee_enriched.csv", index=False)
    print("Success: Merged dataset saved as coffee_enriched.csv")

if __name__ == "__main__":
    main()