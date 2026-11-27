import numpy as np
sales = np.array([
    [40, 42, 38, 45, 50, 60, 55],
    [30, 28, 32, 35, 33, 45, 40],
    [20, 22, 19, 24, 26, 35, 30],
    [10, 12,  9, 11, 15, 20, 18],
    [ 8,  7,  9,  6, 10, 14, 12]
])

products = np.array(["Milk", "Bread", "Eggs", "Rice", "Oil"])
days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])

price = np.array([220, 150, 300, 350, 550])  
stock = np.array([350, 220, 200, 90, 100]) 

weekly_sales=np.sum(sales , axis=1)  


print("/n","Weekly sale of each product : ")
print(days)
print(weekly_sales,"\n")

mostly_sales =np.max(weekly_sales)
mostly_sales_product=np.argmax(weekly_sales)
print("\n Mostly Sales Product : " , products[mostly_sales_product])
print("Number of product : " , mostly_sales)

revenue =weekly_sales*price
total_revenue = np.sum(revenue)
total_sales_perday=np.sum(sales, axis=0)
best_day_index=np.argmax(total_sales_perday)
best_day=days[best_day_index]

print("\nTotal Revenue : " , total_revenue,"\n")




daily_revenue_table = sales * price.reshape(5, 1)

daily_revenue = np.sum(daily_revenue_table, axis=0)

best_day_index = np.argmax(daily_revenue)

print("Har din ka revenue:", daily_revenue)
print("Best Day:", days[best_day_index])
print("Revenue: Rs.", daily_revenue[best_day_index])

weekly_sales = np.sum(sales, axis=1)   
revenue = weekly_sales * price        
total_revenue = np.sum(revenue) 

remaining_stock = stock - weekly_sales
print(remaining_stock)

short_products = products[remaining_stock < 0]
print(short_products)

status = np.where(remaining_stock < 25, "Reorder", "OK")
print(status)

top3 = np.argsort(revenue)[::-1][:3]

print(products[top3])   
print(revenue[top3])  



discount_price = price * 0.90          
weekday_sales = np.sum(sales[:, :5], axis=1)   
weekend_sales = np.sum(sales[:, 5:], axis=1)   

new_revenue = (weekday_sales * price) + (weekend_sales * discount_price)
new_total = np.sum(new_revenue)

print("Purana Revenue: Rs.", total_revenue)
print("Naya Revenue: Rs.", new_total)
print("Farq: Rs.", total_revenue - new_total)     