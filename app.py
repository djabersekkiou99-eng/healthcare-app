import streamlit as st
import pandas as pd

df = pd.read_csv("healthcare_practice_dataset_copy_1.csv")
st.title("Healthcare Dashboard djaber")
st.dataframe(df)