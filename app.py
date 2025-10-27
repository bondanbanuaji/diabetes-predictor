import streamlit as st
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

# =========================================================
# LOAD MODEL
# =========================================================
with open('cat_diabetes_mod.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

# =========================================================
# FULL LIGHT MODE (PURE WHITE + BLACK TEXT)
# =========================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap');

    html, body, [class*="css"], .stApp {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-family: 'Poppins', sans-serif;
    }

    .block-container {
        background-color: #ffffff !important;
        color: #000000 !important;
        padding-top: 1rem;
        padding-bottom: 3rem;
    }

    header, .stSidebar, .css-1d391kg, .st-emotion-cache-1y4p8pa, .st-emotion-cache-18ni7ap, section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
        color: #000000 !important;
        border-right: 1px solid #e5e5e5 !important;
    }

    h1, h2, h3, h4, h5, h6, p, div, span, label {
        color: #000000 !important;
    }

    /* Buttons */
    .stButton>button {
        background-color: white !important;
        color: black !important;
        border: 1.5px solid #ccc !important;
        border-radius: 25px !important;
        padding: 0.6rem 1.8rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out !important;
    }

    .stButton>button:hover {
        background-color: #f2f2f2 !important;
        color: black !important;
        border: 1.5px solid #999 !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    /* Select boxes & inputs */
    .stSelectbox>div>div, .stTextInput>div>div>input {
        background-color: white !important;
        color: black !important;
        border-radius: 8px !important;
        border: 1px solid #ccc !important;
    }

    /* Info & expander boxes */
    .stAlert, .stExpander, .stInfo {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #e5e5e5 !important;
    }

    /* Plot backgrounds */
    .js-plotly-plot, .plotly {
        background-color: #ffffff !important;
        color: #000000 !important;
    }

    /* Tabs */
    div[data-baseweb="tab-list"] {
        background-color: #ffffff !important;
        border-bottom: 1px solid #e0e0e0 !important;
    }

    button[data-baseweb="tab"] {
        color: #000000 !important;
        background-color: #f8f9fa !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        border-bottom: 3px solid #4b6cb7 !important;
        font-weight: 600 !important;
    }

    /* Hide Streamlit default dark accent */
    [data-testid="stToolbar"] {
        display: none !important;
    }

</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================
st.markdown("""
<div style="text-align:center; padding:1.5rem; border-bottom:1px solid #e5e5e5;">
    <h1 style="margin-bottom:0;">🩺 Diabetes Prediction</h1>
    <p style="font-size:1.1rem;">Predict your diabetes risk using machine learning</p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# TAB LAYOUT
# =========================================================
tab1, tab2 = st.tabs(["📊 Prediction", "📈 Analytics"])

with tab1:
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("Enter Your Health Information")

        age = st.selectbox("Age Group 🧓", ["<30", "30-40", "40-50", "50-60", "60+"])
        bmi = st.selectbox("Body Mass Index (BMI) 📏", ["<18.5", "18.5-24.9", "25-29.9", "≥30"])
        blood_sugar = st.selectbox("Blood Sugar Level 🩸", ["<100", "100-125", "125-150", ">150"])

    with col2:
        family_history = st.selectbox("Family History 👨‍👩‍👧‍👦", ["No", "Yes"])
        diet = st.selectbox("Diet Quality 🥗", ["Poor", "Moderate", "Good"])
        predict_btn = st.button("🔍 Predict Diabetes Risk")

# =========================================================
# DATA ENCODING
# =========================================================
age_map = {"<30": 0, "30-40": 1, "40-50": 2, "50-60": 3, "60+": 4}
bmi_map = {"<18.5": 0, "18.5-24.9": 1, "25-29.9": 2, "≥30": 3}
blood_sugar_map = {"<100": 0, "100-125": 1, "125-150": 2, ">150": 3}
family_history_map = {"No": 0, "Yes": 1}
diet_map = {"Poor": 0, "Moderate": 1, "Good": 2}

input_data = pd.DataFrame([{
    'Age': age_map[age],
    'BMI': bmi_map[bmi],
    'Blood_Sugar_Level': blood_sugar_map[blood_sugar],
    'Family_History': family_history_map[family_history],
    'Diet': diet_map[diet]
}])

# =========================================================
# PREDICTION
# =========================================================
if predict_btn:
    with st.spinner('Analyzing your health data...'):
        import time
        time.sleep(1)
        prediction = model.predict(input_data)
        prediction_prob = model.predict_proba(input_data)

    result = "Diabetes Risk: High" if prediction[0] == 1 else "Diabetes Risk: Low"
    color = "#ff6b6b" if prediction[0] == 1 else "#51cf66"

    st.markdown(f"""
    <div style="background:#fff; border:2px solid {color}; border-radius:15px; padding:1.5rem; text-align:center;">
        <h2 style="color:{color};">{result}</h2>
        <p><b>Confidence:</b> {prediction_prob[0][prediction[0]]*100:.1f}%</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Prediction Probability")
    fig = go.Figure(data=[go.Pie(
        labels=['No Diabetes', 'Diabetes'],
        values=prediction_prob[0],
        hole=0.4,
        marker_colors=['#51cf66', '#ff6b6b']
    )])
    fig.update_layout(title="Risk Distribution", height=400, paper_bgcolor='white', plot_bgcolor='white')
    st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Probability Breakdown")
        col1, col2 = st.columns(2)
        col1.metric("No Diabetes", f"{prediction_prob[0][0]*100:.1f} %")
        col2.metric("Diabetes", f"{prediction_prob[0][1]*100:.1f} %")
else:
    st.info("👆 Enter your details and click predict to begin.")