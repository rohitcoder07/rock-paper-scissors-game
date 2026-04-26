import random

# Function to display choices
def show_choice(choice):
    if choice == 0:
        return "Rock"
    elif choice == 1:
        return "Paper"
    else:
        return "Scissors"

# Function to decide winner
def decide_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "Draw"
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        return "User"
    else:
        return "Computer"

# Main program (menu driven)
def main():
    user_score = 0
    computer_score = 0

    while True:
        print("\n--- Stone Paper Scissors Game ---")
        print("1. Play Game")
        print("2. View Score")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                user_choice = int(input("Enter your Choice: Type 0 for Rock, 1 for Paper, 2 for Scissors: "))

                if user_choice < 0 or user_choice > 2:
                    print("Invalid number! You lose this round.")
                    computer_score += 1
                    continue

                computer_choice = random.randint(0, 2)

                print("You chose:", show_choice(user_choice))
                print("Computer chose:", show_choice(computer_choice))

                result = decide_winner(user_choice, computer_choice)

                if result == "Draw":
                    print("It's a Draw!")
                elif result == "User":
                    print("You Win!")
                    user_score += 1
                else:
                    print("Computer Wins!")
                    computer_score += 1

            except ValueError:
                print("Invalid input! Enter numbers only.")

        elif choice == "2":
            print(f"\nScore -> You: {user_score} | Computer: {computer_score}")

        elif choice == "3":
            print("Exiting game... धन्यवाद 🙌")
            break

        else:
            print("Invalid menu choice!")

# Run program
main()