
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

# def make_move(board,token,index):
#     board = list(board)
#     board[index] = token
#     op_dict = {"o" : "x", "x":"o"}
#     op_token = op_dict[token]
#     moves_to_make = []
#     directions = [1,10,9,11]
#     for direction in directions:
#         move_index = index + direction
#         op_move_index = index - direction
#         tempboard_pos = []
#         tempboard_neg = []
#         pos = 0
#         neg = 0
        
#         while board[move_index]==op_token or board[op_move_index] == op_token:

#             if board[move_index] == op_token:
#                 tempboard_pos.append(move_index)
#                 pos += 1
#                 move_index += direction

#             if board[op_move_index] == op_token:
#                 tempboard_neg.append(op_move_index)
#                 neg += 1
#                 op_move_index -= direction

#             if board[move_index]==token and pos > 0:
#                 moves_to_make = moves_to_make + tempboard_pos
#                 pos = -1
#             if board[op_move_index]==token and neg > 0:
#                 moves_to_make = moves_to_make + tempboard_neg
#                 neg = -1
#             if pos < 0 and neg < 0:
#                 break
#     for move in moves_to_make:
#         board[move] = token
#     return "".join(board)

def nicely_print(board):
    board_rows = [board[x:x + 10] for x in range(0, 100, 10)]
    for row in board_rows:
        print(" ".join(list(row)))

# nicely_print("???????????xxoo.xox??.....oox??......ox??o..ooxoo??o..oox.o??x.xxx..o??xoox...o??.....xox???????????")
# possible_moves("???????????xxoo.xox??.....oox??......ox??o..ooxoo??o..oox.o??x.xxx..o??xoox...o??.....xox???????????","x")


# def possible_moves(board,token):
#     op_dict = {"o" : "x", "x":"o"}
#     op_token = op_dict[token]
#     directions = [1,-1,10,-10,9,-9,11,-11]
#     possible_moves = []
#     for index,tile in enumerate(board):
#         if tile != ".":
#             continue
#         for direction in directions:
#             move_index = index + direction
#             while board[move_index]==op_token:
#                 move_index += direction
#                 if board[move_index]==token:
#                     possible_moves.append(index)
#                     break
#             else:
#                 continue
#             break
#     return possible_moves







