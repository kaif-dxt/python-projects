import random
lowest_num=1
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True
print("-----WELCOME TO PYTHON NUMBER GUESSING GAME-----")
print(f"To proceed, please select a number between {lowest_num} and {highest_num}")
while is_running:
    guess=input(f"Enter a number between {lowest_num} and {highest_num}:")
    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        if guess < lowest_num or guess > highest_num:
            print("That number is out of range!")
            print(f"Please reselect a number between {lowest_num} and {highest_num}")  
        elif guess < answer :
            print("Too low! Try again.")
        elif guess > answer:
            print("Too high! Try again")
        else:
            print(f"Correct!{guess} was the answer")
            print(f"Number of attempts : {guesses}") 
            print("GAME OVER.")
            is_running=False
    else:
        print("That input is invalid.")
        print(f"Please reselect a number between {lowest_num} and {highest_num}")  