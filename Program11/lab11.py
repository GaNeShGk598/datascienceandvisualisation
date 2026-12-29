import pandas as pd
import folium

# 1. Load Tourist Attractions Dataset
df = pd.read_csv("tourist_attractions.csv")

# 2. Display Dataset
print("First Five Records:")
display(df.head())

print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Create Base Map
tourist_map = folium.Map(
    location=[15.3, 75.7],
    zoom_start=7
)

# 4. Define Marker Colors
category_colors = {
    "Historical": "red",
    "Nature": "green",
    "Beach": "blue",
    "Wildlife": "darkgreen",
    "Architecture": "purple"
}

# 5. Add Tourist Locations
for _, row in df.iterrows():

    popup_text = f"""
    <b>{row['Name']}</b><br>
    City: {row['City']}<br>
    State: {row['State']}<br>
    Category: {row['Category']}<br>
    Description: {row['Description']}
    """

    marker_color = category_colors.get(
        row["Category"],
        "gray"
    )

    folium.Marker(
        location=[
            row["Latitude"],
            row["Longitude"]
        ],
        tooltip=row["Name"],
        popup=folium.Popup(
            popup_text,
            max_width=300
        ),
        icon=folium.Icon(
            color=marker_color,
            icon="info-sign"
        )
    ).add_to(tourist_map)

# 6. Add Legend
legend_html = """
<div style="
position: fixed;
bottom: 50px;
left: 50px;
width: 180px;
background-color: white;
border: 2px solid grey;
z-index: 9999;
padding: 10px;
font-size: 14px;
">

<b>Tourist Attraction Types</b><br><br>

<span style="color:red;">●</span> Historical<br>
<span style="color:green;">●</span> Nature<br>
<span style="color:blue;">●</span> Beach<br>
<span style="color:darkgreen;">●</span> Wildlife<br>
<span style="color:purple;">●</span> Architecture

</div>
"""

tourist_map.get_root().html.add_child(
    folium.Element(legend_html)
)

# 7. Display Map
tourist_map

# 8. Save Map
tourist_map.save(
    "tourist_attractions_map.html"
)

print(
    "Interactive tourist map saved successfully."
)