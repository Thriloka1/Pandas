import pandas as pd
import numpy as np

# 1. dtype
data=[1,2,3,4,5,np.nan]

s=pd.Series(data)
print(f"series\n{s} \nand\n {s.dtype}")

# 2.ndim

print(f"ndimensional\n{s.ndim}")
# 3.size

print(f"size \n{s.size}")

# 4. set name

s=pd.Series(data,name="number series")
print({s.name})

# 5. pandas.series.hasnans attribute returns True if NaNs are in the Pandas series

print(s.hasnans)

# 6.index

s=pd.Series(data,name='number series',index=['num 1','num 2','num 3','num 4','num 5','num 6'])

print(f" {s.index}")



# 7.head
print("=======================")
print(s.head())  
# 8. tail

print("=======================")
print(s.tail())  
# 9. info

print("=======================")
print(s.info())  