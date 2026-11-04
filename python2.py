item=input("What item would you like to buy?:")
price=float(input("What is the price of one unit?:"))
quantity=int(input("How many would you like to buy?:"))
total=price*quantity
print(f"You have bought {quantity} x {item}/s")
print(f"Your bill is {total} BDT") 
print("Program terminated.")