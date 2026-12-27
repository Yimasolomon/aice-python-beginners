african_countries_raw = "Nigeria, Ghana, Kenya, Senegal, Ethiopia"
target_date_raw = "27/12/2026"

countries_list = african_countries_raw.split(", ")
date_parts = target_date_raw.split("/")

print("Countries:", countries_list)
print("Day:", date_parts[0])
print("Month:", date_parts[1])
print("Year:", date_parts[2])
