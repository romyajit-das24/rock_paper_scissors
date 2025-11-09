import random

print("Welcome to Rock-paper-scissors game !")
print("Type 'rock','paper' or 'scissors' to play")
print("Type 'exit' to quit the game")

choices = ['Rock', 'paper', 'scissors']
user_scores = 0
computer_scores = 0

while True:
    user_choice = input("Enter your choice: ").lower()

    if user_choice == 'exit':
        print("Your Final Score : ")
        print(f"user: {user_scores} | computer: {computer_scores}")
        print("Thanks for playing!")
        break

    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice! please choose rock, paper or scissors")
        continue

    computer_choice = random.choice(choices).lower()
    print(f"computer_choice: {computer_choice}")

    if user_choice == computer_choice:
        print("It is a Tie!")

    elif (
        (user_choice == 'rock' and computer_choice == 'scissors') or
        (user_choice == 'paper' and computer_choice == 'rock') or
        (user_choice == 'scissors' and computer_choice == 'paper') 
    ):
        print("You Wins the round!")
        user_scores += 1

    else:
        print("Computer wins the round!")
        computer_scores += 1

    