SELECT filter_coffee_cleaned.loc_country, count(filter_coffee_cleaned.rating), round(avg(filter_coffee_cleaned.rating), 1), shipping.shipping_tier
FROM filter_coffee_cleaned
LEFT JOIN shipping ON filter_coffee_cleaned.loc_country = shipping.loc_country
GROUP BY filter_coffee_cleaned.loc_country
HAVING count(filter_coffee_cleaned.rating) > 10
ORDER BY avg(filter_coffee_cleaned.rating) DESC;