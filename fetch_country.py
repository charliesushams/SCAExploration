import requests

def get_country_info(country_name):

    url = f"https://restcountries.com/v3.1/name/{country_name}"
    
    r = requests.get(url)

    if r.status_code == requests.codes.ok:
        print("Succesful request!")
        print(r.json())

    else:
        print(f"Unsuccessful request: {r.status_code}")

    
get_country_info("Taiwan")