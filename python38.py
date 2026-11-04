try:
    numbers=int(input("Enter a number please:"))
    print(1/numbers)
except ZeroDivisionError:
    print("You cannot divide by zero")
except ValueError:
    print("Please enter only numbers")
except Exception:
    print("Something went wrong!")
finally:
    print("Try entering a valid input again")
