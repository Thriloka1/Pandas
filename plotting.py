import pandas as pd
import matplotlib.pyplot as plt



data={
    'temp':[36,18,20,25,28,10],
    'humidity':[12,28,22,17,29,19],
    'wind':[31,25,56,17,35,28],
    'precipitation':[12,23,14,30,16,25]
}

df=pd.DataFrame(data,index=['city1','city2','city3','city4','city5','city6',])

df.plot()
plt.show()

df['humidity'].plot(kind='hist')
plt.show()


df['precipitation'].plot(kind='pie')
plt.show()



df.plot(kind='scatter',x='temp',y='humidity')
plt.show()


df.plot.area()

plt.show()