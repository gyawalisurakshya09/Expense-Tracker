import pandas as pd

df = pd.read_csv("expenses.csv")

print("===== Original Expense Data =====")
print(df)

Total_expense = df["Amount"].sum()
print("Total expense:", Total_expense)

category_wise_expense=df.groupby("Category")["Amount"].sum()
print("Expense by category:")
print(category_wise_expense)

highest_category=category_wise_expense.idxmax()
highest_value=category_wise_expense.max()

print("Highest Spending Category:", highest_category)
print("Value:",highest_value)

average_expense=df["Amount"].mean()
print("Average expense:", average_expense)


max_day=df.loc[df["Amount"].idxmax()]
print("Most Expensive Transaction:")
print(max_day)

df["Cumulative_Expense"] = df["Amount"].cumsum()

print("Data with cumulative expense:")
print(df)

df.to_csv("Output.csv", index=False)