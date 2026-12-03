# Player2.py
# Wyatt Arnold
# original author: Stephen Adams
# date  : 2024-10-19
#
# This file contains the code for Player 2 in a Tic-Tac-Toe game.


def getValue(board, position):
    """Return the value at a board position numbered from 1 to 9."""
    return board[(position - 1) // 3][(position - 1) % 3]


def getMove(board):
    """
    Ask the human player to choose a tile numbered 1 through 9.

    The board layout is:

        1 | 2 | 3
        ---------
        4 | 5 | 6
        ---------
        7 | 8 | 9

    Returns:
    integer: The chosen tile number.
    """
    while True:
        try:
            position = int(input("Player O, choose a tile (1-9): "))
        except ValueError:
            print("Please enter a whole number from 1 to 9.")
            continue

        if position < 1 or position > 9:
            print("Please choose a tile from 1 to 9.")
            continue

        if getValue(board, position) != " ":
            print("That tile is already occupied. Choose an empty tile.")
            continue

        return position
