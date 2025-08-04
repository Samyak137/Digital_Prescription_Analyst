import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set general config
sns.set(style="whitegrid")

# Define file paths
file_paths = {
    "patients": "data/patients.csv",
    "doctors": "data/doctors.csv",
    "drugs": "data/drugs.csv",
    "prescriptions": "data/prescriptions.csv"
}

# Store cleaned data for saving
cleaned_data = {}

for name, path in file_paths.items():
    print(f"\nLoading {name} data...")
    df = pd.read_csv(path)

    # Normalize column names (lowercase and no extra spaces)
    df.columns = df.columns.str.strip().str.lower()

    # Show missing values
    print(f"Missing values in {name}:\n", df.isnull().sum())

    # Drop duplicate rows
    df.drop_duplicates(inplace=True)

    # Drop rows with any null values
    df.dropna(inplace=True)

    # Special cleaning based on file
    if name == "patients":
        if 'age' in df.columns:
            df['age'] = df['age'].apply(lambda x: abs(x))
            df = df[(df['age'] > 0) & (df['age'] < 120)]

        if 'name' in df.columns:
            df['name'] = df['name'].str.strip()

        if 'city' in df.columns:
            df['city'] = df['city'].str.strip()

        # EDA: Age distribution
        if 'age' in df.columns:
            plt.figure(figsize=(8, 5))
            sns.histplot(df['age'], bins=20, kde=True)
            plt.title("Age Distribution of Patients")
            plt.xlabel("Age")
            plt.ylabel("Count")
            plt.tight_layout()
            plt.show()

        # EDA: Gender distribution
        if 'gender' in df.columns:
            plt.figure(figsize=(6, 4))
            sns.countplot(x='gender', data=df)
            plt.title("Gender Distribution of Patients")
            plt.xlabel("Gender")
            plt.ylabel("Count")
            plt.tight_layout()
            plt.show()

    elif name == "doctors":
        if 'name' in df.columns:
            df['name'] = df['name'].str.strip()

        if 'specialization' in df.columns:
            df['specialization'] = df['specialization'].str.strip()

    elif name == "drugs":
        if 'name' in df.columns:
            df['name'] = df['name'].str.strip()

        if 'type' in df.columns:
            df['type'] = df['type'].str.strip()

    elif name == "prescriptions":
        # Optional: clean dosage or check data ranges
        if 'dosage_mg' in df.columns:
            df = df[df['dosage_mg'] > 0]

    # Save cleaned DataFrame for later
    cleaned_data[name] = df

    # Save to new cleaned CSV
    cleaned_path = f"data/{name}_cleaned.csv"
    df.to_csv(cleaned_path, index=False)
    print(f"Cleaned data saved to: {cleaned_path}")

print("\nAll files cleaned and saved.")
