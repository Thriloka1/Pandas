# series in pandas is 1-D array, like a column in a table. 
# it is a labeled array that can hold data of any type.mrothe Series() method is used for this and has the following parameters

import pandas as pd

data=[1,2,3,4]
print(data)

# create series
s=pd.Series(data)
print(s)

# access valus frm series
print(s[3])
print("accessing using for loop")
for x in s:
    print(f"{x}")

# name indexes
s=pd.Series(data,index=["row a","row b","row c","row d"])
print(s)
# access values with labels
print("access values with label row d",s["row d"])