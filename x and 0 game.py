#!/usr/bin/env python3
import math

EMPTY = " "
HUMAN = "X"
AI = "O"

WIN_LINES = [
    (0,1,2), (3,4,5), (6,7,8),  # rows
    (0,3,6), (1,4,7), (2,5,8),  # cols
    (0,4,8), (2,4,6)            # diagonals
]

def print_board(board):
    print()
    for r in range(3):
        row = " | ".join(board[3*r:3*r+3])
        print(f" {row} ")
        if r < 2:
            print("---+---+---")
    print()

def winner(board):
    for a,b,c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    if EMPTY not in board:
        return "Draw"
    return None

def available_moves(board):
    return [i for i, v in enumerate(board) if v == EMPTY]

def minimax(board, player):
    win = winner(board)
    if win == AI:
        return {"score": 1}
    if win == HUMAN:
        return {"score": -1}
    if win == "Draw":
        return {"score": 0}

    moves = []
    for idx in available_moves(board):
        board[idx] = player
        result = minimax(board, HUMAN if player == AI else AI)
        moves.append({"index": idx, "score": result["score"]})
        board[idx] = EMPTY

    if player == AI:
        # maximize
        best = max(moves, key=lambda m: m["score"])
    else:
        # minimize
        best = min(moves, key=lambda m: m["score"])
    return best

def ai_move(board):
    if len(available_moves(board)) == 9:
        return 4  # take center as first move
    m = minimax(board, AI)
    return m["index"]

def human_move(board):
    while True:
        try:
            s = input("Enter move (1-9) or 'q' to quit: ").strip()
            if s.lower() == 'q':
                print("Goodbye.")
                exit(0)
            pos = int(s) - 1
            if pos < 0 or pos > 8:
                print("Choose a number 1-9.")
                continue
            if board[pos] != EMPTY:
                print("Square already taken.")
                continue
            return pos
        except ValueError:
            print("Invalid input.")

def choose_first():
    while True:
        c = input("Play first? (y/n): ").strip().lower()
        if c in ("y","yes"):
            return HUMAN
        if c in ("n","no"):
            return AI
        print("Enter y or n.")

def main():
    print("Tic-Tac-Toe: You are X, AI is O.")
    board = [EMPTY]*9
    turn = choose_first()
    print_board(board)

    while True:
        if turn == HUMAN:
            pos = human_move(board)
            board[pos] = HUMAN
        else:
            pos = ai_move(board)
            board[pos] = AI
            print(f"AI plays at {pos+1}")

        print_board(board)
        w = winner(board)
        if w:
            if w == "Draw":
                print("It's a draw.")
            elif w == HUMAN:
                print("You win! Congratulations.")
            else:
                print("AI wins. Try again.")
            break
        turn = HUMAN if turn == AI else AI

if __name__ == "__main__":
    main()


