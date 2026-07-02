import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("model_rf.pkl", "rb"))

st.set_page_config(
    page_title="Student Stress Level Prediction",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Student Stress Level Prediction")
st.write("Enter the student's details below.")

st.divider()

anxiety = st.number_input("Anxiety Level", min_value=0, max_value=10, value=5)

depression = st.number_input("Depression Level", min_value=0, max_value=10, value=5)

headache = st.number_input("Headache Frequency", min_value=0, max_value=5, value=2)

sleep_quality = st.number_input("Sleep Quality", min_value=0, max_value=10, value=5)

academic_performance = st.number_input("Academic Performance", min_value=0, max_value=10, value=5)

study_load = st.number_input("Study Load", min_value=0, max_value=10, value=5)

st.divider()

if st.button("Predict Stress Level", use_container_width=True):

    sample = np.array([[
        anxiety,
        depression,
        headache,
        sleep_quality,
        academic_performance,
        study_load
    ]])

    prediction = model.predict(sample)[0]

    st.subheader("Prediction")

    if prediction == 0:
        st.success("😊 Low Stress")

    elif prediction == 1:
        st.warning("😐 Moderate Stress")

    else:
        st.error("😟 High Stress")