import random

print("WELCOME TO ROCK PAPER SCISSOR!")

print("1. Rock")
print("2. Paper")
print("3. Scissor")

choice = int(input("Enter your choice: "))

comp_choice = random.randint(1, 3)

print("Your choice:", choice)
print("Computer choice:", comp_choice)

if choice == comp_choice:
    print("Draw!")

elif choice == 1 and comp_choice == 3:
    print("You win! Rock beats Scissor.")

elif choice == 2 and comp_choice == 1:
    print("You win! Paper beats Rock.")

elif choice == 3 and comp_choice == 2:
    print("You win! Scissor beats Paper.")

else:
    print("Computer wins!")










