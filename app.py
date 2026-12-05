import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Vehicle Ads Dashboard", layout="wide")

# Load and prepare data
car_data = pd.read_csv("vehicles_us.csv")
car_data["manufacturer"] = car_data["model"].str.split().str[0]

st.header("Data viewer")
include_small = st.checkbox("Include manufacturers with less than 1000 ads", value=True)

manufacturer_counts = car_data["manufacturer"].value_counts()
popular_manufacturers = manufacturer_counts[manufacturer_counts >= 1000].index

if include_small:
    filtered_data = car_data
else:
    filtered_data = car_data[car_data["manufacturer"].isin(popular_manufacturers)]

st.dataframe(filtered_data, use_container_width=True)

st.header("Vehicle types by manufacturer")
fig_types = px.histogram(
    filtered_data,
    x="manufacturer",
    color="type",
    title="",
)
st.plotly_chart(fig_types, use_container_width=True)

st.header("Histogram of `condition` vs `model_year`")
fig_condition = px.histogram(
    filtered_data,
    x="model_year",
    color="condition",
    title="",
)
st.plotly_chart(fig_condition, use_container_width=True)

st.header("Compare price distribution between manufacturers")
manufacturers = sorted(car_data["manufacturer"].dropna().unique())
default_1 = manufacturers.index("chevrolet") if "chevrolet" in manufacturers else 0
default_2 = manufacturers.index("bmw") if "bmw" in manufacturers else min(1, len(manufacturers) - 1)

manufacturer_1 = st.selectbox("Select manufacturer 1", manufacturers, index=default_1)
manufacturer_2 = st.selectbox("Select manufacturer 2", manufacturers, index=default_2)
normalize = st.checkbox("Normalize histogram")

compare_data = car_data[
    car_data["manufacturer"].isin([manufacturer_1, manufacturer_2])
]

fig_compare = px.histogram(
    compare_data,
    x="price",
    color="manufacturer",
    nbins=40,
    histnorm="percent" if normalize else None,
    barmode="overlay",
    opacity=0.7,
    title="",
)
st.plotly_chart(fig_compare, use_container_width=True)

# Rubric requirement: at least one scatter plot + interactive control
st.header("Price vs odometer")
build_scatter = st.checkbox("Build price vs odometer scatter plot")
if build_scatter:
    st.write("Creating a scatter plot for price vs odometer")
    fig_scatter = px.scatter(
        filtered_data,
        x="odometer",
        y="price",
        color="condition",
        opacity=0.5,
        title="Price vs Odometer by Condition",
        labels={"odometer": "Odometer (miles)", "price": "Price (USD)"},
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
