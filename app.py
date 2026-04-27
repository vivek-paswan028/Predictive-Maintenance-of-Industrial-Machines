import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load("binary_failure_model.pkl")

# Title
st.title("Predictive Maintenance - Machine Failure Prediction")

# Input features
st.header("Input Parameters")

# Type selection
type_option = st.selectbox("Machine Type", ["L", "M", "H"])
type_mapping = {"L": 0, "M": 1, "H": 2}
machine_type = type_mapping[type_option]

# Numerical inputs
air_temp = st.number_input("Air Temperature [K]", min_value=0.0, value=298.8)
process_temp = st.number_input("Process Temperature [K]", min_value=0.0, value=309.1)
rotational_speed = st.number_input("Rotational Speed [rpm]", min_value=0, value=1512)
torque = st.number_input("Torque [Nm]", min_value=0.0, value=40.7)
tool_wear = st.number_input("Tool Wear [min]", min_value=0, value=156)

# Predict button
if st.button("Predict Failure"):
    # Prepare input array
    input_data = np.array([[machine_type, air_temp, process_temp, rotational_speed, torque, tool_wear]])

    # Make prediction
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # Display result
    st.header("Prediction Result")
    if prediction == 0:
        st.success("No Failure Predicted")
    else:
        st.error("Failure Predicted")

    st.write(f"Failure Probability: {probability:.4f}")

    # Additional info
    st.write("Probability > 0.5 indicates failure risk")