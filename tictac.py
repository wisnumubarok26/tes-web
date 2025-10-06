def print_board(board):
    for row in board:
        print(" | ".join(row)) 
        print("-" * 9)

def check_winner(board, symbol):
    # Check rows and columns
    for i in range(3):
        if all([cell == symbol for cell in board[i]]) or \
        all([board[j][i] == symbol for j in range(3)]):
            return True
    # Check diagonals
    if all([board[i][i] == symbol for i in range(3)]) or \
       all([board[i][2 - i] == symbol for i in range(3)]):
        return True
    return False

def is_draw(board):
    return all(cell != " " for row in board for cell in row)

def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    
    # Input nama pemain
    player1 = input("Enter name for Player 1 (X): ")
    player2 = input("Enter name for Player 2 (O): ")
    
    current_player = player1
    current_symbol = "X"
    
    print("\n Welcome to Tic-Tac-Toe!")
    print_board(board)

    while True:
        print(f"\n{current_player}'s turn ({current_symbol})")
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))
        except ValueError:
            print(" Please enter valid numbers.")
            continue

        if row not in range(3) or col not in range(3):
            print(" Invalid position. Use numbers 0 to 2.")
            continue

        if board[row][col] != " ":
            print(" That cell is already taken. Try another.")
            continue

        board[row][col] = current_symbol
        print_board(board)

        if check_winner(board, current_symbol):
            print(f"\n🏆 Congratulations, {current_player} wins!")
            break

        if is_draw(board):
            print("\n It's a draw!")
            break

        # Switch players
        if current_player == player1:
            current_player = player2
            current_symbol = "O"
        else:
            current_player = player1
            current_symbol = "X"

# run
play_game()
