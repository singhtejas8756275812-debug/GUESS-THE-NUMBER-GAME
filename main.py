import random
n = random.randint(1,100)
a = -1 #yaha a range ke bahar ki ek value hai 
#kyuki while loop chlne ke liye a defined hona jaruri hai
guesses = 0
while(a!=n):
    a = int(input("guess the no."))
    if(a>n):
        print("lower no. please")
        guesses = guesses + 1
    elif(a<n):
        print("higher no. please")
        guesses = guesses + 1

print(f"you have guessed the no. {n} in {guesses} attempts")
# GAME DEVLOPER HI KEHDE ;)
