num1=float(input("Enter the first number: "))
operator=input("Enter an operator(+,-,*,/):")
num2=float(input("Enter the second number:"))
if operator=="+":
    result=num1+num2
    print(f"The sum of the 2 numbers is {round(result,2)}")  
elif operator== "-" :
    result=num1-num2
    print(f"The difference of the 2 numbers is {round(result,2)}") 
elif operator== "*":
    result=num1*num2
    print(f"The product of the 2 numbers is {round(result,2)}") 
elif operator== "/":
    result=num1/num2
    print(f"The quotient of the division is {round(result,2)}")  
else :
    print("The operator is invalid") 
print("Program terminated.") 