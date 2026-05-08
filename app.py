import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Shipping Route Efficiency Dashboard",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("Factory-to-Customer Shipping Route Efficiency Analysis")
st.markdown("### Nassau Candy Distributor Dashboard")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("cleaned_nassau_shipping_data.csv")

# ---------------- DATA PREVIEW ----------------
st.subheader("Dataset Preview")

st.dataframe(df.head())

# ---------------- BASIC INFO ----------------
st.subheader("Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders", len(df))

with col2:
    st.metric("Total States", df['State/Province'].nunique())

with col3:
    st.metric("Ship Modes", df['Ship Mode'].nunique())





# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.header("Filters")

# State Filter
states = st.sidebar.multiselect(
    "Select State",
    options=df['State/Province'].unique(),
    default=df['State/Province'].unique()
)

# Ship Mode Filter
ship_mode = st.sidebar.multiselect(
    "Select Ship Mode",
    options=df['Ship Mode'].unique(),
    default=df['Ship Mode'].unique()
)

# Apply Filters
filtered_df = df[
    (df['State/Province'].isin(states)) &
    (df['Ship Mode'].isin(ship_mode))
]


st.subheader("Top Performing States")

top_states = (
    filtered_df['State/Province']
    .value_counts()
    .reset_index()
)

top_states.columns = ['State', 'Orders']

fig = px.bar(
    top_states.head(10),
    x='State',
    y='Orders',
    title='Top 10 States by Orders'
)

st.plotly_chart(fig, use_container_width=True)

#Ship Mode Comparison

st.subheader("Ship Mode Comparison")

ship_counts = filtered_df['Ship Mode'].value_counts()

fig2 = px.pie(
    names=ship_counts.index,
    values=ship_counts.values,
    title='Shipping Method Distribution'
)

st.plotly_chart(fig2, use_container_width=True)


#Lead Time Calculation
# Convert Dates
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Lead Time
df['Lead Time'] = (df['Ship Date'] - df['Order Date']).dt.days

#Lead Time Visualization
st.subheader("Average Lead Time")

avg_lead = df.groupby('Ship Mode')['Lead Time'].mean().reset_index()

fig3 = px.bar(
    avg_lead,
    x='Ship Mode',
    y='Lead Time',
    title='Average Lead Time by Shipping Method'
)

st.plotly_chart(fig3, use_container_width=True)

#Geographic Shipping Map
st.subheader("Shipping Distribution Map")

map_fig = px.scatter_geo(
    filtered_df,
    locations="State/Province",
    locationmode="USA-states",
    scope="usa",
    hover_name="City"
)

st.plotly_chart(map_fig, use_container_width=True)


#Add Threshold Slider
lead_threshold = st.sidebar.slider(
    "Lead Time Threshold",
    min_value=0,
    max_value=30,
    value=10
)

slow_shipments = df[df['Lead Time'] > lead_threshold]

st.write("Slow Shipments")

st.dataframe(slow_shipments.head(20))

#Beautify Dashboard
st.set_page_config(
    page_title="Shipping Dashboard",
    page_icon="🚚",
    layout="wide"
)

st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3774/3774299.png")