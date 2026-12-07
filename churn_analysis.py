import pandas as pd

# Load customer churn dataset
df = pd.read_excel("Telco-Customer-Churn.xlsx", sheet_name="Telco-C")

# Display first 5 rows
print(df.head())

# Check dataset shape
print("Dataset Shape:", df.shape)

import pandas as pd

excel_file = pd.ExcelFile("Telco-Customer-Churn.xlsx")

print(excel_file.sheet_names)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check column names
print("\nColumn Names:")
print(df.columns.tolist())

# Convert TotalCharges into numeric format
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Check missing values again
print("\nMissing Values After Conversion:")
print(df.isnull().sum())

# Fill missing TotalCharges with 0
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Check missing values again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nTotal Missing Values:", df.isnull().sum().sum())


# Save cleaned dataset
df.to_csv("Cleaned_Customer_Churn.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Customer Churn Analysis

total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = (df["Churn"] == "No").sum()

print("\nCustomer Churn Summary:")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)

# Calculate Churn Rate

churn_rate = (churned_customers / total_customers) * 100

print("\nChurn Rate:", round(churn_rate, 2), "%")

# Gender-wise Churn Analysis

gender_churn = df[df["Churn"] == "Yes"].groupby("gender").size()

print("\nGender-wise Churn:")
print(gender_churn)

# Contract-wise Churn Analysis

contract_churn = df[df["Churn"] == "Yes"].groupby("Contract").size()

print("\nContract-wise Churn:")
print(contract_churn)

# Internet Service-wise Churn Analysis

internet_churn = df[df["Churn"] == "Yes"].groupby("InternetService").size()

print("\nInternet Service-wise Churn:")
print(internet_churn)

# Payment Method-wise Churn Analysis

payment_churn = df[df["Churn"] == "Yes"].groupby("PaymentMethod").size()

print("\nPayment Method-wise Churn:")
print(payment_churn)

# Senior Citizen-wise Churn Analysis

senior_churn = df[df["Churn"] == "Yes"].groupby("SeniorCitizen").size()

print("\nSenior Citizen-wise Churn:")
print(senior_churn)

# Create Tenure Groups

def tenure_group(months):
    if months <= 12:
        return "New (0-12 months)"
    elif months <= 36:
        return "Medium (13-36 months)"
    else:
        return "Long-term (37-72 months)"

df["TenureGroup"] = df["tenure"].apply(tenure_group)

# Tenure-wise Churn Analysis

tenure_churn = df[df["Churn"] == "Yes"].groupby("TenureGroup").size()

print("\nTenure-wise Churn:")
print(tenure_churn)

# Save Final Cleaned Dataset

df.to_csv("Final_Customer_Churn_Analysis.csv", index=False)

print("\nFinal dataset saved successfully!")

# Customer Churn Distribution Chart

import matplotlib.pyplot as plt

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(6, 4))
churn_counts.plot(kind="bar")

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()

# Gender-wise Churn Chart

gender_churn.plot(kind="bar", figsize=(6, 4))

plt.title("Gender-wise Customer Churn")
plt.xlabel("Gender")
plt.ylabel("Number of Churned Customers")

plt.tight_layout()
plt.show()

# Contract-wise Churn Chart

contract_churn.plot(kind="bar", figsize=(7, 4))

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Churned Customers")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Internet Service-wise Churn Chart

internet_churn.plot(kind="bar", figsize=(7, 4))

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Churned Customers")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Payment Method-wise Churn Chart

payment_churn.plot(kind="bar", figsize=(8, 4))

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Churned Customers")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()

# Senior Citizen-wise Churn Chart

senior_churn.plot(kind="bar", figsize=(6, 4))

plt.title("Customer Churn by Senior Citizen")
plt.xlabel("Senior Citizen (0 = No, 1 = Yes)")
plt.ylabel("Number of Churned Customers")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Tenure-wise Churn Chart

tenure_churn.plot(kind="bar", figsize=(8, 4))

plt.title("Customer Churn by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Number of Churned Customers")

plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.show()

# Churned vs Retained Customers Chart

customer_status = df["Churn"].value_counts()

customer_status.plot(kind="bar", figsize=(6, 4))

plt.title("Churned vs Retained Customers")
plt.xlabel("Customer Status")
plt.ylabel("Number of Customers")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Contract-wise Churn Rate

contract_churn_rate = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nContract-wise Churn Rate:")
print(contract_churn_rate.round(2))

# Internet Service-wise Churn Rate

internet_churn_rate = df.groupby("InternetService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nInternet Service-wise Churn Rate:")
print(internet_churn_rate.round(2))

# Payment Method-wise Churn Rate

payment_churn_rate = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nPayment Method-wise Churn Rate:")
print(payment_churn_rate.round(2))

# Senior Citizen-wise Churn Rate

senior_churn_rate = df.groupby("SeniorCitizen")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nSenior Citizen-wise Churn Rate:")
print(senior_churn_rate.round(2))

# Tenure-wise Churn Rate

tenure_churn_rate = df.groupby("TenureGroup")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nTenure-wise Churn Rate:")
print(tenure_churn_rate.round(2))

# Average Tenure by Churn Status

avg_tenure = df.groupby("Churn")["tenure"].mean()

print("\nAverage Tenure by Churn Status:")
print(avg_tenure.round(2))

# Average Monthly Charges by Churn Status

avg_charges = df.groupby("Churn")["MonthlyCharges"].mean()

print("\nAverage Monthly Charges:")
print(avg_charges.round(2))

# Average Total Charges by Churn Status

avg_total_charges = df.groupby("Churn")["TotalCharges"].mean()

print("\nAverage Total Charges:")
print(avg_total_charges.round(2))

# Monthly Revenue at Risk

revenue_at_risk = df[df["Churn"] == "Yes"]["MonthlyCharges"].sum()

print("\nMonthly Revenue at Risk:", round(revenue_at_risk, 2))

# Contract-wise Churn Rate Chart

contract_churn_rate.plot(kind="bar", figsize=(7, 4))

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
print(contract_churn_rate)

# Internet Service-wise Churn Rate Chart
print(internet_churn_rate)

internet_churn_rate.plot(kind="bar", figsize=(7, 4))

plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Payment Method-wise Churn Rate Chart
print(payment_churn_rate)

payment_churn_rate.plot(kind="bar", figsize=(8, 4))

plt.title("Churn Rate by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()

# Final Customer Churn Insights

print("\n--- Final Customer Churn Insights ---")

print("Total Customers:", len(df))

print("Churned Customers:", (df["Churn"] == "Yes").sum())

print("Retained Customers:", (df["Churn"] == "No").sum())

print("Overall Churn Rate:", round((df["Churn"] == "Yes").mean() * 100, 2), "%")

print("Monthly Revenue at Risk:", round(df[df["Churn"] == "Yes"]["MonthlyCharges"].sum(), 2))
