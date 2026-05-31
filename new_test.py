import numpy as np
import random
import sys
from collections import deque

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
        # print("new")
        # print(A_prime(dot[i]).shape)
        # print()
        # print("shapes: ", np.transpose(weights[i+1]).shape, delta[i+1].shape)
        # print(np.dot(np.transpose(weights[i+1]), delta[i+1]).shape)
        delta[i] = np.multiply(A_prime(dot[i]), np.dot(np.transpose(weights[i+1]), delta[i+1]) )

    for i in range(1,n):
        biases[i] = biases[i] + delta[i]*gama
        weights[i] = weights[i] + gama*np.dot(delta[i], np.transpose(a[i-1]))
    return weights, biases



p0 = [11,21,31,41,22,32,42,33,43,44]
p1 = [11,12,13,14,22,23,24,33,34,44]
p2 = [18,17,16,15,27,26,25,36,35,45]
p3 = [18,28,38,48,27,37,47,36,46,45]
p4 = [88,78,68,58,77,67,57,66,56,55]
p5 = [88,87,86,85,77,76,75,66,65,55]
p6 = [81,82,83,84,72,73,74,63,64,54]
p7 = [81,71,61,51,72,62,52,63,53,54]

h0 = [11, 12, 13, 14, 15, 16, 17, 18]
h1 = [21, 22, 23, 24, 25, 26, 27, 29]
h2 = [31, 32, 33, 34, 35, 36, 37, 39]
h3 = [41, 42, 43, 44, 45, 46, 47, 48]
h4 = [51, 52, 53, 54, 55, 56, 57, 58]
h5 = [61, 62, 63, 64, 65, 66, 67, 68]
h6 = [71, 72, 73, 74, 75, 76, 77, 78]
h7 = [81, 82, 83, 84, 85, 86, 87, 88]

v0 = [11, 21, 31, 41, 51, 61, 71, 81]
v1 = [12, 22, 32, 42, 52, 62, 72, 82]
v2 = [13, 23, 33, 43, 53, 63, 73, 83]
v3 = [14, 24, 34, 44, 54, 64, 74, 84]
v4 = [15, 25, 35, 45, 55, 65, 75, 85]
v5 = [16, 26, 36, 46, 56, 66, 76, 86]
v6 = [17, 27, 37, 47, 57, 67, 77, 87]
v7 = [18, 28, 38, 48, 58, 68, 78, 88] 

def make_map_feature(patterns):
    feature_array = []
    for pattern in patterns:
        weight_vector = [0 for i in range(65)]
        for index in pattern:
            row, col = int(str(index)[0])-1, int(str(index)[1])-1
            x64_index = row*8 + col
            weight_vector[x64_index] = 1
        feature_array.append(weight_vector)

    random_values = deque()
    for i in range(len(patterns[0])):
        random_values.append(random.random()*random.choice([-1,1]))

    for pattern in feature_array:
        for index, val in enumerate(pattern):
            if val == 1:
                poped_val = random_values.popleft()
                pattern[index] = poped_val
                random_values.append(poped_val)
    return feature_array

def make_mobility_features():
    mobility = [0 for i in range(65)]
    mobility[-1] = random.random()*random.choice([-1,1])
    return [mobility]

def initialize_nn():
    layer_1_weights = make_map_feature([p0,p1,p2,p3,p4,p5,p6,p7]) + make_map_feature([v0, v1, v2, v3, v4, v5, v6, v7]) + make_map_feature([h0, h1, h2, h3, h4, h5, h6, h7])
    layer_1_weights += make_mobility_features()

    weights = [None, np.array(layer_1_weights), 2 *np.random.rand(15, 25)-1, 2 *np.random.rand(5, 15)-1,  2 *np.random.rand(1, 5)-1]
    biases = [None, 2 *np.random.rand(25, 1)-1, 2 *np.random.rand(15, 1)-1 , 2 *np.random.rand(5, 1)-1, 2 *np.random.rand(1, 1)-1]

    return (weights, biases)

def print_board(string):
    rowString = ""
    for index,s in enumerate(string):
        rowString += " " + s
        #rowString += s
        if (index+1)%10 == 0:
            print(rowString)
            rowString = ""

def find_indexses(board,token):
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
    return possible_moves

def make_move(board,index,token):
    key = (board,index,token)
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

def score_end(board):
    Xtiles = board.count("x")
    Otiles = board.count("o")
    return (Xtiles-Otiles)*9999

def parse_board(board):
    parsed_board = []
    val_key = {".":0, "x":1, "o":-1}
    for val in board:
        if val == "?":
            continue
        parsed_board.append([val_key[val]])
    return parsed_board

def score(board, nns):
    index = 0
    index = 1 if  20 < board.count(".") < 40 else index
    index = 2 if board.count(".") < 20 else index
    weights, biases = nns[index]
    parsed_board = []
    val_key = {".":0, "x":1, "o":-1}
    for val in board:
        if val == "?":
            continue
        parsed_board.append([val_key[val]])

    x_moves = find_indexses(board, "x")
    o_moves = find_indexses(board, "o")

    parsed_board.append([len(x_moves)-len(o_moves)])

    return network(squash, weights, biases, np.array(parsed_board))[0,0]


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
    return score

def new_order(board,token):
   my_moves = find_indexses(board, token) 
   my_moves_dict = {i: score_move(board,token,i) for i in my_moves} 
   my_sorted_moves = dict(sorted(my_moves_dict.items(), key=lambda item: item[1], reverse=True))
   return list(my_sorted_moves)

def negamax(board, token, depth, alpha, beta, nns):
    token_key = "x" if token == 1 else "o"
    if game_end(board):
        return token*score_end(board)
    if depth == 0:
        return token*score(board, nns)
    moves = new_order(board, token_key)
    if len(moves) == 0:
        return -negamax(board, token*-1, depth-1, -beta, -alpha, nns)
    value = float('-inf')
    for move in moves:
        new_board = make_move(board, move, token_key)
        value = max(value, -negamax(new_board, token*-1, depth-1, -beta, -alpha, nns))
        alpha = max(alpha, value)
        if alpha >= beta:
            break
    return value

def find_best_move(board, token, depth, nns):
    token_int = 1 if token == "x" else -1
    all_moves = new_order(board, token)
    best_move = None
    best_eval = float('-inf')
    alpha = -99999999
    beta =  99999999
    evals = []

    for move in all_moves:
        new_board = make_move(board, move, token)
        eval_move = -negamax(new_board, token_int*-1, depth-1, -beta, -alpha, nns)
        if eval_move > best_eval:
            best_eval = eval_move
            best_move = move
        # alpha = max(alpha, move)
        evals.append(10+eval_move)
    return best_move, best_eval

def find_best_random_move(board, token, depth, nns):
    token_int = 1 if token == "x" else -1
    all_moves = new_order(board, token)
    best_move = None
    best_eval = float('-inf')
    alpha = -99999999
    beta =  99999999
    evals = []

    for move in all_moves:
        new_board = make_move(board, move, token)
        eval_move = -negamax(new_board, token_int*-1, depth-1, -beta, -alpha, nns)
        if eval_move > best_eval:
            best_eval = eval_move
            best_move = move
        # alpha = max(alpha, move)
        if abs(eval_move) > 10:
            eval_move = eval_move/9999
        evals.append(100+eval_move)
    try:
        move_to_make = random.choices(all_moves, evals)[0]
    except Exception as e:
        print(evals, board)
        print(e)
        input()
    return move_to_make, best_eval


def train(nn, input_board, expected_output):
    weights, biases = back_propagation(squash, sqash_prime, nn[0], nn[1], input_board, np.array([[expected_output]]), 0.05)
    return (weights, biases)


def play_game(nns):
    global hashTable
    board = "???????????........??........??........??...ox...??...xo...??........??........??........???????????"
    player = "x"
    print(nns[0][0][2][0])
    print(nns[0][0][3][0])
    while game_end(board) == False:
        if len(find_indexses(board, player)) == 0:
            player = "o" if player == "x" else "x"
        if board.count(".") > 10:
            move , expected_out = find_best_random_move(board, player, 3, nns)
            expected_out = 1 if expected_out > 1 else expected_out
            expected_out = -1 if expected_out < -1 else expected_out
        else:
            move , expected_out= find_best_move(board, player, board.count("."), nns)
            expected_out = expected_out/9999
            expected_out = expected_out/10
        expected_out = expected_out*-1 if player == "o" else expected_out
        nn_index = 0 
        if 40 > board.count(".") > 20:
            nn_index = 1
        elif  board.count(".") < 20:
            nn_index = 2
        input = parse_board(board)
        move_score = 0
        x_moves = len(find_indexses(board, "x"))
        o_moves = len(find_indexses(board, "o"))
        if x_moves + o_moves != 0:
            move_score = (x_moves-o_moves)/(x_moves+o_moves)
        input.append([move_score])
        nns[nn_index] = train(nns[nn_index], np.array(input), expected_out)
        board = make_move(board, move, player)
        player = "o" if player == "x" else "x"
    return nns


def load_data(i):
    loaded_data = np.load("neural_network1" + str(i) + "_Weights1_.npz", allow_pickle=True)
    w1 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]
    loaded_data = np.load("neural_network1" + str(i) + "_Biases1_.npz", allow_pickle=True)
    b1 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]

    loaded_data = np.load("neural_network1" + str(i) + "_Weights2_.npz", allow_pickle=True)
    w2 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]
    loaded_data = np.load("neural_network1" + str(i) + "_Biases2_.npz", allow_pickle=True)
    b2 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]

    loaded_data = np.load("neural_network1" + str(i) + "_Weights3_.npz", allow_pickle=True)
    w3 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]
    loaded_data = np.load("neural_network1" + str(i) + "_Biases3_.npz", allow_pickle=True)
    b3 = [loaded_data["arr_0"], loaded_data["arr_1"], loaded_data["arr_2"], loaded_data["arr_3"]]

    return [(w1, b1), (w2, b2), (w3,b3)]

i = 901
nns = load_data(900)#[initialize_nn(), initialize_nn(), initialize_nn()]

games = i
while True:
    nns_copy = play_game(nns)
    nns = nns_copy
    print()
    print("Total Games",games)
    if games%100 == 0:
        np.savez("neural_network1" + str(games) + "_Weights1_" + ".npz", *nns[0][0])
        np.savez("neural_network1" + str(games) + "_Biases1_" + ".npz", *nns[0][1])
        np.savez("neural_network1" + str(games) + "_Weights2_" + ".npz", *nns[1][0])
        np.savez("neural_network1" + str(games) + "_Biases2_" + ".npz", *nns[1][1])
        np.savez("neural_network1" + str(games) + "_Weights3_" + ".npz", *nns[2][0])
        np.savez("neural_network1" + str(games) + "_Biases3_" + ".npz", *nns[2][1])
    games += 1