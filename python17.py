ingredients={"Chicken":2.00, 
             "Beef":5.00,
             "Venison":6.00,
             "Reindeer":10.00,
             "Turkey":12.00,
             "Liver":8.00, 
             "Eggs":1.50,
             "Kefir":15.00}
cart=[]
total=0
print("----------LIST----------")
for key,value in ingredients.items():
    print(f"{key:10}:{value:.2f} Euro")
print("--------------------")
while True:
    food=input("Enter an ingredient you want to buy(q to quit):")
    if food =="q":
        break
    elif food in ingredients:
        cart.append(food)
for food in cart:
    total+=ingredients.get(food)
print("Your cart:")

for food in cart:
    print(food, end=" ")

print()
print(f"Total: {total:.2f} Euro")

