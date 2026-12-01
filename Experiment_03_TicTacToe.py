def initialize_board():
    return [["-" for _ in range(3)] for _ in range(3)]

def display_board(board):
    for row in board:
        print(" ".join(row))
    print()

def check_win(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def check_draw(board):
    return all(cell != "-" for row in board for cell in row)

def player_move(board, player):
    while True:
        try:
            row, col = map(int, input(
                f"Player {player}, enter row and column (1-3 1-3): "
            ).split())
            if row not in range(1, 4) or col not in range(1, 4):
                print("Enter numbers between 1 and 3.")
            elif board[row-1][col-1] != "-":
                print("Position already occupied.")
            else:
                board[row-1][col-1] = player
                return
        except ValueError:
            print("Invalid input. Example: 2 3")

def play_tic_tac_toe():
    board = initialize_board()
    current_player = "X"
    while True:
        display_board(board)
        player_move(board, current_player)
        if check_win(board, current_player):
            display_board(board)
            print(f"Player {current_player} wins!")
            break
        if check_draw(board):
            display_board(board)
            print("It's a draw!")
            break
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    play_tic_tac_toe()
