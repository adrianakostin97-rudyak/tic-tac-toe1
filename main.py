import random

def play_game():
    game_board = [" "] * 9
    winning_options = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]

    def print_board():
        print(game_board[0], "|", game_board[1], "|", game_board[2])
        print("---------")
        print(game_board[3], "|", game_board[4], "|", game_board[5])
        print("---------")
        print(game_board[6], "|", game_board[7], "|", game_board[8])
        print()

    player1 = input("Enter first player name: ")
    player2 = input("Enter second player name: ")
    symbol1 = input(f"{player1}, choose X or O (or press Enter for random): ").upper()
    if symbol1 not in ("X", "O"):
        symbol1 = random.choice(["X", "O"])
        print(f"{player1} gets symbol: {symbol1}")
    symbol2 = "O" if symbol1 == "X" else "X"
    print(f"{player1} is {symbol1}, {player2} is {symbol2}\n")

    current_player = player1
    current_symbol = symbol1

    def check_winner():
        for a, b, c in winning_options:
            if game_board[a] == game_board[b] == game_board[c] != " ":
                return True
        return False

    def check_draw():
        return " " not in game_board

    while True:
        print_board()
        while True:
            try:
                move = int(input(f"{current_player} ({current_symbol}), choose a cell (1-9): "))
                if move < 1 or move > 9:
                    print("Number must be between 1 and 9.")
                    continue
                if game_board[move - 1] != " ":
                    print("That cell is already taken. Try again.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")

        game_board[move - 1] = current_symbol

        if check_winner():
            print_board()
            print(f"{current_player} wins!")
            break

        if check_draw():
            print_board()
            print("It's a tie!")
            break

        if current_player == player1:
            current_player = player2
            current_symbol = symbol2
        else:
            current_player = player1
            current_symbol = symbol1

    again = input("Do you want to play again? (y/n): ").lower()
    if again in ("y", "yes"):
        print("\nStarting a new game...\n")
        play_game()
    else:
        print("Goodbye!")

if __name__ == "__main__":
    play_game()