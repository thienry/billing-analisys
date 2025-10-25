import pandas as pd
import matplotlib.pyplot as plt

# Sales dictionary
sales_dict = {  
 'ref_date': ['2023-01-01', '2020-02-01', '2021-03-01', '2022-04-01', '2023-05-01', '2023-06-01', '2020-07-01', '2021-08-01', '2022-09-01', '2023-10-01', '2022-11-01', '2023-12-01'],
 'value': [400000, 890000, 760000, 430000, 920000, 340000, 800000, 500000, 200000, 900000, 570000, 995000]
}

# Create the DataFrame
df = pd.DataFrame(sales_dict)

# 1. Calculate the sales average
average_sales = df['value'].mean()
print(f"Sales Average: R$ {average_sales:,.2f}")

# Convert the date column to datetime type (crucial for line plotting)
df['ref_date'] = pd.to_datetime(df['ref_date'])


# 2. Create a vertical bar chart showing reference month and value
plt.figure(figsize=(10, 5))
plt.bar(df['ref_date'], df['value'])
plt.title('Monthly Revenue (Bar Chart)')
plt.xlabel('Reference Month')
plt.ylabel('Revenue (R$)')
plt.xticks(rotation=45)
plt.tight_layout() # Adjusts layout to fit rotated labels
plt.show()


# 3. Create a line chart showing reference month and value
plt.figure(figsize=(10, 5))
plt.plot(df['ref_date'], df['value'], marker='o', linestyle='-')
plt.title('Monthly Revenue Trend (Line Chart)')
plt.xlabel('Reference Month')
plt.ylabel('Revenue (R$)')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout() # Adjusts layout to fit rotated labels
plt.show()