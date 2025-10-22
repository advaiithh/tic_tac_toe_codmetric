import math

HUMAN = 'X'
AI = 'O'
EMPTY = ' '

def print_board(board):
    print()
    for i in range(0, 9, 3):
        row = ' | '.join(board[i:i+3])
        print(f" {row} ")
        if i < 6:
            print("---|---|---")
    print()

def is_winner(brd, player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(brd[i] == player for i in combo) for combo in win_combos)

def is_board_full(brd):
    return all(cell != EMPTY for cell in brd)

def get_available_moves(brd):
    return [i for i in range(9) if brd[i] == EMPTY]

def minimax(brd, depth, is_maximizing):
    if is_winner(brd, AI):
        return 1
    elif is_winner(brd, HUMAN):
        return -1
    elif is_board_full(brd):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in get_available_moves(brd):
            brd[move] = AI
            score = minimax(brd, depth + 1, False)
            brd[move] = EMPTY
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in get_available_moves(brd):
            brd[move] = HUMAN
            score = minimax(brd, depth + 1, True)
            brd[move] = EMPTY
            best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -math.inf
    move = None
    for i in get_available_moves(board):
        board[i] = AI
        score = minimax(board, 0, False)
        board[i] = EMPTY
        if score > best_score:
            best_score = score
            move = i
    return move

def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1–9): ")) - 1
            if board[move] == EMPTY:
                return move
            else:
                print("That spot is already taken.")
        except (ValueError, IndexError):
            print("Invalid move. Please enter a number between 1 and 9.")

def play_game():
    board = [EMPTY] * 9
    print_board(board)

    while True:
        human = player_move(board)
        board[human] = HUMAN
        print_board(board)

        if is_winner(board, HUMAN):
            print("🎉 Congratulations! You win!\n")
            return
        if is_board_full(board):
            print("🤝 It's a tie!\n")
            return

        ai = ai_move(board)
        board[ai] = AI
        print("AI moved:")
        print_board(board)

        if is_winner(board, AI):
            print("🤖 AI wins! Better luck next time.\n")
            return
        if is_board_full(board):
            print("🤝 It's a tie!\n")
            return

def main():
    print("Welcome to Tic Tac Toe!")
    print("You are X. The AI is O.")
    print("Positions are numbered 1–9 as follows:")
    print(" 1 | 2 | 3 \n---|---|---\n 4 | 5 | 6 \n---|---|---\n 7 | 8 | 9 \n")

    while True:
        play_game()
        again = input("Do you want to play again? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Thanks for playing! 👋")
            break

if __name__ == "__main__":
    main()
