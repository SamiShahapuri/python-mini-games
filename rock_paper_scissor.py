import random
# rock paper scissor 


emojis = {
    "r":"🥊",
    "p":"📄",
    "s":"✂️"
}
# choices = ('r','p','s')
choices = tuple(emojis.keys())
while True:
    user_choice = input("rock , paper , scissor? (r/p/s): ").lower()
    if user_choice not in choices:
        print("invalid choice")
        continue
    
    computer_choice = random.choice(choices)  # pick one from tuple

    print(f"you choose {emojis[user_choice]}")
    print(f"computer choose {emojis[computer_choice]}")  

    if user_choice==computer_choice:
        print("tie") 
    elif (
        (user_choice=="r" and computer_choice=="s") or 
        (user_choice=="p" and computer_choice=="r") or 
        (user_choice=="s" and computer_choice=="r")
        ):
        print("you win")
    else:
        print("you loose")
    should_continue = input("continue? (y/n): ").lower()  
    if should_continue=="n":
        break               
