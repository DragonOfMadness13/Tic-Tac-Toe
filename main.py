def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_draw(board):
    return all(cell in ['X', 'O'] for cell in board)

def main():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("Welcome to Tic Tac Toe!")
    print_board(board)

    while True:  # loop until game ends
        try:
            move = int(input(f"Player {current_player}, choose a position (1-9): ")) - 1
            if board[move] in ['X', 'O']:
                print("That position is already taken. Try again.")
                continue
            board[move] = current_player
            print_board(board)

            if check_winner(board, current_player):
                print(f"Player {current_player} wins!")
                break
            elif is_draw(board):
                print("It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"
        except (ValueError, IndexError):
            print("Invalid input. Please enter a number between 1 and 9.")

if __name__ == "__main__":
    main()
