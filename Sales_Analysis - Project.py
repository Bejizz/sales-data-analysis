#Sales_Analysis - Project
import pandas as pd
#Read the sales data from the CSV file
df = pd.read_csv(r"C:\Users\benkb\Sales_Data_Analysis\sales_data.csv")
#Print the first 5 rows of the data frame
print("==== Initial Sales Data ====")
print(df.head())
print()
#Check the data types of each column
#inspect the data frame for missing values
print("==== Data Types and Missing Values ====")
print(df.dtypes)
print(df.shape)
print(df.isna().sum())
#Clean the data by filling missing values with the mean of the respective columns
print()
print("==== Cleaning Data: Filling Missing Values ====")
df["Revenue"] = df["Revenue"].fillna(0)
df["Units"] = df["Units"].fillna(0).astype(int)
print(df["Date"])
#check for any dates that cannot be converted to datetime format
print() 
print("==== Checking for Invalid Dates ====")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print()
print(df["Date"])
#check the data output before cleaning
#drop any bad dates that could not be converted to datetime format which will cause data to be misleading
print()
print("==== Dropping Invalid Dates ====")
df = df.dropna(subset=["Date"])
print(df)
print()
#Convert the "Date" column to datetime format
print("==== Converting Date Column to Datetime Format ====")
df["Date"] = pd.to_datetime(df["Date"])
#Add Year and Month columns for easier analysis
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
print()
print(df)
#Group the data by product to calculate total revenue and units sold
Product_summary = df.groupby(["Product", "Category"]).agg({"Revenue": "sum", "Units": "sum"}).reset_index()
print()
print("==== Product Summary ====")
print(Product_summary)
#Create monthly revenue summary
print()
print("==== Monthly Revenue Summary ====")
Monthly_summary = df.groupby(["Month"]).agg({"Revenue": "sum", "Units": "sum"}).reset_index()
print()
print(Monthly_summary)
#sort the product in descending order of revenue
Product_summary = Product_summary.sort_values(by="Revenue", ascending=False)
print()
print(Product_summary)
#create a visualization for Reveune by product
import matplotlib.pyplot as plt 
#Create a bar chart for revenue by product
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.bar(Product_summary["Product"], Product_summary["Revenue"])
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Revenue by Product")

#create a line chart for monthly revenue
plt.subplot(1, 2, 2)
plt.plot(Monthly_summary["Month"], Monthly_summary["Revenue"], marker="o")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Revenue")
plt.tight_layout()
plt.show()
#export the cleaned data to a new CSV file for both summary tables
Product_summary.to_csv(r"C:\Users\benkb\Sales_Data_Analysis\Product_summary.csv", index=False)
Monthly_summary.to_csv(r"C:\Users\benkb\Sales_Data_Analysis\Monthly_summary.csv", index=False)
