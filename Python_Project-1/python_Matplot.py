import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv("food_delivery.csv")

#1.Bar Chart: Display city-wise total revenue.
# city = df.groupby("City")["Order_Amount"].sum()
# mycolor = ["orange","red","green","pink","gray"] # define the colors of bar
# plt.xlabel("City_Name")
# plt.ylabel("Order_Amount")
# plt.legend()
# plt.bar(city.index, city.values,color=mycolor)
# plt.show()

#2.Pie Chart: Display the percentage of orders for each food category.
# food_orders = df["Food_Category"].value_counts()
# print(food_orders)
# plt.pie(food_orders,labels=food_orders.index,shadow=True)
# plt.title("Percentage of Orders by Food Category")
# plt.legend()
# plt.show()


#5.Line Chart: Display order amounts against Order IDs.
# orderId = np.array(df["Order_ID"])
# orderAmount = np.array(df["Order_Amount"])
# plt.plot(orderId,orderAmount)
# plt.show()

#4.Scatter Plot: Show the relationship between order amount and delivery time.

# plt.scatter(df["Order_Amount"],df["Delivery_Time"],c="orange")
# plt.xlabel("Order-Amount")
# plt.ylabel("Delivery-Time")
# plt.title("Relation btw Order-Amount & Delivery-Time")
# plt.legend()
# plt.show()

#6.Horizontal Bar Chart: Compare the total number of orders in different cities.
# city = df.groupby("City")["Order_Amount"].sum()
# plt.barh(city.index, city.values,color=["red","green","orange","pink"])
# plt.legend()
# plt.show()

#3.Histogram: Show the distribution of delivery times.
# plt.hist(df["Delivery_Time"],bins=8, edgecolor="black",color=["orange"])
#plt.show()