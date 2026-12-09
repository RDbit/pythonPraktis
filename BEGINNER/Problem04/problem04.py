item = int(input("how many item it is? "))
budget = int(input("the budget? "))
producto = []

for i in range(item):
    price1 = int(input(f"price of product {i + 1}? "))
    producto.append(price1)

print(producto)
average = sum(producto) / len(producto)
tanan = sum(producto)
mahal = max(producto)
barato = min(producto)

print(f"the average is {average:.2f}\n the sum is {tanan}\n the most expensive is {mahal}\n the cheapest is {barato} ")

if tanan > budget:
    print(f"sobra naka sa budget ba {tanan - budget}\n na ang budget ra nimo kay {budget} ra")
elif tanan < budget:
    print(f"naa kay sinsilyo ba {budget - tanan} nice job")