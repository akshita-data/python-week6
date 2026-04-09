import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

# -------------------------------
# SET STYLE
# -------------------------------
sns.set(style="darkgrid")

# -------------------------------
# CREATE FOLDER FOR SAVING CHARTS
# -------------------------------
if not os.path.exists("visualizations"):
    os.makedirs("visualizations")

# -------------------------------
# STEP 1: LOAD DATA
# -------------------------------
df = pd.read_csv("sales_data.csv", encoding="latin1")

# Clean column names
df.columns = df.columns.str.strip().str.upper()

print("\nColumns:\n", df.columns)

# -------------------------------
# STEP 2: CLEAN DATA
# -------------------------------
df.fillna(df.mean(numeric_only=True), inplace=True)
df.fillna(df.mode().iloc[0], inplace=True)
df.drop_duplicates(inplace=True)

# Convert DATE
df["DATE"] = pd.to_datetime(df["DATE"])
df["MONTH"] = df["DATE"].dt.month

# -------------------------------
# STEP 3: BASIC METRICS
# -------------------------------
total_sales = df["TOTAL_SALES"].sum()
avg_sales = df["TOTAL_SALES"].mean()

print("\n===== BASIC METRICS =====")
print(f"Total Sales: {total_sales:.2f}")
print(f"Average Sales: {avg_sales:.2f}")

# -------------------------------
# STEP 4: VISUALIZATIONS (SEABORN)
# -------------------------------

# 1️⃣ BOX PLOT
plt.figure(figsize=(6,4))
sns.boxplot(x=df["TOTAL_SALES"])
plt.title("Sales Distribution (Box Plot)")
plt.savefig("visualizations/boxplot.png")
plt.show()

# 2️⃣ VIOLIN PLOT
plt.figure(figsize=(6,4))
sns.violinplot(x=df["TOTAL_SALES"])
plt.title("Sales Distribution (Violin Plot)")
plt.savefig("visualizations/violinplot.png")
plt.show()

# 3️⃣ BAR CHART (Top Products)
top_products = df.groupby("PRODUCT")["TOTAL_SALES"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_products.index, y=top_products.values)
plt.xticks(rotation=45)
plt.title("Top 10 Products by Sales")
plt.savefig("visualizations/top_products.png")
plt.show()

# 4️⃣ HEATMAP (Correlation)
plt.figure(figsize=(6,4))
corr = df.select_dtypes(include='number').corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("visualizations/heatmap.png")
plt.show()

# 5️⃣ LINE CHART (Monthly Trend)
monthly_sales = df.groupby("MONTH")["TOTAL_SALES"].sum()

plt.figure(figsize=(8,4))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("visualizations/monthly_sales.png")
plt.show()

# -------------------------------
# STEP 5: INTERACTIVE CHART (PLOTLY)
# -------------------------------
fig = px.bar(
    top_products,
    x=top_products.index,
    y=top_products.values,
    title="Interactive Top Products"
)

fig.show()

# -------------------------------
# STEP 6: FINAL INSIGHTS
# -------------------------------
print("\n===== FINAL INSIGHTS =====")
print(f"Total Revenue: {total_sales:.2f}")
print(f"Top Product: {top_products.idxmax()}")
print("Sales trend visible in monthly chart")