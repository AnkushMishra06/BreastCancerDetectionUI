import streamlit as st
import requests

st.set_page_config(page_title="Breast Cancer Prediction", layout="wide")

st.title("Breast Cancer Detection",anchor=False,text_alignment="center")
st.write("Enter Tumor features to get a prediction of it being Malignant or Benign")

API_URL = "https://breastcancerdetection-hik9.onrender.com/predict"

col1 = st.columns(3)
with col1[0]:
    f1 = st.number_input("Clump Thickness", min_value=1, max_value=10, step=1, value=1)
with col1[1]:
    f2 = st.number_input("Cell Size Uniformity", min_value=1, max_value=10, step=1, value=1)
with col1[2]:
    f3 = st.number_input("Cell Shape Uniformity", min_value=1, max_value=10, step=1, value=1)

col2 = st.columns(3)
with col2[0]:
    f4 = st.number_input("Adhesiveness", min_value=1, max_value=10, step=1, value=1)
with col2[1]:
    f5 = st.number_input("Epithelial Cell Size", min_value=1, max_value=10, step=1, value=1)
with col2[2]:
    f6 = st.number_input("Nuclei", min_value=1, max_value=10, step=1, value=1)

col3 = st.columns(3)
with col3[0]:
    f7 = st.number_input("Chromatin", min_value=1, max_value=10, step=1, value=1)
with col3[1]:
    f8 = st.number_input("Nucleoli", min_value=1, max_value=10, step=1, value=1)
with col3[2]:
    f9 = st.number_input("Mitoses", min_value=1, max_value=10, step=1, value=1)

features = [f1,f2,f3,f4,f5,f6,f7,f8,f9]

if st.button("Predict"):
    try:
        response = requests.post(
            API_URL,
            json={"features": features}
        )
    except requests.exceptions.RequestException as e:
        st.error(f"API connection failed : {e}")
        st.stop()

    if response.status_code==200:
        result = response.json()
        prediction = result['prediction']

        if prediction == 1:
            st.write("Malignant Tumor")
        else:
            st.write("Benign Tumor")
    else:
        st.warning("Error Communicating with API")