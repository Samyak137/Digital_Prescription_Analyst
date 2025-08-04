# visualizations.py
import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_drugs(df):
    top_drugs = df['drug_name'].value_counts().head(10)
    fig, ax = plt.subplots()
    top_drugs.plot(kind='bar', color='purple', ax=ax)
    ax.set_title("Top 10 Most Prescribed Drugs")
    return fig

def plot_city_distribution(df):
    fig, ax = plt.subplots()
    df['patient_city'].value_counts().head(10).plot(kind='pie', autopct='%1.1f%%', ax=ax)
    ax.set_ylabel('')
    ax.set_title("Patient City Distribution")
    return fig

def plot_gender_distribution(df):
    fig, ax = plt.subplots()
    df['gender'].value_counts().plot(kind='bar', color=['lightblue', 'pink'], ax=ax)
    ax.set_title("Gender Distribution")
    return fig
