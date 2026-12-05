import pandas as pd
n=int(input())
names=[]
marks=[]
attendence=[]
for i in range(n):
    a,b,c=input().split()
    names.append(a)
    marks.append(int(b))
    attendence.append(int(c))
df=pd.DataFrame({"Names":names, "Marks": marks , "Attendence":attendence})
eligible = df[(df["Marks"] >= 60) & (df["Attendence"] >= 75)]
eligible = eligible.sort_values(
    by=["Marks", "Names"],
    ascending=[False, True])
if len(eligible) > 0:
    print(eligible)
    print("Total Eligible Students:", len(eligible))
else:
    print("No Eligible Students")
