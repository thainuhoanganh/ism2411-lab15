import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

print('--- Exercise 1 ---')
rev_by_region = df.groupby('region')['revenue'].sum().reset_index().sort_values(by='revenue', ascending=False)
print(rev_by_region)

plt.bar(rev_by_region['region'], rev_by_region['revenue'], color=['#1f77b4', '#4a90e2', '#7fb3d5', '#a9cce3'])
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.savefig('charts/q1_revenue_by_region.png', dpi=150, bbox_inches='tight')
plt.close()
# South is the top-performing region with $605454.95 in total revenue


print('--- Exercise 2 ---')
df['month'] = df['order_date'].dt.month
monthly_rev = df.groupby('month')['revenue'].sum().reset_index()
print(monthly_rev)

plt.plot(monthly_rev['month'], monthly_rev['revenue'], marker ='o')
plt.xticks(range(1,13))
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.savefig('charts/q2_monthly_trend.png', dpi = 150, bbox_inches = 'tight')
plt.close()

print('--- Exercise 3 ---')
print('Mean:', df['revenue'].mean())
print('Median:', df['revenue'].median())

plt.hist(df['revenue'], bins = 20, edgecolor= 'black' )
plt.title('Distribution of Order Revenue')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Frequency')
plt.savefig('charts/q3_order_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
#The distribution is right-skewed because the mean(409.32) is much bigger than the median($144.99),
#meaning a business analyst should use the median to represent a typical order without distortion from high-value outliers

print('--- Exercise 4 ---')
rev_by_cat = df.groupby('product_category')['revenue'].sum().reset_index().sort_values(by='revenue', ascending = False)
print(rev_by_cat)

plt.bar(rev_by_cat['product_category'], rev_by_cat['revenue'])
plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=15)
plt.savefig('charts/q4_custom.png', dpi=150, bbox_inches='tight')
plt.close()
# Justification: A bar chart is appropriate because we are comparing total revenue across discrete product categories