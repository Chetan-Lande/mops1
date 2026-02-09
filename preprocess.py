import pandas as pd

# Load dataset
df = pd.read_csv("university_survey_dataset.csv")

print("Original dataset loaded")
print(df.head())

# --- Processing step 1: handle missing values ---
df = df.dropna()

# --- Processing step 2: create new column ---
df["total_rating"] = (
    df["campus_facilities_rating"] +
    df["teaching_quality_rating"]
)

# --- Processing step 3: convert Yes/No to numeric ---
df["scholarship"] = df["scholarship"].map({"Yes": 1, "No": 0})
df["online_classes"] = df["online_classes"].map({"Yes": 1, "No": 0})

# --- Processing step 4: basic statistics ---
summary = df.describe()

print("\nSummary statistics:")
print(summary)

# Save processed dataset
df.to_csv("dataset_processed.csv", index=False)

print("\nProcessed dataset saved as dataset_processed.csv")
