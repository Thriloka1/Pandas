from pandas_1 import data

import pandas as pd

df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD'])
print(df)
print(df.loc['RowA','student'])


#accesing group of rows or columns byinteger positions

print(df.iloc[[0,1]])