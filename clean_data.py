import pandas as pd

df=pd.read_csv(r"c:\Users\hp\Downloads\INTERNSHIP ECE REGISTRATIONS.csv")

res=df.isnull()
print("==================")
print(f"\n {res.to_string()}")

print("==================")
res=df.notnull()
print(f"\n {res.to_string()}")

# 3. drop and remove the rows with null values

print("==================")
res=df.dropna()
print(f"\n {res.to_string()}")

# create a method to fill null values with any value


res=df.fillna(111)

print(f"\n {res.to_string()}")


