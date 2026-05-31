import numpy as np
import random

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



def back_propagation(A,A_prime, weights, biases, inputs, expected_output, gama):
    n = len(weights)
    a = [inputs]
    dot = [None]
    delta = [None for i in range(n)]

    for i in range(1, n):
        dot.append(np.add(np.dot(weights[i], a[i-1]), biases[i]))
        a.append(A(dot[i]))

    delta[-1] = np.multiply(A_prime(dot[-1]), np.add(expected_output,-1*a[-1]))
    for i in range(n-2,0,-1):
        delta[i] = np.multiply(A_prime(dot[i]), np.dot(np.transpose(weights[i+1]), delta[i+1]) )

    for i in range(1,n):
        # biases[i] = biases[i] + delta[i]*gama
        weights[i] = weights[i] + gama*np.dot(delta[i], np.transpose(a[i-1]))
    return weights, biases



import sys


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
    # indexses_table[(board,token)] = possible_moves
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
    # make_moves_table[key] = 
    return "".join(board)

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
corners = set([11, 18, 88, 81])
directions = [1,10,9,11]
adj_corners = {21:11, 22:11, 12:11, 17:18, 27:18, 28:18, 78:88, 77:88, 87:88, 82:81, 72:81, 71:81 }
diagonals = set([22,27,77,72])
killer_moves = {}


score_table = {}
def score(board, nn):
    weights, biases = nn
    parced_board = parce_board(board)
    return network(squash, weights, biases, parced_board)[0,0]
    

def score_end(board):
    Xtiles = board.count("x")
    Otiles = board.count("o")
    return (Xtiles-Otiles)*99999999

Move_table = {}
transposition_table = {}
orderMoves_table = {}   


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
def pvs(board,depth,token,a,b,f,first_depth, prev_move, nns):
    global Global_node_count, init_count
    Global_node_count += 1

    token_key = {-1:"o",1:"x"}
    token_val = token_key[token]
    
    board_key = (board,token)

    if game_end(board):
        returning_value = token * score_end(board)
        return returning_value
    
    if depth == 0:
        nn_index = 0 
        if 40 > board.count(".") > 20:
            nn_index = 1
        elif  board.count(".") < 20:
            nn_index = 2

        returning_value = token*score(board,nns[nn_index])

        return returning_value
        
    children = new_order(board,token_val)

    # if prev_move not in refutation_table:
    #     refutation_table[prev_move] = -len(children)


    if len(children) == 0:
        return -pvs(board, depth, -token, -b, -a,f,first_depth, prev_move, nns)
    value = -99999999
    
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
            new_value = -pvs(boards,depth-1,-token,-b,-a,"ab",first_depth, moves, nns)
            if new_value > value:
                best_move = moves
                value = new_value
        else:
            new_value = -pvs(boards,depth-1,-token,-a-1,-a,"zw",first_depth, moves, nns)
            if a < new_value < b:
                new_value = -pvs(boards,depth-1,-token,-b,-a,"ab",first_depth, moves, nns)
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
def find_next_move(board,token,depth, nns):
    global Global_node_count, init_count
    Global_node_count = 0
    init_count = board.count(".")
    token_keys = {"x":1,"o":-1}
    token_key = token_keys[token]
    
    if hashTable[0] == -1:
        allMoves = new_order(board, token)
        for move in allMoves:
            if board.count(".") > 16 and move in x_squares and len(allMoves) > 4:
                continue
            firstMove = move
            break
    else:
        firstMove = hashTable[0]
        allMoves = new_order(board, token)
        
    alpha = -99999999
    beta = 99999999
    all_evals = {}
    
    #eval_previous_variation
    bestMove = firstMove
    bestEval = -pvs(make_move(board,firstMove,token),depth-1,-token_key, -beta,-alpha,"ab",depth-1, firstMove, nns)
    alpha = max(alpha,bestEval)
    all_evals[bestMove] = bestEval

    
    #rest of moves
    for move in allMoves:
        if move == firstMove:
            continue
        if move in x_squares and len(allMoves) > 4 and board.count(".") > 20:
            continue
        new_board = make_move(board,move,token)    
        evalMove = -pvs(new_board,depth-1,-token_key, -alpha-1,-alpha,"zw",depth-1, move, nns)
        if alpha < evalMove < beta:
            evalMove = -pvs(new_board,depth-1,-token_key, -beta,-alpha,"ab",depth-1, move, nns)
            if evalMove > bestEval:
                bestMove = move
                bestEval = evalMove
        all_evals[move] = evalMove
        alpha = max(alpha, evalMove)   

    # print(bestEval, bestMove, depth, Global_node_count)
    hashTable[0] = bestMove
    return bestMove, bestEval



def start_nns():
    nns = []
    range_of_weights = {0:[i for i in range(0,10)], 1:[i for i in range(10,20)], 2:[i for i in range(20,30)], 3:[i for i in range(30,40)], 4:[i for i in range(40,50)], 5:[i for i in range(50,60)], 6:[i for i in range(60, 70)], 7:[i for i in range(70,80)]}
    

    for i in range(3):
        weights = [None]
        weight_matrix_0 = []
        for k in range(12):
            r_w = [random.random()*random.choice([-1,1]) for i in range(10)]
            random_weights = [r_w[i%10] for i in range(80)]
            for l in range(8):
                weight_vector = []
                counter = 0
                for j in range(80):
                    if j in range_of_weights[l]:
                        weight_vector.append(random_weights[j])
                    else:
                        weight_vector.append(0)
                weight_matrix_0.append(weight_vector)
        weights.append(np.array(weight_matrix_0))
        weight_matrix_1 = [[random.random()*random.choice([-1,1]) for i in range(96)]]
        weights.append(np.array(weight_matrix_1))

        biases = [None]

        biases_0 = [[1] for i in range(96)]
        biases.append(np.array(biases_0))
        biases_1 = [[1]]
        biases.append(np.array(biases_1))

        nns.append((weights, biases))
    return nns



def test_game(nns1,nns2):
    global hashTable
    board = "???????????........??........??........??...ox...??...xo...??........??........??........???????????"
    player = "x"
    while game_end(board) == False:
        print_board(board)
        input()
        hashTable = {0:-1}
        if len(find_indexses(board, player)) == 0:
            player = "o" if player == "x" else "x"
        if board.count(".") > 10:
            move , expected_out = find_next_move(board, player, 4, nns1 if player == "x" else nns2)
            expected_out = 1 if expected_out > 1 else expected_out
            expected_out = -1 if expected_out < 1 else expected_out
        else:
            move , expected_out= find_next_move(board, player, 4, nns1 if player == "x" else nns2)
            expected_out = expected_out/99999999
            expected_out = expected_out/10

        board = make_move(board, move, player)
        player = "o" if player == "x" else "x"


def train(nn, input_board, expected_output):
    weights, biases = back_propagation(squash, sqash_prime, nn[0], nn[1], input_board, np.array([[expected_output]]), 0.05)
    return (weights, biases)


def play_game(nns):
    global hashTable
    board = "???????????........??........??........??...ox...??...xo...??........??........??........???????????"
    player = "x"
    range_of_weights = {0:[i for i in range(0,10)], 1:[i for i in range(10,20)], 2:[i for i in range(20,30)], 3:[i for i in range(30,40)], 4:[i for i in range(40,50)], 5:[i for i in range(50,60)], 6:[i for i in range(60, 70)], 7:[i for i in range(70,80)]}
    print(nns[0][0][2][0])
    print(nns[0][0][1][0])
    while game_end(board) == False:
        hashTable = {0:-1}
        if len(find_indexses(board, player)) == 0:
            player = "o" if player == "x" else "x"
        if board.count(".") > 10:
            move , expected_out = find_next_move(board, player, 4, nns)
            expected_out = 1 if expected_out > 1 else expected_out
            expected_out = -1 if expected_out < -1 else expected_out
        else:
            move , expected_out= find_next_move(board, player, board.count("."), nns)
            expected_out = expected_out/99999999
            expected_out = expected_out/10
        expected_out = expected_out*-1 if player == "o" else expected_out
        nn_index = 0 
        if 40 > board.count(".") > 20:
            nn_index = 1
        elif  board.count(".") < 20:
            nn_index = 2
        nns[nn_index] = train(nns[nn_index], parce_board(board), expected_out)
        board = make_move(board, move, player)
        player = "o" if player == "x" else "x"
    for nn in nns:
        weights, biases = nn
        for i in range(12):
            for j in range(8):
                for l in range(80):
                    weights[1][i*8 + j][l] = 0 if l not in range_of_weights[j] else weights[1][i*8 + j][l]
    return nns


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




# nns2 = load_data(0)
# nns1 = load_data(2000)


# test_game(nns1, nns2)

i = 0
nns = start_nns()#load_data(i)

games = i
while True:
    try:
        nns_copy = play_game(nns)
        nns = nns_copy
        print()
        print("Total Games",games)
        if games%1000 == 0:
            np.savez("neural_network" + str(games) + "_Weights1_" + ".npz", *nns[0][0])
            np.savez("neural_network" + str(games) + "_Biases1_" + ".npz", *nns[0][1])
            np.savez("neural_network" + str(games) + "_Weights2_" + ".npz", *nns[1][0])
            np.savez("neural_network" + str(games) + "_Biases2_" + ".npz", *nns[1][1])
            np.savez("neural_network" + str(games) + "_Weights3_" + ".npz", *nns[2][0])
            np.savez("neural_network" + str(games) + "_Biases3_" + ".npz", *nns[2][1])
        games += 1
    except Exception as e:
        print(e)
        games -= 1
    




