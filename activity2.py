import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('fuelconsuption.csv')

data.head()
data.info()
data.isnull().any()

df_grouped=data.groupby('VEHICLECLASS').mean(numeric_only=True)

df_grouped.head()

x=np.arange(0, len(df_grouped.index))
plt.bar(x, df_grouped['FUELCONSUMPTION_CITY'],bottom=df_grouped['FUELCONSUMPTION_HWY'],color="#1D2F6F")
plt.bar(x, df_grouped['FUELCONSUMPTION_HWY'],color="#E71D36")
plt.bar(x, df_grouped['FUELCONSUMPTION_HWY'],color="#E71D36")
plt.bar(x, df_grouped['FUELCONSUMPTION_COMB'],bottom=df_grouped['FUELCONSUMPTION_COMB'],color="#FF9F1C")
plt.ylabel('Fuel Consumption ')
plt.xticks(x, df_grouped.index,rotation=90)
plt.legend(['City','Highway','Combined'])
plt.title('Average Fuel Consumption by Vehicle Class')
plt.show()
