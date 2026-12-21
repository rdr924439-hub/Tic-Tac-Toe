import random
from typing import List, Optional

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6),           # Diagonals
]


def print_board(board: List[str]) -> None:
    print()
    for r in range(3):
        row = [
            board[3 * r + c] if board[3 * r + c] != " " else str(3 * r + c + 1)
            for c in range(3)
        ]
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if r < 2:
            print("---+---+---")
    print()


def check_winner(board: List[str]) -> Optional[str]:
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "DRAW"
    return None


def minimax(
    board: List[str],
    depth: int,
    is_maximizing: bool,
    ai_mark: str,
    human_mark: str,
    alpha: int = -100,
    beta: int = 100,
) -> int:
    winner = check_winner(board)
    if winner == ai_mark:
        return 10 - depth
    if winner == human_mark:
        return depth - 10
    if winner == "DRAW":
        return 0

    if is_maximizing:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = ai_mark
                score = minimax(board, depth + 1, False, ai_mark, human_mark, alpha, beta)
                board[i] = " "
                best = max(best, score)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = human_mark
                score = minimax(board, depth + 1, True, ai_mark, human_mark, alpha, beta)
                board[i] = " "
                best = min(best, score)
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def get_ai_move(board: List[str], ai_mark: str, human_mark: str, difficulty: str) -> int:
    available = [i for i in range(9) if board[i] == " "]

    if difficulty == "easy":
        return random.choice(available)

    # Unbeatable mode (Minimax with alpha-beta pruning)
    # Slight optimization: if board is completely empty, pick a corner or center
    if len(available) == 9:
        return random.choice([0, 2, 4, 6, 8])

    best_score = -100
    best_move = available[0]
    for move in available:
        board[move] = ai_mark
        score = minimax(board, 0, False, ai_mark, human_mark)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move
    return best_move


def get_human_move(board: List[str]) -> int:
    while True:
        raw = input("Choose a position (1-9): ").strip()
        if not raw.isdigit():
            print("Please enter a number from 1 to 9.")
            continue
        pos = int(raw) - 1
        if pos < 0 or pos > 8:
            print("Position must be between 1 and 9.")
            continue
        if board[pos] != " ":
            print("That spot is already taken. Try again.")
            continue
        return pos


def play_game() -> None:
    print("=== Single-Player Tic-Tac-Toe ===")

    while True:
        mark = input("Play as X or O? (X goes first): ").strip().upper()
        if mark in ("X", "O"):
            break
        print("Invalid choice. Enter X or O.")

    human_mark = mark
    ai_mark = "O" if human_mark == "X" else "X"

    while True:
        diff = input("Select difficulty (easy / hard): ").strip().lower()
        if diff in ("easy", "hard"):
            break
        print("Invalid choice. Enter 'easy' or 'hard'.")

    board = [" "] * 9
    current_turn = "X"

    print_board(board)

    while True:
        if current_turn == human_mark:
            move = get_human_move(board)
            board[move] = human_mark
        else:
            print(f"Computer ({ai_mark}) is thinking...")
            move = get_ai_move(board, ai_mark, human_mark, diff)
            board[move] = ai_mark

        print_board(board)

        result = check_winner(board)
        if result is not None:
            if result == "DRAW":
                print("It's a draw!")
            elif result == human_mark:
                print("You win! Nice game.")
            else:
                print("Computer wins!")
            break

        current_turn = ai_mark if current_turn == human_mark else human_mark


if __name__ == "__main__":
    play_game()