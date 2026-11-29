# Tic-Tac-Toe using Functions

def display_board(board):
    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])


def check_winner(board, player):
    # Check rows
    if (board[0] == board[1] == board[2] == player or
        board[3] == board[4] == board[5] == player or
        board[6] == board[7] == board[8] == player):
        return True

    # Check columns
    if (board[0] == board[3] == board[6] == player or
        board[1] == board[4] == board[7] == player or
        board[2] == board[5] == board[8] == player):
        return True

    # Check diagonals
    if (board[0] == board[4] == board[8] == player or
        board[2] == board[4] == board[6] == player):
        return True

    return False


def check_draw(board):
    return " " not in board


def play_game():
    board = [" "] * 9
    player = "X"

    while True:
        display_board(board)

        position = int(input("Player " + player + ", enter position (1-9): "))

        if position < 1 or position > 9:
            print("Enter a number between 1 and 9.")
            continue

        if board[position - 1] != " ":
            print("Position already occupied!")
            continue

        board[position - 1] = player

        if check_winner(board, player):
            display_board(board)
            print("Player", player, "wins!")
            break

        if check_draw(board):
            display_board(board)
            print("Game is a draw!")
            break

        player = "O" if player == "X" else "X"


# Vacuum Cleaner Agent

def vacuum_cleaner():
    room_A = "DIRTY"
    room_B = "DIRTY"
    current_position = "A"

    while room_A == "DIRTY" or room_B == "DIRTY":
        # If current room is dirty, clean it
        if current_position == "A" and room_A == "DIRTY":
            print("Room A is dirty")
            print("Sucking dirt from Room A")
            room_A = "CLEAN"

        elif current_position == "B" and room_B == "DIRTY":
            print("Room B is dirty")
            print("Sucking dirt from Room B")
            room_B = "CLEAN"

        # If current room is clean, move to the other room
        elif current_position == "A":
            if room_B == "DIRTY":
                print("Room A is clean")
                print("Moving to Room B")
                current_position = "B"

        elif current_position == "B":
            if room_A == "DIRTY":
                print("Room B is clean")
                print("Moving to Room A")
                current_position = "A"

        print("Room A:", room_A)
        print("Room B:", room_B)
        print()

    print("Both rooms are clean")
    print("Goal Achieved!")


# Main Menu
while True:
    print("\n--- Week 1 Programs ---")
    print("1. Tic-Tac-Toe")
    print("2. Vacuum Cleaner Agent")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        play_game()
    elif choice == "2":
        vacuum_cleaner()
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")
