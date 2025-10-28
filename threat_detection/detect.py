from roboflow import Roboflow
import tempfile
import streamlit as st
from PIL import Image

RF_API_KEY = "eJXIzMejhhw7o8To8yir"
PROJECT_NAME = "weapon-detection-m7qso"
VERSION = 1

rf = Roboflow(api_key=RF_API_KEY)
project = rf.project(PROJECT_NAME)
model = project.version(VERSION).model

def detect_threat_roboflow(uploaded_file):
    if model is None:
        st.error("Model not loaded properly, cannot run prediction.")
        return

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tfile:
        tfile.write(uploaded_file.read())
        temp_img_path = tfile.name

    st.image(Image.open(temp_img_path), caption="Uploaded Image")

    try:
        results = model.predict(temp_img_path, confidence=10).json()
    except Exception as e:
        st.error(f"Error when running prediction: {e}")
        return

    st.write("RAW Detection Results:", results.get('predictions', []))

    threat_labels = {"gun", "pistol", "knife", "rifle", "weapon"}
    detected = {pred.get('class', '').lower() for pred in results.get('predictions', [])}

    if threat_labels & detected:
        st.error("🚨 THREAT detected!")
    else:
        st.success("✅ No threats detected.")
