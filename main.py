import random

choices = ["snake", "water", "gun"]

computer = random.choice(choices)

user = input("Choose snake, water or gun: ").lower()

if user not in choices:
    print("Invalid choice")
elif user == computer:
    print("Draw!")
elif (
    (user == "snake" and computer == "water") or
    (user == "water" and computer == "gun") or
    (user == "gun" and computer == "snake")
):
    print("You win!")
else:
    print("Computer wins!")

print("Computer chose:", computer)