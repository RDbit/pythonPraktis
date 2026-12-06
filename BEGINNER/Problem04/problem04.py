
item = int(input("how many item it is? "))
budget = int(input("the budget? "))
priceproduct1 = []

for i in range(item):
    price1 = int(input(f"price of product {i + 1}? "))
    priceproduct1.append(price1)

sums = int(sum(priceproduct1))
lens = int(len(priceproduct1))
maxs = int(max(priceproduct1))
mins = int(min(priceproduct1))

#status = 
print(f"the average is {averages}\n the sum is {sums}\n the most expensive is {maxs}\n the cheapest is {mins} ")