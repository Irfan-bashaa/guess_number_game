import random 
randomNumber = random.randint(1,100)
a = -1
guess = 0
while(a != randomNumber):
    a = int(input("Guess the number :"))
    if (a > randomNumber):
        print("lower number please")
        guess += 1
    elif(a < randomNumber) :
        print("Higher number please")
    guess += 1
print(f"You guessed the {randomNumber} number in {guess} attemps ")
    
