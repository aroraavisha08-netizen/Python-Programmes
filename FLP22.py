
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
n = int(input())
labels = []
sales = []
for i in range(n):
    a, b = input().split()
    labels.append(a)
    sales.append(float(b))
df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})
total_sales = df["Sales"].sum()
highest_index = df["Sales"].idxmax()
highest_label = df.loc[highest_index, "Label"]
print("Total Sales:", f"{total_sales:.2f}")
print("Highest Sales Label:", highest_label)
print("Highest Sales Value:", f"{df.loc[highest_index, 'Sales']:.2f}")
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales", order=labels)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
