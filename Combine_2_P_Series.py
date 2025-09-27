import pandas as pd

data1=[1,2,3,4,5]


data2=[11,1,31,41,4]



s1=pd.Series(data1)
s2=pd.Series(data2)

def comb(x1,x2):
    if x1>x2:return x1
    else:return x2



s1=s1.combine(s2,comb)
print(s1)