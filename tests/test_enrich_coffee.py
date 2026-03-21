from enrich_coffee import get_region

def test_get_region_valid_country():
    
    region = get_region("Taiwan")

    assert region == "Asia"

def test_get_region_invalid_country():

    region = get_region("Camelot")

    assert region == "Unknown"