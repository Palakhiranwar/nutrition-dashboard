import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Nutrition Analytics Dashboard",
    page_icon="🥗",
    layout="wide"
)

st.title("🥗 Personal Nutrition Analytics Dashboard")
st.markdown("Explore daily calorie intake, meal patterns, and nutrition insights interactively.")

# -------------------------------
# Load Dataset
# -------------------------------
try:
    df = pd.read_csv("data/nutrition_data.csv")
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")

# Meal type filter
meal_filter = st.sidebar.multiselect(
    "Select Meal Type",
    options=df["Meal_Type"].unique(),
    default=df["Meal_Type"].unique()
)
df = df[df["Meal_Type"].isin(meal_filter)]

# Date range filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["Date"].min(), df["Date"].max()]
)
df = df[(df["Date"] >= pd.to_datetime(date_range[0])) &
        (df["Date"] <= pd.to_datetime(date_range[1]))]

# -------------------------------
# Key Metrics (KPI Cards)
# -------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Calories", int(df["Calories"].sum()))
col2.metric("Average Protein (g)", round(df["Protein_g"].mean(), 1))
col3.metric("Highest Calorie Meal", df.loc[df['Calories'].idxmax(), 'Meal_Type'])
col4.metric("Top Food Item", df['Food_Item'].mode()[0])

st.divider()

# -------------------------------
# Data Calculations
# -------------------------------
daily_calories = df.groupby("Date")["Calories"].sum().reset_index()
avg_by_meal = df.groupby("Meal_Type")[["Calories", "Protein_g", "Iron-mg"]].mean().reset_index()
top_foods = df.groupby("Food_Item")["Calories"].mean().sort_values(ascending=False).head(10).reset_index()

# -------------------------------
# Interactive Dashboard Charts
# -------------------------------

# 1️⃣ Daily Total Calories
st.subheader("📈 Daily Total Calories")
fig1 = px.line(
    daily_calories,
    x="Date",
    y="Calories",
    markers=True,
    title="Daily Total Calories",
    labels={"Calories": "Calories", "Date": "Date"}
)
st.plotly_chart(fig1, use_container_width=True)

# 2️⃣ Average Calories per Meal Type
st.subheader("🍽️ Average Calories per Meal Type")
fig2 = px.bar(
    avg_by_meal,
    x="Meal_Type",
    y="Calories",
    color="Meal_Type",
    title="Average Calories per Meal Type",
    labels={"Calories": "Avg Calories", "Meal_Type": "Meal Type"}
)
st.plotly_chart(fig2, use_container_width=True)

# 3️⃣ Top 10 High-Calorie Foods
st.subheader("🔥 Top 10 High-Calorie Foods")
fig3 = px.bar(
    top_foods,
    x="Calories",
    y="Food_Item",
    orientation="h",
    color="Calories",
    title="Top 10 High-Calorie Foods",
    labels={"Calories": "Avg Calories", "Food_Item": "Food Item"}
)
fig3.update_layout(yaxis={'categoryorder':'total ascending'})
st.plotly_chart(fig3, use_container_width=True)

# 4️⃣ Protein vs Calories
st.subheader("🥩 Protein vs Calories")
fig4 = px.scatter(
    df,
    x="Calories",
    y="Protein_g",
    color="Meal_Type",
    size="Calories",
    hover_data=["Food_Item", "Date"],
    title="Protein vs Calories by Meal Type",
    labels={"Calories": "Calories", "Protein_g": "Protein (g)"}
)
st.plotly_chart(fig4, use_container_width=True)