def create_board() -> list[str]:
    return [" " for _ in range(9)]


def print_board(board: list[str]) -> None:
    print()
    for row in range(3):
        start = row * 3
        print(f" {board[start]} | {board[start + 1]} | {board[start + 2]} ")
        if row < 2:
            print("---+---+---")
    print()


def get_winner(board: list[str]) -> str | None:
    winning_lines = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    for first, second, third in winning_lines:
        if board[first] != " " and board[first] == board[second] == board[third]:
            return board[first]
    return None


def get_move(board: list[str], player: str) -> int:
    while True:
        choice = input(f"Player {player}, choose a position (1-9): ").strip()

        if not choice.isdigit():
            print("Please enter a number from 1 to 9.")
            continue

        position = int(choice)
        if position < 1 or position > 9:
            print("Please enter a number from 1 to 9.")
            continue

        index = position - 1
        if board[index] != " ":
            print("That position is already taken.")
            continue

        return index


def minimax(board: list[str], is_computer_turn: bool) -> int:
    winner = get_winner(board)
    if winner == "O":
        return 10
    if winner == "X":
        return -10
    if " " not in board:
        return 0

    if is_computer_turn:
        best_score = -11
        for index, value in enumerate(board):
            if value == " ":
                board[index] = "O"
                best_score = max(best_score, minimax(board, False))
                board[index] = " "
        return best_score

    best_score = 11
    for index, value in enumerate(board):
        if value == " ":
            board[index] = "X"
            best_score = min(best_score, minimax(board, True))
            board[index] = " "
    return best_score


def get_computer_move(board: list[str]) -> int:
    best_score = -11
    best_move = -1

    for index, value in enumerate(board):
        if value == " ":
            board[index] = "O"
            score = minimax(board, False)
            board[index] = " "

            if score > best_score:
                best_score = score
                best_move = index

    return best_move


def play_game() -> None:
    board = create_board()

    print("Welcome to Tic-Tac-Toe: Player vs Computer!")
    print("You are X. The computer is O.")
    print("Positions are numbered 1 through 9:")
    print_board(["1", "2", "3", "4", "5", "6", "7", "8", "9"])

    while True:
        print_board(board)
        move = get_move(board, "X")
        board[move] = "X"

        winner = get_winner(board)
        if winner:
            print_board(board)
            print("You win!" if winner == "X" else "The computer wins!")
            return

        if " " not in board:
            print_board(board)
            print("It's a draw!")
            return

        print("Computer is choosing...")
        computer_move = get_computer_move(board)
        board[computer_move] = "O"

        winner = get_winner(board)
        if winner:
            print_board(board)
            print("You win!" if winner == "X" else "The computer wins!")
            return

        if " " not in board:
            print_board(board)
            print("It's a draw!")
            return


def main() -> None:
    while True:
        play_game()
        replay = input("Play again? (y/n): ").strip().lower()
        if replay not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
