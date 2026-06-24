# ============================================
# CUSTOMER CHURN ANALYSIS
# Module 1 - Data Cleaning
# ============================================

# Import Libraries
import pandas as pd

# --------------------------------------------
# Step 1 : Load Dataset
# --------------------------------------------

df = pd.read_csv("data/customer_churn.csv")

print("Dataset Loaded Successfully!\n")

# --------------------------------------------
# Step 2 : Display First 5 Rows
# --------------------------------------------

print("First 5 Rows:\n")
print(df.head())

# --------------------------------------------
# Step 3 : Dataset Shape
# --------------------------------------------

print("\nShape of Dataset:")
print(df.shape)

# --------------------------------------------
# Step 4 : Column Names
# --------------------------------------------

print("\nColumns:\n")
print(df.columns)

# --------------------------------------------
# Step 5 : Dataset Information
# --------------------------------------------

print("\nDataset Information:\n")
print(df.info())

# --------------------------------------------
# Step 6 : Statistical Summary
# --------------------------------------------

print("\nStatistical Summary:\n")
print(df.describe())

# --------------------------------------------
# Step 7 : Missing Values
# --------------------------------------------

print("\nMissing Values:\n")
print(df.isnull().sum())

# --------------------------------------------
# Step 8 : Duplicate Rows
# --------------------------------------------

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# --------------------------------------------
# Step 9 : Check Unique Values
# --------------------------------------------

print("\nGender:")
print(df["gender"].unique())

print("\nPartner:")
print(df["Partner"].unique())

print("\nDependents:")
print(df["Dependents"].unique())

print("\nInternet Service:")
print(df["InternetService"].unique())

print("\nContract:")
print(df["Contract"].unique())

print("\nPayment Method:")
print(df["PaymentMethod"].unique())

print("\nChurn:")
print(df["Churn"].unique())

# --------------------------------------------
# Step 10 : Convert TotalCharges to Numeric
# --------------------------------------------

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# --------------------------------------------
# Step 11 : Check Missing Again
# --------------------------------------------

print("\nMissing Values After Conversion:\n")
print(df.isnull().sum())

# --------------------------------------------
# Step 12 : Remove Missing Rows
# --------------------------------------------

df = df.dropna()

# --------------------------------------------
# Step 13 : Final Shape
# --------------------------------------------

print("\nShape After Cleaning:")
print(df.shape)

# --------------------------------------------
# Step 14 : Save Clean Dataset
# --------------------------------------------

df.to_csv(
    "data/clean_customer_churn.csv",
    index=False
)

print("\nClean Dataset Saved Successfully!")

print("\n==============================")
print(" DATA CLEANING SUMMARY ")
print("==============================")

print(f"Original Rows : 7043")
print(f"Cleaned Rows  : {df.shape[0]}")
print(f"Removed Rows  : {7043-df.shape[0]}")
print(f"Columns       : {df.shape[1]}")

print("\nData Types\n")
print(df.dtypes)

print("\nDataset Ready for SQL Analysis.")