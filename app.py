import streamlit as st
from threat_detection.detect import detect_threat_roboflow
from path_finder.path_finder import find_path
from path_finder.map_visualizer import show_path_map
from utils.utils import alert_message
from streamlit_folium import st_folium  # ✅ Make sure this import is present

st.set_page_config(layout="wide")  # Optional: Use wide layout for more space
st.title("🛰️ AI Border Security: Surveillance + Optimal Path")

option = st.selectbox("Select Operation", ["Threat Detection", "Path Optimization"])

if option == "Threat Detection":
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        detect_threat_roboflow(uploaded_file)

elif option == "Path Optimization":
    st.write("Select Border Region and Mission Type:")
    region = st.selectbox("Region", [
        "Jaisalmer", "Leh", "Sikkim", "Kargil",
        "Tawang", "Kupwara", "Poonch", "Barmer",
        "Nathula Pass", "Doklam"
    ])
    mission = st.selectbox("Mission Type", ["Stealth", "Speed", "Safety"])

        # When button is clicked, store path info in session state
    if st.button("Find Optimal Path"):
        G, path, dist = find_path(region, mission)
        st.session_state["map_data"] = (G, path, dist)

    # Only show map if we have data saved (prevents flickering)
    if "map_data" in st.session_state:
        G, path, dist = st.session_state["map_data"]
        st.success(f"📏 Route Distance: {dist:.2f} km")

        with st.container():
            st.markdown("### 🗺️ Optimal Mission Path")
            show_path_map(G, path)
            st.info("Use the ⛶ button on the map to go fullscreen.")

        alert_message("✅ Safe path created successfully", "info")
