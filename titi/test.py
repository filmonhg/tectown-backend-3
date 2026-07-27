import random

choices = ("Rock", "Paper", "Scissors")
player = None

computer = random.choice(choices)

while player not in choices:
    player = input("Choose Rock, Paper or Scissors?").strip().capitalize()
    print(f"you typed: {player} the choices are: {choices}")

print("Computer chooses: ", computer)
print("You choose: ", player)

if player == computer: 
    print("It's a tie 😐!")
elif player == "Rock" and computer == "Scissors":
    print("You win 😀!")
elif player == "Paper" and computer == "Rock":
    print("You win 😀!")
elif player == "Scissors" and computer == "Paper":
    print("You win 😀!")
else:
    print("You lose 😒!")