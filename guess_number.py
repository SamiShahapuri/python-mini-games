import random

number_to_guess = random.randint(1,100)
while True:
    try:
        guess = int(input("Guess the number : "))
        if guess < number_to_guess:
            print("too low!")
        elif guess>number_to_guess:
            print("too high!!")
        else:
            print("congrats!! you guessed the number")
            break
    except ValueError:
        print("Enter a valid number")



    
