import streamlit as st
import pandas as pd
import glob

st.title("Smart Healthcare & Risk Factor Analysis")

file = glob.glob("*.csv")[0]
df = pd.read_csv(file)

st.subheader("Dataset Preview")
st.dataframe(df.head())

col1, col2, col3 = st.columns(3)
col1.metric("Total Patients", len(df))
col2.metric("Diabetes Patients", int(df["Diabetes"].sum()))
col3.metric("Heart Disease Patients", int(df["HeartDisease"].sum()))

st.subheader("Heart Disease by BMI Category")
st.bar_chart(df.groupby("BMI_Category")["HeartDisease"].mean() * 100)

st.subheader("Patients by Age Group")
st.bar_chart(df["AgeGroup"].value_counts())
