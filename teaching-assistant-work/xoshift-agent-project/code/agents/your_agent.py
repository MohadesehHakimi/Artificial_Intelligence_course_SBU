from typing import List, Optional, Tuple

from agent_utils import get_all_valid_moves


def agent_move(board: List[List[Optional[str]]], player_symbol: str) -> Tuple[int, int, int, int]:
    valid_moves = get_all_valid_moves(board, player_symbol)

    # choose a move
    if valid_moves:
        chosen_move = ...
        return chosen_move
    else:
        # This case is reached if no valid moves are possible
        return 0, 0, 0, 0
