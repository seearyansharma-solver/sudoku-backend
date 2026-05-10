import copy
import random

SOLVED_BOARD = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]

def remove_cells(puzzle, cell_remove):
    all_cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(all_cells)                    # shuffles in place
    cells_to_remove = all_cells[:cell_remove]    # pick first N
    for r, c in cells_to_remove:
        puzzle[r][c] = 0

def generate(difficulty):
    puzzle = copy.deepcopy(SOLVED_BOARD)
    solution = copy.deepcopy(SOLVED_BOARD)

    if difficulty == 'easy':
        remove_cells(puzzle, 35)
    elif difficulty == 'medium':
        remove_cells(puzzle, 45)
    elif difficulty == 'hard':
        remove_cells(puzzle, 55)
    else:
        return None, None

    return puzzle, solution