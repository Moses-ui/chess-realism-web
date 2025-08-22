import chess
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np

def piece_to_index(piece: chess.Piece) -> int:
    index = piece.piece_type - 1
    if not piece.color:
        index += 6
    return index

def fen_to_tensor(fen: str):
    board = chess.Board(fen)
    tensor = np.zeros((8, 8, 12), dtype=np.float32)
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            row, col = divmod(square, 8)
            tensor[row, col, piece_to_index(piece)] = 1
    return tensor

class ChessCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(12, 64, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.fc1 = nn.Linear(128 * 8 * 8, 256)
        self.fc2 = nn.Linear(256, 1)

    def forward(self, x):
        x = F.relu(self.conv1(x))
        x = F.relu(self.conv2(x))
        x = x.view(-1, 128 * 8 * 8)
        x = F.relu(self.fc1(x))
        x = torch.sigmoid(self.fc2(x))
        return x
    
def load_model(model_path: str = "../model/m2.pth") -> ChessCNN:
    model = ChessCNN()
    model.load_state_dict(torch.load(model_path, weights_only=True, map_location=torch.device("cpu")))
    model.eval()
    return model

def predict(fen: str, model: ChessCNN):
    tensor = fen_to_tensor(fen)
    inputs = torch.tensor(tensor).permute(2, 0, 1)
    outputs = model(inputs).squeeze()
    predicted = (outputs > 0.5).float()
    return predicted

if __name__ == "__main__":
    fen = "B2b4/2P1P3/1PR1n3/pp1k1P1b/1rn3N1/1P4R1/4N3/2Q3K1"
    fen = "3B3K/8/8/R2pp3/1k1n4/1Pn1Nb1p/PPr4r/4QB2"
    fen = "6k1/1bq2ppp/p3p3/3p4/1P1P1NQ1/P1r5/2r2PPP/4RRK1"
    fen = "7k/4b2r/p2pQp2/2p2Pp1/2P1P1P1/q5B1/Pr1R2K1/4R3"
    fen = "3N4/2n3n1/pB6/Pk2KRP1/p3P1R1/Pb1P4/2P2P1Q/8"
    fen = "2K2Q2/1P3RBp/B2Rp3/1p2p3/1NpPkp2/r6r/b3PP1b/3N4"
    fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"

    model = load_model()
    predicted = predict(fen, model)
    if predicted == 1:
        print("Unrealistic")
    else:
        print("Realistic")