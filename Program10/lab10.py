import pandas as pd
import folium

# 1. Load COVID-19 Global Dataset
df = pd.read_csv("covid19_global.csv")

print("First Five Records:")
print(df.head())

# 2. Display Dataset Information
print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Select Required Columns
covid_data = df[
    ["Country", "Confirmed", "Deaths", "Recovered"]
].copy()

# 4. Calculate Death Rate
covid_data["Death_Rate"] = (
    covid_data["Deaths"] /
    covid_data["Confirmed"]
) * 100

# 5. Calculate Recovery Rate
covid_data["Recovery_Rate"] = (
    covid_data["Recovered"] /
    covid_data["Confirmed"]
) * 100

# 6. Display Processed Data
print("\n----- COVID-19 STATISTICS -----")

print(
    covid_data[
        [
            "Country",
            "Confirmed",
            "Deaths",
            "Recovered",
            "Death_Rate",
            "Recovery_Rate"
        ]
    ].head()
)

# 7. Confirmed Cases Choropleth Map
confirmed_map = folium.Map(
    location=[20, 0],
    zoom_start=2
)

folium.Choropleth(
    geo_data="countries.geojson",
    data=covid_data,
    columns=["Country", "Confirmed"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Confirmed COVID-19 Cases"
).add_to(confirmed_map)

# 8. Death Rate Choropleth Map
death_map = folium.Map(
    location=[20, 0],
    zoom_start=2
)

folium.Choropleth(
    geo_data="countries.geojson",
    data=covid_data,
    columns=["Country", "Death_Rate"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="COVID-19 Death Rate (%)"
).add_to(death_map)

# 9. Recovery Rate Choropleth Map
recovery_map = folium.Map(
    location=[20, 0],
    zoom_start=2
)

folium.Choropleth(
    geo_data="countries.geojson",
    data=covid_data,
    columns=["Country", "Recovery_Rate"],
    key_on="feature.properties.name",
    fill_color="YlGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="COVID-19 Recovery Rate (%)"
).add_to(recovery_map)

# 10. Save Maps
confirmed_map.save("confirmed_cases_map.html")
death_map.save("death_rate_map.html")
recovery_map.save("recovery_rate_map.html")

print("\nMaps saved successfully.")