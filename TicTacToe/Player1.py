# Player1.py
# Brandon Agoston
# author: Stephen Adams
# date  : 2024-10-19
#
# This file contains the code for Player 1 in a Tic-Tac-Toe game.
import random

def getValue(board, position):
    """
    Returns the value at the given position on the board, using a simple 1-9 index.
    """
    return board[(position - 1) // 3][(position - 1) % 3]

def getMove(board):
    """
    Determines the next move for Player 1. Player 1 always uses 'X'.

    Board positions:
        1 | 2 | 3
        ---------
        4 | 5 | 6
        ---------
        7 | 8 | 9
    """
    lines = [
        [1, 2, 3], [4, 5, 6], [7, 8, 9],
        [1, 4, 7], [2, 5, 8], [3, 6, 9],
        [1, 5, 9], [3, 5, 7]
    ]

    # 1. Take a winning move for X.
    for line in lines:
        x_count = 0
        empty_position = 0

        for position in line:
            if getValue(board, position) == "X":
                x_count = x_count + 1
            elif getValue(board, position) == " ":
                empty_position = position

        if x_count == 2 and empty_position != 0:
            return empty_position

    # 2. Block an immediate winning move for O.
    for line in lines:
        o_count = 0
        empty_position = 0

        for position in line:
            if getValue(board, position) == "O":
                o_count = o_count + 1
            elif getValue(board, position) == " ":
                empty_position = position

        if o_count == 2 and empty_position != 0:
            return empty_position

    # 3. Take the center if available.
    if getValue(board, 5) == " ":
        return 5

    # 4. Take a corner if available.
    corners = [1, 3, 7, 9]
    available_corners = []

    for position in corners:
        if getValue(board, position) == " ":
            available_corners.append(position)

    if len(available_corners) > 0:
        return random.choice(available_corners)

    # 5. Take any available edge.
    edges = [2, 4, 6, 8]
    available_edges = []

    for position in edges:
        if getValue(board, position) == " ":
            available_edges.append(position)

    if len(available_edges) > 0:
        return random.choice(available_edges)

    # 6. No moves remain.
    return 0
