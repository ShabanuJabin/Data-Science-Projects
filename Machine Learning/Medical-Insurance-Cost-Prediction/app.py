



import streamlit as st
import pickle
import pandas as pd


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Medical Insurance Prediction",
    page_icon="🏥",
    layout="centered"
)


# -----------------------------
# Load Model and Encoders
# -----------------------------

model = pickle.load(open("models/model_med.sav", "rb"))
encoded = pickle.load(open("models/encoder.sav", "rb"))


# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

.main {
    padding-top: 20px;
}

.title {
    text-align: center;
    color: #1f4e79;
    font-size: 36px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #666666;
    font-size: 17px;
    margin-bottom: 30px;
}

.section {
    color: #1f4e79;
    font-size: 22px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 15px;
}

.description {
    color: #666666;
    font-size: 14px;
    margin-bottom: 5px;
}

.result {
    padding: 20px;
    border-radius: 10px;
    background-color: #f1f8ff;
    text-align: center;
    margin-top: 25px;
}

.result-title {
    font-size: 18px;
    color: #555555;
}

.result-value {
    font-size: 32px;
    font-weight: bold;
    color: #1f4e79;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# Header
# -----------------------------

st.image(
    "med_banner.jpg",
    use_container_width=True
)

st.markdown(
    '<div class="title">🏥 Medical Insurance Cost Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Enter patient information to estimate the medical insurance claim amount.'
    '</div>',
    unsafe_allow_html=True
)


# -----------------------------
# Patient Information
# -----------------------------

st.markdown(
    '<div class="section">👤 Patient Information</div>',
    unsafe_allow_html=True
)


col1, col2 = st.columns(2)


# -----------------------------
# Left Column
# -----------------------------

with col1:



    age = st.number_input(
        "Age of the patient",
        min_value=0,
        max_value=120,
        value=None,
        placeholder="Example: 35"
    )




    gender = st.selectbox(
        "Select the gender of the patient.",
        encoded[0].classes_,
        index=None,
        placeholder="Select gender"
    )




    bmi = st.number_input(
        "Enter the patient\'s Body Mass Index.",
        min_value=0.0,
        max_value=100.0,
        value=None,
        placeholder="Example: 24.5"
    )




    bloodpressure = st.number_input(
        "Enter the patient\'s blood pressure value.",
        min_value=0.0,
        max_value=300.0,
        value=None,
        placeholder="Example: 120"
    )


# -----------------------------
# Right Column
# -----------------------------

with col2:



    diabetic = st.selectbox(
        "Select whether the patient has diabetes.",
        encoded[1].classes_,
        index=None,
        placeholder="Select status"
    )




    children = st.number_input(
        "Enter the number of dependent children.",
        min_value=0,
        max_value=20,
        value=None,
        placeholder="Example: 2"
    )



    smoker = st.selectbox(
        "Select the patient\'s smoking status.",
        encoded[2].classes_,
        index=None,
        placeholder="Select status"
    )




    region = st.selectbox(
        "Select the patient\'s residential region.",
        encoded[3].classes_,
        index=None,
        placeholder="Select region"
    )


# -----------------------------
# Prediction Button
# -----------------------------

st.write("")

predict = st.button(
    "🔮 Predict Insurance Claim Amount",
    type="primary",
    use_container_width=True
)


# -----------------------------
# Prediction
# -----------------------------

if predict:

    if (
        age is None
        or gender is None
        or bmi is None
        or bloodpressure is None
        or diabetic is None
        or children is None
        or smoker is None
        or region is None
    ):

        st.warning(
            "Please enter all patient details before making a prediction."
        )

    else:

        gender_encoded = encoded[0].transform([gender])[0]
        diabetic_encoded = encoded[1].transform([diabetic])[0]
        smoker_encoded = encoded[2].transform([smoker])[0]
        region_encoded = encoded[3].transform([region])[0]


        input_data = pd.DataFrame(
            [[
                age,
                gender_encoded,
                bmi,
                bloodpressure,
                diabetic_encoded,
                children,
                smoker_encoded,
                region_encoded
            ]],
            columns=[
                "age",
                "gender",
                "bmi",
                "bloodpressure",
                "diabetic",
                "children",
                "smoker",
                "region"
            ]
        )


        prediction = model.predict(input_data)

        amount = prediction[0]


        # -----------------------------
        # Prediction Result
        # -----------------------------



        st.metric(
            label="Insurance Claim Amount",
            value=f"₹ {amount:,.2f}"
        )


        # -----------------------------
        # Cost Category
        # -----------------------------

        if amount < 5000:

            st.success("🟢 Low Insurance Cost")

        elif amount < 15000:

            st.warning("🟡 Medium Insurance Cost")

        else:

            st.error("🔴 High Insurance Cost")



