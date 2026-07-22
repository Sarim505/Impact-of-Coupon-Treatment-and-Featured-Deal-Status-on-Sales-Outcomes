import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as st
import warnings as wr
wr.filterwarnings("ignore")

df = pd.read_csv('D:/Datasets/retailCoupon.csv')
df.head()

d = pd.DataFrame(df)

d.isna().sum()

d.duplicated().sum()

d.describe()

for i in ['treatment','featured','limited_supply']:
    print(f"\n{i.upper()}")
    print(d[i].value_counts())

plt.figure(figsize=(8,4))
plt.hist(d['quantity_sold'], bins=30)
plt.xlabel('Quantity Sold')
plt.ylabel('Frequency')
plt.title('Distribution of Quantity Sold')
plt.show()

plt.figure(figsize=(8,4))
plt.hist(d['revenue'], bins=30)
plt.xlabel('Revenue')
plt.ylabel('Frequency')
plt.title('Distribution of Revenue')
plt.show()

d.groupby('treatment')['quantity_sold'].agg(['count','mean','median'])

d.groupby('featured')['quantity_sold'].agg(['count','mean','median'])


d.groupby('treatment')['revenue'].agg(['count','mean','median'])

d.groupby('featured')['revenue'].agg(['count','mean','median'])

d.groupby(['treatment','featured'])['quantity_sold'].mean()

d.groupby(['treatment','featured'])['revenue'].mean()

plt.figure(figsize=(8,5))
sns.barplot(x='treatment', y='quantity_sold', hue='featured', data = d)
plt.title('Average Quantity Sold by Treatment and Featured Status')
plt.show()

cor = d.corr(numeric_only=True)
cor

plt.figure(figsize=(8, 8))
sns.heatmap(cor, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1)
plt.title('Correlation Heatmap')
plt.show()

d.groupby(['treatment','limited_supply'])['quantity_sold'].mean()

d.groupby(['featured','limited_supply'])['quantity_sold'].mean()

d[['quantity_sold','revenue']].skew()

d['log_quantity_sold'] = np.log1p(df['quantity_sold'])
d['log_revenue'] = np.log1p(df['revenue'])

model_q = st.ols('log_quantity_sold ~ treatment + featured + price + discount_pct + prom_length + coupon_duration + limited_supply', data=d).fit()

print(model_q.summary())

model_r = st.ols('log_revenue ~ treatment + featured + price + discount_pct + prom_length + coupon_duration + limited_supply', data=d).fit()

print(model_r.summary())

model_q_fb = st.ols('log_quantity_sold ~ treatment + featured + price + discount_pct + prom_length + coupon_duration + limited_supply + fb_likes', data=d).fit()

print(model_q_fb.summary())

model_r_fb = st.ols('log_revenue ~ treatment + featured + price + discount_pct + prom_length + coupon_duration + limited_supply + fb_likes', data=d).fit()

print(model_r_fb.summary())