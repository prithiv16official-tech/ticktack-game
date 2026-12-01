import os


# Display the game board
def draw_board(spots):
    print()
    print("| " + spots[1] + " | " + spots[2] + " | " + spots[3] + " |")
    print("-------------")
    print("| " + spots[4] + " | " + spots[5] + " | " + spots[6] + " |")
    print("-------------")
    print("| " + spots[7] + " | " + spots[8] + " | " + spots[9] + " |")
    print()


# Check if a player has won
def check_for_win(spots, player):
    win_positions = [
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9),
        (1, 4, 7),
        (2, 5, 8),
        (3, 6, 9),
        (1, 5, 9),
        (3, 5, 7)
    ]

    for position in win_positions:
        if (spots[position[0]] == player and
            spots[position[1]] == player and
            spots[position[2]] == player):
            return True

    return False


# Create the board
spots = {
    1: "1", 2: "2", 3: "3",
    4: "4", 5: "5", 6: "6",
    7: "7", 8: "8", 9: "9"
}

playing = True
turn = 0


# Game loop
while playing:

    # Clear the screen
    os.system("cls" if os.name == "nt" else "clear")

    # Draw the board
    draw_board(spots)

    # Decide which player is playing
    player = "X" if turn % 2 == 0 else "O"

    print("Player " + player + "'s turn")
    choice = input("Pick a spot (1-9) or press q to quit: ")

    # Quit the game
    if choice.lower() == "q":
        playing = False
        break

    # Check if input is a number
    if not choice.isdigit():
        print("Invalid input! Please enter a number.")
        input("Press Enter to continue...")
        continue

    choice = int(choice)

    # Check if the spot is valid
    if choice < 1 or choice > 9:
        print("Invalid spot! Choose between 1 and 9.")
        input("Press Enter to continue...")
        continue

    # Check if the spot is already taken
    if spots[choice] in ["X", "O"]:
        print("Spot already taken! Choose another.")
        input("Press Enter to continue...")
        continue

    # Mark the selected spot
    spots[choice] = player

    # Check for winner
    if check_for_win(spots, player):
        os.system("cls" if os.name == "nt" else "clear")
        draw_board(spots)
        print("Player " + player + " wins! 🎉")
        playing = False
        break

    # Check for draw
    if all(spots[i] in ["X", "O"] for i in range(1, 10)):
        os.system("cls" if os.name == "nt" else "clear")
        draw_board(spots)
        print("It's a Draw!")
        playing = False
        break

    # Change player
    turn += 1