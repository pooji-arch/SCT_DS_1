#------------BAR CHART--------------
"""import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Housing data set.csv")
print(df.columns)
furnish_counts = df['furnishingstatus'].value_counts()
plt.bar(furnish_counts.index, furnish_counts.values, color=['teal', 'salmon', 'gold'])
plt.title('Distribution of Houses by Furnishing Status')
plt.xlabel('Furnishing Status')
plt.ylabel('Number of Houses')
plt.show()"""
#----------HISTOGRAM----------
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Housing data set.csv")
plt.hist(df['price'], bins=10, color='lightgreen', edgecolor='black')
plt.title('Distribution of House Prices')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()


