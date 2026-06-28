import streamlit as st
import pandas as pd
import joblib

# ---------------- Page Config ---------------- #

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- Load Model ---------------- #

pipe = joblib.load("model1.pkl")

# ---------------- Custom CSS ---------------- #

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.stApp{
background:linear-gradient(135deg,#0f172a,#172554,#111827);
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
}

.title{
font-size:45px;
font-weight:800;
text-align:center;
color:white;
margin-bottom:5px;
}

.subtitle{
font-size:18px;
text-align:center;
color:#cbd5e1;
margin-bottom:35px;
}

.card{

background:rgba(255,255,255,0.08);

backdrop-filter:blur(15px);

padding:25px;

border-radius:18px;

border:1px solid rgba(255,255,255,.12);

box-shadow:0px 10px 25px rgba(0,0,0,.35);

}

.result-card{

background:linear-gradient(135deg,#2563EB,#7C3AED);

padding:35px;

border-radius:20px;

text-align:center;

box-shadow:0px 12px 30px rgba(0,0,0,.45);

}

.price{

font-size:52px;

font-weight:bold;

color:white;

}

.result-text{

font-size:20px;

color:white;

}

.small{

color:#E2E8F0;

font-size:16px;

}

.stButton>button{

width:100%;

height:55px;

border-radius:12px;

border:none;

background:linear-gradient(90deg,#2563EB,#7C3AED);

color:white;

font-size:18px;

font-weight:bold;

transition:0.3s;

}

.stButton>button:hover{

transform:scale(1.02);

}

div[data-baseweb="select"]{

color:black;

}

label{

font-weight:bold !important;

}

</style>
""", unsafe_allow_html=True)

# ---------------- Title ---------------- #

st.markdown(
"""
<div class='title'>
🏠 California House Price Prediction
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class='subtitle'>
Estimate House Prices using Machine Learning
</div>
""",
unsafe_allow_html=True
)

# ---------------- Main Layout ---------------- #

left, right = st.columns([1.25,1], gap="large")
# ---------------- LEFT PANEL ---------------- #

with left:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown("## 📍 Property Details")

    col1, col2 = st.columns(2)

    with col1:
        longitude = st.number_input(
            "Longitude",
            value=-122.25,
            format="%.2f"
        )

    with col2:
        latitude = st.number_input(
            "Latitude",
            value=37.85,
            format="%.2f"
        )

    housing_median_age = st.number_input(
        "🏠 Housing Median Age",
        min_value=1,
        max_value=100,
        value=30
    )

    col3, col4 = st.columns(2)

    with col3:
        total_rooms = st.number_input(
            "🛋 Total Rooms",
            min_value=1,
            value=1500
        )

    with col4:
        total_bedrooms = st.number_input(
            "🛏 Total Bedrooms",
            min_value=1,
            value=300
        )

    col5, col6 = st.columns(2)

    with col5:
        population = st.number_input(
            "👨 Population",
            min_value=1,
            value=1000
        )

    with col6:
        households = st.number_input(
            "🏡 Households",
            min_value=1,
            value=400
        )

    median_income = st.number_input(
        "💰 Median Income",
        min_value=0,
        value=56431
    )

    ocean_proximity = st.selectbox(
        "🌊 Ocean Proximity",
        (
            "<1H OCEAN",
            "INLAND",
            "NEAR BAY",
            "NEAR OCEAN",
            "ISLAND"
        )
    )

    st.markdown("<br>", unsafe_allow_html=True)

    predict = st.button(
        "🔮 Predict House Price",
        use_container_width=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- RIGHT PANEL ---------------- #

with right:

    st.markdown("<div class='result-card'>", unsafe_allow_html=True)

    st.markdown(
        "<h2 style='color:white;'>💰 Estimated House Price</h2>",
        unsafe_allow_html=True
    )

    if predict:

        input_data = pd.DataFrame(
            [[
                longitude,
                latitude,
                housing_median_age,
                total_rooms,
                total_bedrooms,
                population,
                households,
                median_income,
                ocean_proximity
            ]],
            columns=[
                'longitude',
                'latitude',
                'housing_median_age',
                'total_rooms',
                'total_bedrooms',
                'population',
                'households',
                'median_income',
                'ocean_proximity'
            ]
        )

        with st.spinner("Predicting house price..."):

            prediction = pipe.predict(input_data)

        price = int(round(prediction[0]))

        st.markdown(
            f"<div class='price'>₹ {price:,}</div>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.success("Prediction Generated Successfully!")

        st.markdown(
            """
            <div class='small'>
            🏠 California Housing Dataset
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown("<br><br>", unsafe_allow_html=True)

        st.markdown(
            "<div class='price'>₹ --</div>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.info("Fill all property details and click **Predict House Price**.")

    st.markdown("</div>", unsafe_allow_html=True)


# ---------------- Footer ---------------- #

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown(
    """
    <hr style="border:1px solid #334155">

    <center>

    <span style="color:#CBD5E1;font-size:16px;">
    🏠 House Price Prediction using Machine Learning
    </span>

    <br>

    <span style="color:#94A3B8;font-size:14px;">
    Developed by <b>Vedant Kalkutgi</b>
    </span>

    </center>
    """,
    unsafe_allow_html=True
)
