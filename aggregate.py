'''
1. Yes. Clear titles, labeled axes, and simple layouts make the top region (South), peak month (December), right-skewed distribution, and top category obvious within 10 seconds; nothing needs to change

2.- Chart 1: South drove $605,454.95 in revenue, which is 28.6% above the regional average ($470,750.31)
- Chart 2: December (Month 12) drove $199,684.11 in revenue, which is 26.1% above the monthly average ($158,366.77)
- Chart 3: Order revenue averaged $409.32, which is 182.3% above the median ($144.99), confirming a right-skewed distribution

3. Connecting the local folder to the GitHub repository and preventing chart labels from clipping when saving PNGs took extra troubleshooting, which I now know how to handle for Module 16
'''


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

# Exercise 1: Revenue by Region
# Business Question: Which region generates the highest total revenue?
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


# Exercise 2: Monthly Revenue Trend
# Business Question: How does total revenue trend across all 12 months, and which month peaks?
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
# December (Month 12) is the peak month with $199,684.11 in revenue, which is 26.1% above the monthly average


# Exercise 3: Order Size Distribution
# Business Question: What is the distribution of order revenue sizes, and is it skewed?
print('--- Exercise 3 ---')
print('Mean:', df['revenue'].mean())
print('Median:', df['revenue'].median())

plt.hist(df['revenue'], bins = 20, edgecolor= 'black' )
plt.title('Distribution of Order Revenue')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Frequency')
plt.savefig('charts/q3_order_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
# The distribution is right-skewed because the mean(409.32) is much bigger than the median($144.99),
# meaning a business analyst should use the median to represent a typical order without distortion from high-value outliers


# Exercise 4: Custom Chart - Revenue by Product Category
# Business Question: Which product category generates the highest total revenue?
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
# A bar chart is appropriate because we are comparing total revenue across discrete product categories


# Exercise 5: Seaborn Comparison - Revenue by Region
# Business Question: How does average order revenue compare across regions using Seaborn?
print('--- Exercise 5 ---')
import seaborn as sns 

sns.barplot(data=df, x = 'region', y='revenue', order=rev_by_region['region'])
plt.title('Revenue by Region (Seaborn)')
plt.xlabel('Region')
plt.ylabel('Average Revenue($)')
plt.savefig('charts/q5_seaborn.png', dpi=150, bbox_inches='tight')
plt.close()
# Seaborn requires less code because it automatically aggregates the data without a seperate grouby() step, 
# and it displays confident interval error bars while plotting the mean by default instead of the sum


# Exercise 6: Multiple aggregations
# Business Question: Which region has the highest order volume and which has the highest average order value?
print('--- Exercise 6 ---')
region_agg = df.groupby('region').agg(total_revenue=('revenue','sum'), order_count=('order_id','count')).reset_index()
region_agg['avg_order_value'] = region_agg['total_revenue'] / region_agg['order_count']
print(region_agg)
# South has the most orders (1465), while North has the highest average order value ($454.00)
