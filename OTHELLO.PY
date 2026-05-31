import sys
import numpy as np

def print_board(string):
    #print([ row for i in range(n) for row in string[:n:] ])
    rowString = ""
    for index,s in enumerate(string):
        rowString += " " + s
        #rowString += s
        if (index+1)%10 == 0:
            print(rowString)
            rowString = ""
indexses_table = {}
def find_indexses(board,token):
    if (board,token) in indexses_table:
        return indexses_table[(board,token)]
    op_dict = {"o" : "x", "x":"o"}
    op_token = op_dict[token]
    directions = [1,-1,10,-10,9,-9,11,-11]
    possible_moves = []
    for index,tile in enumerate(board):
        if tile != ".":
            continue
        for direction in directions:
            move_index = index + direction
            while board[move_index]==op_token:
                move_index += direction
                if board[move_index]==token:
                    possible_moves.append(index)
                    break
            else:
                continue
            break
    indexses_table[(board,token)] = possible_moves
    return possible_moves
make_moves_table = {}
def make_move(board,index,token):
    key = (board,index,token)
    if key in make_moves_table:
        return make_moves_table[key]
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
    make_moves_table[key] = "".join(board)
    return make_moves_table[key]
def game_end(board):
    if board.count(".") == 0:
        return True
    if board.count("x") == 0:
        return True
    if board.count("o") == 0:
        return True
    Xmoves = find_indexses(board,"x")
    if len(Xmoves) > 0:
        return False
    Omoves = find_indexses(board,"o")
    if len(Omoves) == 0 and len(Xmoves) == 0:
        return True
    return False
score_table = {}

def score_equalizer(x_score,o_score):
    if x_score+o_score != 0:
        return (x_score-o_score)
    return 0

corners = set([11, 18, 88, 81])
directions = [1,10,9,11]
adj_corners = {21:11, 22:11, 12:11, 17:18, 27:18, 28:18, 78:88, 77:88, 87:88, 82:81, 72:81, 71:81 }
diagonals = set([22,27,77,72])
killer_moves = {}


score_table = {}
p0 = [11,21,31,41,22,32,42,33,43,44]
p1 = [11,12,13,14,22,23,24,33,34,44]
p2 = [18,17,16,15,27,26,25,36,35,45]
p3 = [18,28,38,48,27,37,47,36,46,45]
p4 = [88,78,68,58,77,67,57,66,56,55]
p5 = [88,87,86,85,77,76,75,66,65,55]
p6 = [81,82,83,84,72,73,74,63,64,54]
p7 = [81,71,61,51,72,62,52,63,53,54]
def parce_board(board):
    massive_board = p0 + p1 + p2 + p3 + p4 + p5 + p6 + p7
    parsed_board = []
    key = {"x":1, "o":-1, ".":0}
    for i in massive_board:
        parsed_board.append([ key[board[i]] ])
    return np.array(parsed_board)

def load_data(i):
    loaded_data = np.load("neural_network" + str(i) + "_Weights1_.npz", allow_pickle=True)
    w1 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]
    loaded_data = np.load("neural_network" + str(i) + "_Biases1_.npz", allow_pickle=True)
    b1 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]

    loaded_data = np.load("neural_network" + str(i) + "_Weights2_.npz", allow_pickle=True)
    w2 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]
    loaded_data = np.load("neural_network" + str(i) + "_Biases2_.npz", allow_pickle=True)
    b2 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]

    loaded_data = np.load("neural_network" + str(i) + "_Weights3_.npz", allow_pickle=True)
    w3 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]
    loaded_data = np.load("neural_network" + str(i) + "_Biases3_.npz", allow_pickle=True)
    b3 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"]]

    return [(w1, b1), (w2, b2), (w3,b3)]

nns = load_data(11000) 

def sigmoid(X):
   return 1/(1+np.exp(-X))

def sigmoid_prime(x):
    return sigmoid(x)*(1-sigmoid(x))

def squash(X):
    return (2/(1+np.exp(-X))) - 1
def sqash_prime(X):
    return 2*sigmoid(X)*(1-sigmoid(X))

def step(X):
    return np.heaviside(X, 0)

def network(A, weights, biases, input):
    a = []
    a.append(input)
    n = len(weights)
    for i in range(1,n):
        a.append(A(np.add(np.dot(weights[i], a[i-1]), biases[i])))
    return a[n-1]

def error(true, predicted):
    return np.sum(np.square(np.subtract(true, predicted)))/2


def score(board,debug):
    index = 0
    if  40 > board.count("x") + board.count("o") > 20 :
        index = 1 
    elif board.count("x") + board.count("o") > 40:
        index = 2

    weights, biases = nns[index]
    parced_board = parce_board(board)
    x_move = len(find_indexses(board, "x"))
    o_move = len(find_indexses(board, "o"))
    move_score = 0
    if (x_move+o_move) != 0:
        move_score = (x_move-o_move)/(x_move+o_move)

    return network(squash, weights, biases, parced_board)[0,0]

def score_end(board):
    Xtiles = board.count("x")
    Otiles = board.count("o")
    return (Xtiles-Otiles)*99999999

Move_table = {}
transposition_table = {}
orderMoves_table = {}   

def orderMoves(board, token):
    my_moves = find_indexses(board, token)
    my_moves_dict = {i: score(make_move(board, i, token), False) for i in my_moves}
    if token == "x":
        my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1], reverse=True))
    else:
        my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1]))
    return list(my_sorted_moves)

edges = set([11,12,13,14,15,16,17,18,11,21,31,41,51,61,71,81,18,28,38,48,58,68,78,88,81,82,83,84,85,86,87,88])

x_squares = {22:11,27:18,77:88,72:81}
best_prev_move = {}
refutation_table = {}
def score_move(board,token,move):
    score = 0
    token_val = -1 if token == "o" else 1
    key = (board,token_val)
    if move in refutation_table:
        score += refutation_table[move]*4
    if move in [11,18,88,81]:
        score += 100
    elif move in edges:
        score += 30
    if move in x_squares:
        score -= 1000
    if key in transposition_table and move == transposition_table[key]["best move"]:
        score += 10000000
    return score


def new_order(board,token):
   my_moves = find_indexses(board, token) 
   my_moves_dict = {i: score_move(board,token,i) for i in my_moves} 
   my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1], reverse=True))
   return list(my_sorted_moves)
init_count = 0
def pvs(board,depth,token,a,b,f,first_depth, prev_move):
    global Global_node_count, init_count
    Global_node_count += 1

    token_key = {-1:"o",1:"x"}
    token_val = token_key[token]
    
    board_key = (board,token)

    if board_key in transposition_table and depth != first_depth:
        entry = transposition_table[board_key]
        if entry["depth"] >= depth:
            if entry["flag"] == "exact":
                return entry["value"]
            elif entry["flag"] == "lowerbound":
                a = max(a, entry["value"])
            elif entry["flag"] == "upperbound":
                b = min(b, entry["value"])
            if a >= b:
                return entry["value"]
    
    
    if game_end(board):
        returning_value = token * score_end(board)
        if returning_value <= a:
            flag = "lowerbound"
        elif returning_value >= b:
            flag = "upperbound"
        else:
            flag = "exact"
        transposition_table[board_key] = {"value": returning_value, "depth": depth, "flag": flag, "best move": -1}
        return returning_value
    
    if depth == 0:
        returning_value = token*score(board,False)
        if returning_value <= a:
            flag = "lowerbound"
        elif returning_value >= b:
            flag = "upperbound"
        else:
            flag = "exact"
        transposition_table[board_key] = {"value": returning_value, "depth": depth, "flag": flag,  "best move": -1}
        return returning_value
    # if depth == 6 and f == "zw":
    #     eq_a = 0.873
    #     eq_b = -69.6
    #     std = 41.724
    #     T = 1.5
    #     bound = round((T*std+b-eq_b)/a)
    #     if pvs(board,3,token,bound-1,bound,f,first_depth,prev_move) >= bound:
    #         return b
    #     bound = round((T*std+a-eq_b)/a)
    #     if pvs(board,3,token,bound,bound+1,f,first_depth,prev_move) <= bound:
    #         return a
        
    children = new_order(board,token_val)

    if prev_move not in refutation_table:
        refutation_table[prev_move] = -len(children)


    if len(children) == 0:
        return -pvs(board, depth, -token, -b, -a,f,first_depth, prev_move)
    value = float('-inf')
    
    killer_move = killer_moves.get((depth, board_key), None)
    if killer_move:
        children.insert(0, killer_move)
    
    best_move = -1

    for moves in children:
        boards = make_move(board,moves,token_val)
        # board = make_move(board,moves,token_val)
        if boards.count(".") > 20 and moves in x_squares and len(children) > 4:
            continue
        if f == "ab":
            new_value = -pvs(boards,depth-1,-token,-b,-a,"ab",first_depth, moves)
            if new_value > value:
                best_move = moves
                value = new_value
        else:
            new_value = -pvs(boards,depth-1,-token,-a-1,-a,"zw",first_depth, moves)
            if a < new_value < b:
                new_value = -pvs(boards,depth-1,-token,-b,-a,"ab",first_depth, moves)
                if new_value > value:
                    best_move = moves
                    value = new_value
            elif new_value > value:
                best_move = moves
                value = new_value
        a = max(a,value)
        if a >= b:
            killer_moves[(depth, board_key)] = moves
            break
    if value <= a:
        flag = "lowerbound"
    elif value >= b:
        flag = "upperbound"
    else:
        flag = "exact"

    transposition_table[board_key] = {"value": value, "depth": depth, "flag": flag, "best move": best_move}
    return a


hashTable = {0:-1}
def find_next_move(board,token,depth):
    global Global_node_count, init_count
    Global_node_count = 0
    init_count = board.count(".")
    token_keys = {"x":1,"o":-1}
    token_key = token_keys[token]
    
    if hashTable[0] == -1:
        allMoves = orderMoves(board,token)
        for move in allMoves:
            firstMove = move
            break
    else:
        firstMove = hashTable[0]
        allMoves = orderMoves(board,token)
        
    alpha = -99999999999999999999999
    beta = 9999999999999999999999999
    all_evals = {}
    
    #eval_previous_variation
    bestMove = firstMove
    bestEval = -pvs(make_move(board,firstMove,token),depth-1,-token_key, -beta,-alpha,"ab",depth-1, firstMove)
    alpha = max(alpha,bestEval)
    all_evals[bestMove] = bestEval

    
    #rest of moves
    for move in allMoves:
        if move == firstMove:
            continue
        new_board = make_move(board,move,token)    
        evalMove = -pvs(new_board,depth-1,-token_key, -alpha-1,-alpha,"zw",depth-1, move)
        if alpha < evalMove < beta:
            evalMove = -pvs(new_board,depth-1,-token_key, -beta,-alpha,"ab",depth-1, move)
            if evalMove > bestEval:
                bestMove = move
                bestEval = evalMove
        all_evals[move] = evalMove
        alpha = max(alpha, evalMove)   

    # # print(all_evals)
    print(bestEval, bestMove, depth, Global_node_count)
    # print("Depth: ", depth, "nodes searched: ", Global_node_count)
    hashTable[0] = bestMove
    return bestMove

# board = "..xxox*.x*xxoo**xxooooooxxxxooooxxooxxooxoooxoo*xoooox**.xxxxxx."

# new_b = "??????????"
# r = ""
# for b in board:
#     if b == "*":
#         r += "."
#     else:
#         r += b
#     if len(r) == 8:
#         new_b += "?" + r + "?"
#         r = ""
# new_b += "??????????"
# board = new_b
# from time import perf_counter
# s = perf_counter()
# for i in range(1,13):
#     print(find_next_move(board,"x",i))
#     print()
# print(perf_counter()-s)
# board = "..xxox*.x*xxoo**xxooooooxxxxooooxxooxxooxoooxoo*xoooox**.xxxxxx."
# new_b = "??????????"
# r = ""
# for b in board:
#     if b == "*":
#         r += "."
#     else:
#         r += b
#     if len(r) == 8:
#         new_b += "?" + r + "?"
#         r = ""
        
# new_b += "??????????"
# board = "???????????........??..o.....??ooox....??ooxxx...??o.oxo...??...x....??........??........???????????"
# from time import perf_counter
# s = perf_counter()
# for i in range(1,10):
#     print(i,find_next_move(board,"x",i))
# print(perf_counter()-s)


# board = sys.argv[1]

# player = sys.argv[2]

# depth = int(sys.argv[3])

#   # No need to look more spaces into the future than exist at all
# print(find_next_move(board, player, depth))


# board = "???????????........??....ox..??.....oxo??...oxoxo??..oxoooo??..x.x.x.??........??........???????????"
# from time import perf_counter
# s = perf_counter()
# print(find_next_move(board,"o",4))
# print(perf_counter()-s)
# from time import perf_counter
# s = perf_counter()
# print(find_next_move(board,"x",7))
# print(perf_counter()-s)
board = sys.argv[1]

player = sys.argv[2]

# depth = int(sys.argv[3])

# print(find_next_move(board,player,depth))


depth = 1
for count in range(100):  # No need to look more spaces into the future than exist at all
    print(find_next_move(board, player, depth))
    depth += 1

class Strategy():

   logging = True  # Optional; see below

   uses_10x10_board = True  # If you delete this line, the server will give you a 64-character 8x8 board instead

   uses_10x10_moves = True  # If you delete this line, the server will expect indices on an 8x8 board instead

   def best_strategy(self, board, player, best_move, still_running):

       depth = 1

       for count in range(board.count(".")):  # No need to look more spaces into the future than exist at all

           best_move.value = find_next_move(board, player, depth)

           depth += 1
           
# import time
# s = time.perf_counter()
# results = []
# with open("boards_timing.txt") as f:
#     for line in f:
#         board, token = line.strip().split()
#         temp_list = [board, token]
#         print(temp_list)
#         for count in range(1, 8):
#             print("depth", count)
#             start = time.perf_counter()
#             find_next_move(board, token, count)
#             end = time.perf_counter()
#             temp_list.append(str(end - start))
#         print(temp_list)
#         print()
#         results.append(temp_list)
# with open("boards_timing_my_results.csv", "w") as g:
#     for l in results:
#         g.write(", ".join(l) + "\n")
# print(time.perf_counter()-s)


# def orderMoves(board,token):
#     if board in orderMoves_table:
#         return orderMoves_table[board]
#     # if board in orderMoves_table:
#     #     new_dict, new_token = orderMoves_table[board]
#     #     if new_token == token:
#     #         return new_dict
#     #     else:
#     #         if new_token == "o":
#     #             return dict(sorted(new_dict.items(), key=lambda item: item[1]))
#     #         else:
#     #             return dict(sorted(new_dict.items(), key=lambda item: item[1],reverse=True)) 
#     my_moves = find_indexses(board,token)
#     my_moves_dict = {}
#     for move in my_moves:
#         new_board = make_move(board,move,token)
#         s = 2
#         my_moves_dict[new_board] = s
         
#     # if token == "x":
#     #     my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1],reverse=True))
#     # else:
#     #     my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1])) 
#     orderMoves_table[board] = my_moves_dict
#     return my_moves_dict
            # if index > 4 and depth-1 == 6:
            #     T = 1.5
            #     eq_a = 0.782
            #     eq_b = -48.1
            #     std = 27.942
            #     bound = (T*std+b-eq_b)/eq_a
            #     new_value = -pvs(boards,2,-token,bound-1,bound,"zw",first_depth, moves)
            #     if new_value >= bound:
            #         continue
            #     bound = (T*std+a-eq_b)/eq_a
            #     new_value = -pvs(boards,2,-token,bound,bound+1,"zw",first_depth, moves)
            #     if new_value <= bound:
            #         continue