# This is your FastAPI app
# 3 endpoints:

# GET /generate?difficulty=easy → calls generator.generate(), returns puzzle + solution
# POST /solve → accepts a board in the request body, calls solver.solve(), returns solved board
# POST /validate → accepts a board, checks if it's fully filled and valid (no repeats in any row, col, or box)


# Add CORS middleware so your mobile app can talk to it
import solver
import generator
import copy

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

class BoardRequest(BaseModel):
    board: list[list[int]]


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#OLD
@app.get('/generate')
def generate(difficulty: str = "easy"):
    puzzle, solution = generator.generate(difficulty)
    return {"puzzle": puzzle, "solution": solution}

#OLD
@app.post('/solve')
def solve(request: BoardRequest):
    solved = solver.solve(request.board)
    return {"solved": solved}

@app.post('/validate')
def validator(request: BoardRequest):
    board = request.board
    
    for row in board:
        if 0 in row:
            return {"valid": False, "complete": False}
        
    solution = solver.solve(copy.deepcopy(board))
    return {"valid": solution == board, "complete": True}
