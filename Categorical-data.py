import pandas as pd

# Creating a Series with categorical data
s = pd.Series(["red", "green", "blue", "red", "green"], dtype="category")
print(s)

# Creating a DataFrame with a categorical column
df = pd.DataFrame({
    'gender': pd.Categorical(['male', 'female', 'male', 'female'], categories=['male', 'female'], ordered=True),
    'grade': pd.Categorical(['A', 'B', 'C', 'A'], categories=['A', 'B', 'C'], ordered=True)
})
print(df)




s=pd.Series([1,2,3,4,1,2],dtype="category")
print(s)

df=pd.DataFrame({
    'students':pd.Categorical(['major','minor','y','minor'],categories=['major','minor'],ordered=True),
    'pass':pd.Categorical(['A','a','A','A'],categories=['A','a'],ordered=False)
})
print(df)