import random

secret = random.randint(1,100)  #multiple conditions 
attempts = 0
guess = None
print("Guess the number between 1 and 100")

while guess != secret:
    guess = int(input("Enter your guessed number"))
    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high!")

print("Correct ! you guessed")



score = 0 
guess = input("Enter your head or tail '(h/t)'")

while guess == random.choice(['h','t']):
    score += 1 
    print("Correct",score)
    guess = input("Head or tails? (h/t)")
print("Wrong ! game over","final score",score)

#html,css,javascript code