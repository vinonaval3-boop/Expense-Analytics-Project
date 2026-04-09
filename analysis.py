import pandas as pd
import matplotlib.pyplot as plt

# Correct path
df = pd.read_csv('../data/expenses.csv')

df['Date'] = pd.to_datetime(df['Date'])

# Analysis
total = df['Amount'].sum()
print("Total Expense:", total)

df['Month'] = df['Date'].dt.month
monthly = df.groupby('Month')['Amount'].sum()
print("\nMonthly Expense:\n", monthly)

category = df.groupby('Category')['Amount'].sum()
print("\nCategory Expense:\n", category)

# Charts
monthly.plot(kind='line', title='Monthly Expense')
plt.savefig('../output/monthly.png')
plt.close()

category.plot(kind='bar', title='Category Expense')
plt.savefig('../output/category.png')
plt.close()

# Highest spending category
print("\nTop Category:", category.idxmax())

print("\nCharts created successfully!")