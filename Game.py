def display_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner(board, player):
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False


def check_draw(board):
    return " " not in board


board = [" "] * 9
current_player = "X"

print("=== TIC TAC TOE ===")
print("Positions are numbered from 1 to 9")

while True:
    display_board(board)

    move = input(f"Player {current_player}, enter your move (1-9): ")

    if not move.isdigit():
        print("Please enter a valid number.")
        continue

    move = int(move) - 1

    if move < 0 or move > 8:
        print("Choose a position between 1 and 9.")
        continue

    if board[move] != " ":
        print("That position is already taken.")
        continue

    board[move] = current_player

    if check_winner(board, current_player):
        display_board(board)
        print(f"Player {current_player} wins!")
        break

    if check_draw(board):
        display_board(board)
        print("It's a draw!")
        break

    current_player = "O" if current_player == "X" else "X"
