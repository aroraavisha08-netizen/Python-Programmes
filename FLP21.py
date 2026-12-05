import pandas as pd
n=int(input())
name=[]
value=[]
for i in range(n):
    a,b=input().split()
    name.append(a)
    value.append(b)
df=pd.DataFrame({"Category":name,"Value":value}) 
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")
c=df["Value"].isna().sum()
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean()))
print("Missing Values Filled:", c)
averages = df.groupby("Category")["Value"].mean().sort_index()
for category, avg in averages.items():
    print(category, f"{avg:.2f}")
df.to_csv("cleaned_data.csv", index=False)

