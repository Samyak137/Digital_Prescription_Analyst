import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from db_utils import fetch_all_prescriptions

st.set_page_config(layout="wide", page_title="Digital Prescription Analyst")

st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(to right, #1f1c2c, #928dab);
            color: #f0f0f0;
        }
        h1, h2, h3 {
            color: #ffdd57;
        }
        .css-1d391kg {
            color: #ffffff;
        }
        .st-caption {
            # color: #ffcc00;
            text-align: center;
            font-weight: bold;
            font-size: 18px;
            font-family: 'Segoe UI', sans-serif;
            margin-top: 20px;
        }
    </style>
""", unsafe_allow_html=True)

st.title("📊 Digital Prescription Analyst Dashboard")

full_df = fetch_all_prescriptions()
df = full_df.iloc[[0, 2, 4, 5, 7, 10, 13, 15, 18, 20, 22, 24, 26, 28, 30, 33, 35, 37, 39, 42, 45, 48, 51, 54, 57]]

st.sidebar.header("🔍 Filter Data")
doctor_list = sorted(df['doctor_name'].unique())
city_list = sorted(df['patient_city'].unique())

doctor_filter = st.sidebar.selectbox("Select Doctor", ["All"] + doctor_list)
city_filter = st.sidebar.selectbox("Select Patient City", ["All"] + city_list)

filtered_df = df.copy()
if doctor_filter != "All":
    filtered_df = filtered_df[filtered_df["doctor_name"] == doctor_filter]
if city_filter != "All":
    filtered_df = filtered_df[filtered_df["patient_city"] == city_filter]

st.subheader("📄 Top 20 Prescription Records")
if filtered_df.empty:
    st.warning("No records found for selected filters.")
else:
    top_20 = filtered_df.head(20)
    st.dataframe(top_20, use_container_width=True)

if not filtered_df.empty:
    st.subheader("💊 Top 10 Most Prescribed Drugs")
    top_drugs = filtered_df["drug_name"].value_counts().head(10)
    fig1, ax1 = plt.subplots()
    sns.barplot(x=top_drugs.values, y=top_drugs.index, palette="magma", ax=ax1)
    ax1.set_xlabel("No. of Prescriptions")
    ax1.set_ylabel("Drug")
    st.pyplot(fig1)

    st.subheader("👶 Patient Age Distribution")
    fig2, ax2 = plt.subplots()
    sns.histplot(filtered_df["age"], bins=8, kde=True, color="#4dd0e1", ax=ax2)
    ax2.set_xlabel("Age")
    ax2.set_ylabel("Count")
    st.pyplot(fig2)

    st.subheader("🚻 Gender Ratio")
    gender_count = filtered_df["gender"].value_counts()
    fig3, ax3 = plt.subplots()
    ax3.pie(gender_count, labels=gender_count.index, autopct='%1.1f%%', startangle=90,
            colors=['#ff9999', '#66b3ff'])
    ax3.axis('equal')
    st.pyplot(fig3)

    st.subheader("🩺 Top 5 Doctors by Prescription Count")
    doc_count = filtered_df["doctor_name"].value_counts().head(5)
    fig4, ax4 = plt.subplots(figsize=(8, 4))
    sns.barplot(x=doc_count.values, y=doc_count.index, ax=ax4, palette="coolwarm")
    ax4.set_xlabel("No. of Prescriptions")
    ax4.set_ylabel("Doctor")
    for container in ax4.containers:
        ax4.bar_label(container)
    st.pyplot(fig4)

st.markdown("---")
st.markdown('<div class="st-caption">🚀 Built By Samyak || © 2025</div>', unsafe_allow_html=True)
