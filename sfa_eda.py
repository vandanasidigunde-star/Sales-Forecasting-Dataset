"""
Exploratory Data Analysis (EDA) for SFA.xlsx sales dataset
Columns: Order Date, Ship Date, Category, Sub-Category, Region, State,
         Segment, Quantity, Discount, Profit, Sales
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------
df = pd.read_excel("SFA.xlsx")
pdf = PdfPages("EDA_Report.pdf")
# Parse dates
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

# Derived column: shipping delay in days
df["Ship Delay (days)"] = (df["Ship Date"] - df["Order Date"]).dt.days

# Extract useful date parts
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Month Name"] = df["Order Date"].dt.month_name()

# ---------------------------------------------------------
# 2. BASIC OVERVIEW
# ---------------------------------------------------------
print("Shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nFirst 5 rows:\n", df.head())
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nSummary statistics (numeric):\n", df.describe())
print("\nSummary statistics (categorical):\n",
      df.describe(include="object"))

# ---------------------------------------------------------
# 3. UNIVARIATE ANALYSIS
# ---------------------------------------------------------
categorical_cols = ["Category", "Sub-Category", "Region", "State", "Segment"]
for col in categorical_cols:
    print(f"\nValue counts for {col}:\n", df[col].value_counts())

numeric_cols = ["Quantity", "Discount", "Profit", "Sales", "Ship Delay (days)"]
df[numeric_cols].hist(figsize=(12, 8), bins=20)
plt.tight_layout()
pdf.savefig()

plt.close()

# ---------------------------------------------------------
# 4. SALES & PROFIT BY CATEGORY / SUB-CATEGORY
# ---------------------------------------------------------
cat_summary = df.groupby("Category")[["Sales", "Profit", "Quantity"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by Category:\n", cat_summary)

subcat_summary = df.groupby("Sub-Category")[["Sales", "Profit", "Quantity"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by Sub-Category:\n", subcat_summary)

plt.figure(figsize=(8, 5))
sns.barplot(x=cat_summary.index, y=cat_summary["Sales"])
plt.title("Total Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
pdf.savefig()
plt.close()

plt.figure(figsize=(10, 5))
sns.barplot(x=subcat_summary.index, y=subcat_summary["Profit"])
plt.title("Total Profit by Sub-Category")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
pdf.savefig()
plt.close()

# ---------------------------------------------------------
# 5. REGIONAL / STATE ANALYSIS
# ---------------------------------------------------------
region_summary = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by Region:\n", region_summary)

state_summary = df.groupby("State")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by State (Top 10):\n", state_summary.head(10))

plt.figure(figsize=(8, 5))
sns.barplot(x=region_summary.index, y=region_summary["Sales"])
plt.title("Total Sales by Region")
plt.tight_layout()
pdf.savefig()
plt.close()

# ---------------------------------------------------------
# 6. SEGMENT ANALYSIS
# ---------------------------------------------------------
segment_summary = df.groupby("Segment")[["Sales", "Profit", "Quantity"]].sum().sort_values("Sales", ascending=False)
print("\nSales & Profit by Segment:\n", segment_summary)

# ---------------------------------------------------------
# 7. DISCOUNT vs PROFIT RELATIONSHIP
# ---------------------------------------------------------
print("\nCorrelation matrix:\n", df[numeric_cols].corr())

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="Discount", y="Profit", hue="Category")
plt.title("Discount vs Profit by Category")
plt.tight_layout()
pdf.savefig()
plt.close()

plt.figure(figsize=(7, 5))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
pdf.savefig()
plt.close()

# ---------------------------------------------------------
# 8. TIME-BASED TRENDS
# ---------------------------------------------------------
monthly_sales = df.groupby(["Order Year", "Order Month"])["Sales"].sum().reset_index()
monthly_sales["Period"] = monthly_sales["Order Year"].astype(str) + "-" + monthly_sales["Order Month"].astype(str).str.zfill(2)

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales["Period"], monthly_sales["Sales"], marker="o")
plt.xticks(rotation=90)
plt.title("Monthly Sales Trend")
plt.ylabel("Sales")
plt.tight_layout()
pdf.savefig()
plt.close()

# ---------------------------------------------------------
# 9. LOSS-MAKING ORDERS
# ---------------------------------------------------------
loss_orders = df[df["Profit"] < 0]
print(f"\nNumber of loss-making orders: {len(loss_orders)} out of {len(df)}")
print("\nLoss-making orders by Category:\n", loss_orders["Category"].value_counts())
print("\nAverage discount on loss-making orders:", loss_orders["Discount"].mean())
print("Average discount on profitable orders:", df[df["Profit"] >= 0]["Discount"].mean())

# ---------------------------------------------------------
# 10. TOP / BOTTOM PERFORMERS
# ---------------------------------------------------------
print("\nTop 5 highest Sales orders:\n", df.nlargest(5, "Sales")[["Category", "Sub-Category", "Region", "Sales", "Profit"]])
print("\nTop 5 most unprofitable orders:\n", df.nsmallest(5, "Profit")[["Category", "Sub-Category", "Region", "Sales", "Profit"]])

# ---------------------------------------------------------
# 11. EXPORT CLEANED / SUMMARY DATA
# ---------------------------------------------------------
df.to_csv("sfa_cleaned.csv", index=False)
cat_summary.to_csv("summary_by_category.csv")
region_summary.to_csv("summary_by_region.csv")

pdf.close()   # <-- Add this line here

print("\nEDA complete. All charts saved in EDA_Report.pdf.")