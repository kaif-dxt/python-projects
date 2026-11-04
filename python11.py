principal=float(input("Enter your principal amount:"))
rate=float(input("Enter your interest rate:"))
time=int(input("Enter your time:"))
while principal<=0:
    print("Your principal must be greater than zero")
    principal=float(input("Enter your principal amount:"))
while rate<=0:
    print("Your rate must be greater than zero")
    rate=float(input("Enter your interest rate:"))
while time<=0:
    print("Your time must be greater than zero")
    time=int(input("Enter your time:"))
total=principal * pow((1+rate/100),time)
print(f"Your current balance is :$ {total:.2f}")
print("Program terminated.")