# import libraries
import pandas as pd
import matplotlib.pyplot as plt
# load dataset
df=pd.read_csv("python_project/sales_data_sample.csv",encoding='latin1')
# Select important columns
new_df=df[["SALES","ORDERDATE","PRODUCTLINE","COUNTRY","DEALSIZE","STATUS"]]
print(new_df)
print(df.columns)
print(new_df.isnull().sum())
print(new_df.duplicated().sum())
# convert ORDERDATE to datetime
new_df["ORDERDATE"]=pd.to_datetime(df["ORDERDATE"])
# Create MONTH column
new_df["MONTH"]=new_df["ORDERDATE"].dt.month
print(new_df.head())
print(new_df.info())
# Monthly sales analysis
monthly_sales=new_df.groupby("MONTH")["SALES"].sum()
# Product line analysis
productline=new_df.groupby("PRODUCTLINE")["SALES"].sum().sort_values(ascending=False)
print(productline)
# Country sales analysis
top_country=new_df.groupby("COUNTRY")["SALES"].sum().sort_values(ascending=False)
print(top_country)
# Deal size analysis
deal_size=new_df.groupby("DEALSIZE")["SALES"].sum().sort_values(ascending=False)
print(deal_size)
monthly_sales.plot(kind='bar')
plt.title("monthly sales trend")
plt.xlabel("month")
plt.ylabel("sales")
plt.show()
print(df[["SALES","QUANTITYORDERED"]].corr())
# Saved cleaned dataset
new_df.to_csv("cleaned_project_sales_data_.csv",index=False)


