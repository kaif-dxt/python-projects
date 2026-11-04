questions=("Which economic data shows the standard of living of a country?:",
"What is the term used to express the eligiblity of a zakatable individual?:",
"What is the basis of capitalistic economies?:",
"Who is the founder of modern socialism?:","How many factors of economic development are there?:")
options=(("A. PCI ","B.GDP","C.GNI","D.FPC"),
         ("A.Halal","B.Nisab","C.Zakat","D.Ghani"),
         ("A.Equality","B.Production","C.Profit","D.Resources"),
         ("A.Karl Marx","B.Albert Einstein","C.Adam Smith","D.None"),
         ("A.1","B.3","C.2","D.4"))
answers=("A","B","C","A","D")
guesses=[]
score=0
question_num=0
for question in questions:
    print("--------------------")
    print(question) 
    for option in options[question_num]:
        print(option)
    guess=input("Enter (A,B,C,D)").upper()
    guesses.append(guess)
    if guess== answers[question_num]:
        score+=1
        print("Correct")
    else:
        print("Incorrect")
        print(f"{answers[question_num]} is the correct answer")
    question_num+=1
print("----------")
print(     "RESULTS"     )
print("----------")
print("answers: ",end=" ")
for answer in answers:
    print(answer,end=" ")
print("guesses:",end=" ")
for guess in guesses:
    print(guess,end=" ") 
print()
score=int(score / len(questions)*100)
print(f"Your score is {score}%")
print("Program terminated.")