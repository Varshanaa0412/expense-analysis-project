import pandas as pd
import matplotlib.pyplot as plt

# Expense data
data = {
    "Category": ["Food", "Travel", "Shopping", "Bills", "Entertainment"],
    "Amount": [2500, 4000, 3000, 2000, 1500]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display data
print("Expense Data:")
print(df)

# Total expense
total = df["Amount"].sum()
print("\nTotal Expense:", total)

# Highest expense
highest = df.loc[df["Amount"].idxmax()]
print("\nHighest Expense Category:")
print(highest)

# Bar chart
plt.bar(df["Category"], df["Amount"])
plt.title("Expense Analysis")
plt.xlabel("Category")
plt.ylabel("Amount")
pltsavefig("../charts/expense_chart.png")
plt.show()