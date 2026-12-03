import pandas as pd

#1.Load the CSV dataset using Pandas.
df = pd.read_csv("food_delivery.csv")
# print(df)

#2.Display the first five and last five records.
# print(df.head())
# print(df.tail())

#3.Display the number of rows and columns.
# print(df.shape)

#4.Check the data types of all columns.
# print(df.dtypes)

#7.Calculate the average customer rating.
# print(df["Rating"].mean())

#8.Find the most popular food category.
#print(df[df["Rating"] == df["Rating"].max()])

#9.Calculate city-wise total revenue.
# city = df.groupby("City")["Order_Amount"].sum()
# print(city)

#10.Calculate category-wise average order amount.
# cateAvg = df.groupby("Food_Category")["Order_Amount"].mean()
# print(cateAvg)

#11.Identify the city with the highest number of orders.
# cityOrder = df["City"].value_counts()
# print("City", cityOrder.idxmax)

#12.Filter all orders with a rating below 3.
#print(df[df["Rating"] < 4.3])


