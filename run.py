def possible_moves(board,token):
    op_dict = {"o" : "x", "x":"o"}
    op_token = op_dict[token]
    directions = [1,10,9,11]
    possible_moves = []
    for index,tile in enumerate(board):
        if tile != ".":
            continue
        for direction in directions:
            move_index = index + direction
            op_move_index = index - direction
            pos = 0
            neg = 0
            while board[move_index]==op_token or board[op_move_index] == op_token:
                if board[move_index] == op_token:
                    pos += 1
                    move_index += direction

                if board[op_move_index] == op_token:
                    neg += 1
                    op_move_index -= direction

                if board[move_index]==token and pos > 0:
                    # if(index == 52):
                    #     print("+")
                    #     print(move_index)
                    possible_moves.append(index)
                    break
                elif board[op_move_index]==token and neg > 0:
                    # if(index == 52):
                    #     print("-")
                    #     print(op_move_index)
                    possible_moves.append(index)
                    break  
            else:
                continue
            break
    return possible_moves
def make_move(board,token,index):
    board = list(board)
    board[index] = token
    op_dict = {"o" : "x", "x":"o"}
    op_token = op_dict[token]
    moves_to_make = []
    directions = [1,-1,10,-10,9,-9,11,-11]
    for direction in directions:
        move_index = index + direction
        tempboard = []
        while board[move_index]==op_token:
            tempboard.append(move_index)
            move_index += direction
            if board[move_index]==token:
                moves_to_make = moves_to_make + tempboard
                break
    for move in moves_to_make:
        board[move] = token
    return "".join(board)

import sys
import subprocess

time_limit = 2   # Time limit per turn in seconds.  Set to None for no time limit.
# p1, p2 = sys.argv[1], sys.argv[2]   # Uncomment to use command line arguments.
p2 = "oth_random_import.py"
p1 = "OTHELLO.py"
#p1 = "1 van Rheenen Anthony RedOthello - Anthony Van Rheenen (Student) (1).py"
#p2 = "oth_corners_unpredictable_import.py"
players = [p1, p2]


def what_next(board, current_player):
    if board.count(".") == 0:
        return -1  # -1 is game over
    if len(possible_moves(board, "xo"[current_player])) > 0:
        return 1  # current player takes a turn
    if len(possible_moves(board, "xo"[1-current_player])) > 0:
        return 0  # other player gets a turn
    return -1  # -1 is game over here too; only will get here if both players are stuck


def winner(board):
    x = board.count("x")
    o = board.count("o")
    if x > o:
        return 0  # x wins
    if o > x:
        return 1  # o wins
    return -1  # -1 is a tie


def nicely_print(board):
    board_rows = [board[x:x + 10] for x in range(0, 100, 10)]
    for row in board_rows:
        print(" ".join(list(row)))


def run_game(players):
    board = "???????????........??........??........??...ox...??...xo...??........??........??........???????????"
    turn = 0
    move_tracker = []  # This will track a list of moves...
    board_state_tracker = []  # ...and a list of board states as the game progresses.  Feel free to modify and add more!
    print("Beginning game. ", players[0], "is x, and", players[1], "is o.")
    while True:
        print()
        print("Current board:")
        print(board)
        nicely_print(board)
        status = what_next(board, turn)
        if status == -1:
            win = winner(board)
            if win == -1:
                print("It's a tie!")
            else:
                print(players[win], "playing as", "xo"[win], "wi   ns the game!")
                win_count = board.count("xo"[win])
                lose_count = board.count("xo"[1-win])
                print(players[win], "took", str(win_count/(win_count+lose_count)*100) + "%", "of the played tokens!")
            return win, move_tracker, board_state_tracker
        print("Next player:", players[turn], "playing as", "xo"[turn])
        if status == 0:
            turn = 1 - turn
            print("Current player has no valid moves and must skip.")
            move_tracker.append(-1)
            board_state_tracker.append(board)
            continue
        print(players[turn], "is starting their turn.")
        options = possible_moves(board, "xo"[turn])
        print("Available moves are:", options)
        try:
            args = [sys.executable, "-u", players[turn], board, "xo"[turn]]
            stream = subprocess.run(args, capture_output=True, text=True, timeout=time_limit)
            outs = stream.stdout  # This will happen if the subprocess ends itself within the time limit.
            errs = stream.stderr
            print("Turn ended in less than time limit.")
        except subprocess.TimeoutExpired as timeErr:
            outs = timeErr.stdout
            errs = timeErr.stderr
            print("Turn killed after time limit.")
        if len(errs) > 0:
            print("Error message from", players[turn] + ":")
            print(errs)
            print()
            print("Attempting to continue play.")
        outputs = outs.strip().split("\n")
        try:
            move = int(outputs[-1])
        except:
            print("The last printed text from", players[turn], "is not an integer, so no move was captured.")
            print("For debugging, current board is:", board)
            print("This is the output given by the script:")
            print()
            print("This game is over; no victor.")
            return None, move_tracker, board_state_tracker
        if move not in options:
            print("Captured move", move, "is not a valid location to play.")
            print("For debugging, current board is:", board)
            print("This is the output given by the script:")
            print(outs)
            print()
            print("This game is over; no victor.")
            return None, move_tracker, board_state_tracker
        print("Player script's output with newlines removed:")
        print(outs.replace("\n", " "))
        print(players[turn], "has played at", move)
        board = make_move(board, "xo"[turn], move)
        turn = 1-turn
        move_tracker.append(move)
        board_state_tracker.append(board)
        
run_game(players)