
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Heart Disease Prediction",layout="wide")
st.title("Heart Disease Predictor")


model=joblib.load("best_model.pkl")
df=pd.read_csv("heart.csv")


st.divider()

st.header("👤 Patient Information")

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age",min_value=1,max_value=120,value=40)
    sex = st.selectbox("Sex",sorted(df["Sex"].dropna().unique().tolist()))
    chest_pain = st.selectbox("Chest Pain Type",sorted(df["ChestPainType"].dropna().unique().tolist()))
    resting_bp = st.number_input("Resting Blood Pressure",min_value=0,max_value=300,value=120)

with col2:
    cholesterol = st.number_input("Cholesterol",min_value=0,max_value=700,value=200)
    fasting_bs = st.selectbox("Fasting Blood Sugar",sorted(df["FastingBS"].dropna().unique().tolist()))
    resting_ecg = st.selectbox("Resting ECG",sorted(df["RestingECG"].dropna().unique().tolist()))
    max_hr = st.number_input("Maximum Heart Rate",min_value=0,max_value=250,value=150)

with col3:
    exercise_angina = st.selectbox("Exercise-Induced Angina",
        sorted(df["ExerciseAngina"].dropna().unique().tolist())
    )
    oldpeak = st.number_input("Oldpeak",min_value=-5.0,max_value=10.0,value=0.0,step=0.1)

    st_slope = st.selectbox("ST Slope",sorted(df["ST_Slope"].dropna().unique().tolist())
    )
st.divider()



if st.button("🔍 Predict Heart Disease", use_container_width=True):

    input_data = pd.DataFrame([{
        "Age": age,
        "Sex": sex,
        "ChestPainType": chest_pain,
        "RestingBP": resting_bp,
        "Cholesterol": cholesterol,
        "FastingBS": fasting_bs,
        "RestingECG": resting_ecg,
        "MaxHR": max_hr,
        "ExerciseAngina": exercise_angina,
        "Oldpeak": oldpeak,
        "ST_Slope": st_slope
    }])

    try:

        prediction = model.predict(input_data)[0]
        st.subheader("📊 Prediction Result")
        if prediction == 1:
            st.error("The model predicts a positive heart disease result.")
        else:
            st.success("The model predicts a negative heart disease result.")


        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            classes = list(model.classes_)
            positive_index = classes.index(1)
            probability = probabilities[positive_index]
            st.subheader("Prediction Probability")
            st.progress(float(probability))
            st.write(f"Heart Disease Probability: {probability * 100:.2f}%")

    
    except Exception as e:
        st.error(f"Prediction Error: {e}")
