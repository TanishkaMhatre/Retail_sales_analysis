"""Retail Sales Performance - Superstore analysis (reproducible script)
Usage: python analysis.py   (expects data/Sample - Superstore.csv)
Charts are saved to images/.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
df = pd.read_csv("data/Sample - Superstore.csv", encoding="ISO-8859-1")

# ---- Cleaning ----
df = df.drop(columns=["Row ID", "Customer Name", "Product Name", "Postal Code", "Country"])
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
print("Nulls:", df.isnull().sum().sum(), "| Duplicates:", df.duplicated().sum())

# ---- KPIs ----
sales, profit = df["Sales"].sum(), df["Profit"].sum()
print(f"Sales ${sales:,.2f} | Profit ${profit:,.2f} | Margin {profit/sales:.2%} "
      f"| Qty {df['Quantity'].sum()} | Avg discount {df['Discount'].mean():.2f}")

cat = df.groupby("Category")[["Sales", "Profit"]].sum().reset_index()
reg = df.groupby("Region")[["Sales", "Profit"]].sum().reset_index()
for t in (cat, reg):
    t["Margin %"] = (t["Profit"] / t["Sales"] * 100).round(2)
print(cat, reg, sep="\n\n")

def bar(data, x, y, title, palette, fn, figsize=(8, 5)):
    plt.figure(figsize=figsize)
    sns.barplot(x=x, y=y, data=data, hue=x, palette=palette, legend=False)
    plt.title(title); plt.tight_layout(); plt.savefig(f"images/{fn}.png", dpi=120); plt.close()

bar(cat, "Category", "Sales", "Category-wise Sales", "Blues", "category_sales")
bar(cat, "Category", "Profit", "Category-wise Profit", "Greens", "category_profit")
bar(reg, "Region", "Sales", "Region-wise Sales", "Oranges", "region_sales")
bar(reg, "Region", "Profit", "Region-wise Profit", "Purples", "region_profit")

plt.figure(figsize=(6, 6))
plt.pie(cat["Sales"], labels=cat["Category"], autopct="%1.1f%%", startangle=140)
plt.title("Sales Share by Category"); plt.savefig("images/sales_share_by_category_pie.png", dpi=120); plt.close()

m = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum().reset_index()
m["Order Date"] = m["Order Date"].dt.to_timestamp()
plt.figure(figsize=(10, 5))
sns.lineplot(x="Order Date", y="Sales", data=m, marker="o")
plt.title("Monthly Sales Trend"); plt.xticks(rotation=45); plt.tight_layout()
plt.savefig("images/monthly_sales_trend.png", dpi=120); plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(x="Category", y="Discount", data=df, hue="Category", palette="Set2", legend=False)
plt.title("Discount Distribution by Category")
plt.savefig("images/discount_distribution_by_category.png", dpi=120); plt.close()

plt.figure(figsize=(8, 6))
sns.scatterplot(x="Discount", y="Profit", hue="Category", size="Sales", data=df, palette="Set1", sizes=(20, 200))
plt.title("Discount vs Profit by Category & Sales Size")
plt.savefig("images/discount_vs_profit_scatter.png", dpi=120); plt.close()
