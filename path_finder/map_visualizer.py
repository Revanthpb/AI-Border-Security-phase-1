import folium
from folium.plugins import Fullscreen
from streamlit_folium import st_folium
import streamlit as st
import tempfile

def show_path_map(G, path):
    route_nodes = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in path]
    start_coords = route_nodes[0]

    # Create base map (no flicker!)
    m = folium.Map(location=start_coords, zoom_start=14, tiles=None)

    # ✅ Add all tile layers with attribution
    folium.TileLayer("OpenStreetMap", name="Street Map",
                     attr="© OpenStreetMap contributors").add_to(m)

    folium.TileLayer(
        tiles="https://stamen-tiles.a.ssl.fastly.net/terrain/{z}/{x}/{y}.jpg",
        name="Stamen Terrain",
        attr="Map tiles by Stamen Design, CC BY 3.0 — Map data © OpenStreetMap",
    ).add_to(m)

    folium.TileLayer(
        tiles="https://stamen-tiles.a.ssl.fastly.net/toner/{z}/{x}/{y}.png",
        name="Stamen Toner",
        attr="Map tiles by Stamen Design, CC BY 3.0 — Map data © OpenStreetMap",
    ).add_to(m)

    folium.TileLayer("CartoDB positron", name="CartoDB Positron",
                     attr="© CartoDB, © OpenStreetMap contributors").add_to(m)

    folium.TileLayer("CartoDB dark_matter", name="Dark Mode",
                     attr="© CartoDB, © OpenStreetMap contributors").add_to(m)

    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        name="Esri Satellite",
        attr="Tiles © Esri, Source: Esri, i-cubed, USDA, USGS, AEX, GeoEye"
    ).add_to(m)

    # ✅ Route polyline & markers
    folium.PolyLine(route_nodes, color="blue", weight=4.5).add_to(m)
    folium.Marker(route_nodes[0], tooltip="Start", icon=folium.Icon(color="green")).add_to(m)
    folium.Marker(route_nodes[-1], tooltip="End", icon=folium.Icon(color="red")).add_to(m)

    # ✅ Fullscreen & layer control
    Fullscreen(position="topright").add_to(m)
    folium.LayerControl().add_to(m)

    # ✅ Display map (this avoids flicker)
    st_data = st_folium(m, width=1000, height=600)

    # ✅ Download button
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as f:
        m.save(f.name)
        with open(f.name, "r", encoding="utf-8") as file:
            html_content = file.read()
        st.download_button("📥 Download Map as HTML",
                           data=html_content,
                           file_name="optimal_path_map.html",
                           mime="text/html")

    st.markdown("🔳 Use the ⛶ button (top-right) to go fullscreen.")
    st.markdown("🛰 Switch between Street / Terrain / Satellite from layer control.")
