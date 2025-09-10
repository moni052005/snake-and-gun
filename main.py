import random

choices = {"s": "Snake", "w": "Water", "g": "Gun"}
win_rules = {
    "s": "w",  
    "w": "g",  
    "g": "s" 
}
computer = random.choice(list(choices.keys()))
user = input("Enter your choice (s for Snake, w for Water, g for Gun): ").lower()

if user not in choices:
    print("Invalid input! Please enter 's', 'w', or 'g'.")
else:
    print(f"You chose {choices[user]}")
    print(f"Computer chose {choices[computer]}")

    if user == computer:
        print("It's a Draw!")
    elif win_rules[user] == computer:
        print("You Win!! 🎉")
    else:
        print("Computer Wins!! 💻")
