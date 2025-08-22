import chess
import chess.svg
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from model import load_model, predict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class Fen(BaseModel):
    fen: str

@app.post("/board-svg/")
async def board_svg(fen: Fen):
    board = chess.Board(fen.fen)
    return chess.svg.board(board)

model = load_model()

@app.post("/model-prediction/")
async def model_prediction(fen: Fen):
    prediction = predict(fen.fen, model)
    if prediction == 1:
        return "unrealistic"
    return "realistic"