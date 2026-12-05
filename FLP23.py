import pandas as pd
n = int(input())
names = []
mark1 = []
mark2 = []
mark3 = []
attendance = []
for i in range(n):
    a, b, c, d, e = input().split()
    names.append(a)
    mark1.append(int(b))
    mark2.append(int(c))
    mark3.append(int(d))
    attendance.append(int(e))
df = pd.DataFrame({
    "Name": names,
    "Mark1": mark1,
    "Mark2": mark2,
    "Mark3": mark3,
    "Attendance": attendance
})
df["Average"] = (
    df["Mark1"] + df["Mark2"] + df["Mark3"]
) / 3
df["Result"] = (
    (df["Mark1"] >= 40) &
    (df["Mark2"] >= 40) &
    (df["Mark3"] >= 40) &
    (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})
class_average = df["Average"].mean()
topper_index = df["Average"].idxmax()
topper = df.loc[topper_index, "Name"]
pass_count = (df["Result"] == "Pass").sum()
failed_students = df.loc[
    df["Result"] == "Fail", "Name"
].tolist()
print("Class Average:", f"{class_average:.2f}")
print("Topper:", topper)
print("Pass Count:", pass_count)

if len(failed_students) > 0:
    print("Failed Students:", ", ".join(failed_students))
else:
    print("Failed Students: None")

# Save CSV report
df.to_csv("student_report.csv", index=False)
