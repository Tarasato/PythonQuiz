import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('iris01.csv')
df = df.drop(columns=['Id'])

sns.pairplot(df, hue="Species", diag_kind="kde")

plt.show()