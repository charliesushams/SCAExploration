import pandas as pd

def avgRating(country):
    """Takes country name as input and returns the average filter coffee rating for that country"""

    df = pd.read_csv("data/filter_coffee_cleaned.csv")

    if country in df["loc_country"].values:
        filtered_df = df.loc[df["loc_country"] == country]
        average_rating = filtered_df["rating"].mean().round(1)
        print(average_rating)

    else:
        print(f"{country} not found within the dataset")

country = input("Enter a country's name to find out the average rating received by coffees from that country: ")
avgRating(country)