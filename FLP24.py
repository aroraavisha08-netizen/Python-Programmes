import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
n = int(input())
products = []
categories = []
quantities = []
prices = []
for i in range(n):
    a, b, c, d = input().split()
    products.append(a)
    categories.append(b)
    quantities.append(int(c))
    prices.append(float(d))
df = pd.DataFrame({
    "Product": products,
    "Category": categories,
    "Quantity": quantities,
    "Price": prices
})
df["Revenue"] = df["Quantity"] * df["Price"]
total_revenue = df["Revenue"].sum()
print("Total Revenue:", f"{total_revenue:.2f}")
product_revenue = df.groupby("Product")["Revenue"].sum()
highest_revenue = product_revenue.max()
top_product = sorted(
    product_revenue[
        product_revenue == highest_revenue
    ].index
)[0]
print("Top Product:", top_product)
print("Product Revenue:", f"{highest_revenue:.2f}")
category_revenue = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_index()
)
print("Category Revenue:")
for category, revenue in category_revenue.items():
    print(category, f"{revenue:.2f}")
category_report = category_revenue.reset_index()
category_report.columns = ["Category", "Revenue"]
category_report.to_csv("category_report.csv", index=False)
plt.figure(figsize=(8, 5))
sns.barplot(
    data=category_report,
    x="Category",
    y="Revenue",
    order=category_report["Category"].tolist()
)
plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()
