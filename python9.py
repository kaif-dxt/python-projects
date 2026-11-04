weight=float(input("Enter your weight :"))
unit=input("Enter the unit(lbs/kgs:)")
if unit == "kgs":
	weight*=2.205
	unit="lbs"
elif unit=="lbs" :
	weight/=2.205
	unit="kgs" 
else : 
    print("The unit is invalid")
print(f"Your weight in {unit} is {round(weight,2)}")