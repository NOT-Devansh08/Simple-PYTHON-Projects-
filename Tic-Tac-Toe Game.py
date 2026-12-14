board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

def check_winner(player):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Columns
        (0, 4, 8), (2, 4, 6)             # Diagonals
    ]
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

current_player = "X"
turns = 0

print_board()

while turns < 9:
    move = input(f"\nPlayer {current_player}, choose a position (1-9): ")

    # Validate input is a number between 1 and 9
    if not move.isdigit() or not (1 <= int(move) <= 9):
        print("Invalid input! Please enter a number from 1 to 9.")
        continue

    pos = int(move) - 1

    # Prevent overwriting a taken spot without losing the turn
    if board[pos] in ["X", "O"]:
        print("Spot already taken! Try again.")
        continue

    board[pos] = current_player
    turns += 1
    print_board()

    if check_winner(current_player):
        print(f"\nPlayer {current_player} wins!")
        break

    # Switch turns between X and O
    current_player = "O" if current_player == "X" else "X"
else:
    print("\nIt's a tie!")
