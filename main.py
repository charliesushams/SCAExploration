import pandas as pd
import numpy as np

df = pd.read_csv("data/coffee_reviews.csv")

#Label each coffee based on whether it was reviewed as an Espresso or not
df.loc[df.desc_1.str.contains("[E-e]spresso"), "Espresso"] = "y"
df["Espresso"] = df["Espresso"].fillna("n")

df_filter_coffee = df[df.Espresso == "n"]

#Clean outliers
df_filter_coffee.at[2034, "loc_country"] = "Taiwan"
df_filter_coffee.at[837, "loc_country"] = "United States"

try:
    df_filter_coffee.to_csv("data/filter_coffee_cleaned.csv", index=False)
    print("Successfully created cleaned filter coffee csv")
except:
    print("Failed to create cleaned CSV file")