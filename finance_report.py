# Plotly.io and pio.renders are used so that graph opens in browser tabs.


import plotly.io as pio
pio.renderers.default = "browser"
import pandas as pd
import plotly.express as px

# Loading the dataframe
df=pd.read_csv('finance_data.csv')

# Summary Statistics
total_revenue=df['Revenue'].sum()
total_expenses=df['Expenses'].sum()
total_tax=df['Tax'].sum()
total_profit=df['Profit'].sum()

mean_revenue=df['Revenue'].mean()
mean_expenses=df['Expenses'].mean()
mean_tax=df['Tax'].mean()
mean_profit=df['Profit'].mean()

print("Summary: ")
print(f"Total revenue: ${total_revenue:,.0f}")
print(f"Total expenses: ${total_expenses:,.0f}")
print(f"Total tax: ${total_tax:,.0f}")
print(f"Total profit : ${total_profit:,.0f}")

print(f"Mean revenue: ${mean_revenue:,.0f}")
print(f"Mean expenses: ${mean_expenses:,.0f}")
print(f"Mean tax: ${mean_tax:,.0f}")
print(f"Mean profit : ${mean_profit:,.0f}")



# Visualization

# Revenue against expenses over time 
fig1= px.line(df,x="Date",y=["Revenue","Expenses"], title="Revenue vs Expenses over Time")
fig1.show()

#Profit trend
fig2=px.bar(df,x="Date",y=["Profit"], title="Profit Per Month")
fig2.show()

# Tax Trend
fig3=px.bar(df, x="Date",y="Tax",title="Tax Per Month")
fig3.show()

# Export Insights
df.to_csv("financial_summary.csv", index=False)
print("Insights exported to financial_summary.csv")






