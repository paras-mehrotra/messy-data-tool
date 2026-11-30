import pandas as pd

df = pd.read_csv("MessyData.txt", sep="\t", index_col=False, keep_default_na=False)
total = len(df)

blank = (df["Marks"] == "").sum()
ab = (df["Marks"] == "AB").sum()
na = (df["Marks"] == "N/A").sum()

marks = pd.to_numeric(df["Marks"], errors="coerce")
valid = marks.notna().sum()
dups = df["id"].duplicated().sum()

print("total:", total)
print("blank:", blank, "AB:", ab, "N/A:", na, "valid:", valid)
print("duplicate ids:", dups)
print("average of valid marks:", marks.mean())
print("counts add up to total:", blank + ab + na + valid == total)