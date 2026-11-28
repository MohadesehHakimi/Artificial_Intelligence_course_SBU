import copy

from main import make_move, set_banners


def find_varys(cards):
    """
    This function finds the location of Varys on the board.

    Parameters:
        cards (list): list of Card objects

    Returns:
        varys_location (int): location of Varys
    """

    varys = [card for card in cards if card.get_name() == 'Varys']

    varys_location = varys[0].get_location()

    return varys_location


def evaluate_state(cards, player1, player2):
    """
    Evaluates the current game state for the player, giving more attention to smaller houses.

    Parameters:
        cards (list): list of Card objects
        player1 (Player): the player making the move
        player2 (Player): the opponent

    Returns:
        score (int): the evaluation score of the state
    """
    banner_weight = 4
    # with open('banner_weight.txt', 'r') as file:
    #     banner_weight = int(file.read())
    population_weight = 3
    # with open('population_weight.txt', 'r') as file:
    #     population_weight = int(file.read())
    influence_weight = 1
    # with open('influence_weight.txt', 'r') as file:
    #     influence_weight = int(file.read())

    # Calculate house size (number of cards belonging to each house)
    house_sizes = {}
    for card in cards:
        house = card.get_house()
        if house not in house_sizes:
            house_sizes[house] = 0
        house_sizes[house] += 1

    player1_score = 0
    player2_score = 0

    for house, banner in player1.get_banners().items():
        house_weight = 1 / house_sizes.get(house, 1)
        if banner == 1:
            population = len(player1.get_cards().get(house, []))
            remaining_cards = sum(1 for c in cards if c.get_house() == house and c.get_name() != 'Varys')
            player1_score += (house_weight * banner_weight + population_weight * population + influence_weight * remaining_cards)

    for house, banner in player2.get_banners().items():
        house_weight = 1 / house_sizes.get(house, 1)
        if banner == 1:
            population = len(player2.get_cards().get(house, []))
            remaining_cards = sum(1 for c in cards if c.get_house() == house and c.get_name() != 'Varys')
            player2_score += (house_weight * banner_weight + population_weight * population + influence_weight * remaining_cards)

    return player1_score - player2_score


def get_valid_moves(cards, player1, player2):
    """
    Gets the valid moves for Varys, ensuring moves only target unsecured houses.

    Parameters:
        cards (list): list of Card objects
        player1 (Player): the player making the move
        player2 (Player): the opponent

    Returns:
        moves (list): list of valid moves
    """
    varys_location = find_varys(cards)
    varys_row, varys_col = varys_location // 6, varys_location % 6

    # Filter cards in the same row and column as Varys
    row_cards = [card for card in cards if card.get_location() // 6 == varys_row and card.get_name() != "Varys"]
    col_cards = [card for card in cards if card.get_location() % 6 == varys_col and card.get_name() != "Varys"]

    all_valid_moves = []
    valid_moves = []

    def is_secured(house):
        """
        Checks if the given house is secured by either player.
        """
        player1_cards = player1.get_cards().get(house, [])
        player2_cards = player2.get_cards().get(house, [])
        remaining_on_the_board = sum(1 for c in cards if c.get_house() == house and c.get_name() != 'Varys')
        return len(player1_cards) > len(player2_cards) + remaining_on_the_board or \
            len(player2_cards) > len(player1_cards) + remaining_on_the_board

    # Add all moves in the row and column that are unsecured
    for card in row_cards + col_cards:
        if not is_secured(card.get_house()):
            valid_moves.append(card.get_location())
        all_valid_moves.append(card.get_location())

    return valid_moves if valid_moves else all_valid_moves


def minimax(cards, player1, player2, depth, maximizing_player, alpha, beta):
    """
    Minimax algorithm with alpha-beta pruning.

    Parameters:
        cards (list): list of Card objects
        player1 (Player): the player making the move
        player2 (Player): the opponent
        depth (int): the current depth of the game tree
        maximizing_player (bool): True if maximizing, False otherwise
        alpha (float): the best value that the maximizing player can guarantee
        beta (float): the best value that the minimizing player can guarantee

    Returns:
        best_score (int): the best score achievable
        best_move (int): the best move to make
    """
    moves = get_valid_moves(cards, player1, player2)

    # Base case: evaluate the game state
    if depth == 0 or not moves:
        return evaluate_state(cards, player1, player2), None

    if maximizing_player:
        max_eval = float('-inf')
        best_move = None
        for move in moves:
            new_cards = copy.deepcopy(cards)
            new_player1 = copy.deepcopy(player1)
            new_player2 = copy.deepcopy(player2)

            selected_house = make_move(new_cards, move, new_player1)
            set_banners(new_player1, new_player2, selected_house, 1)

            eval_score, _ = minimax(
                new_cards, new_player1, new_player2, depth - 1, False, alpha, beta
            )
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval, best_move

    else:
        min_eval = float('inf')
        best_move = None
        for move in moves:
            new_cards = copy.deepcopy(cards)
            new_player1 = copy.deepcopy(player1)
            new_player2 = copy.deepcopy(player2)

            selected_house = make_move(new_cards, move, new_player2)
            set_banners(new_player1, new_player2, selected_house, 2)

            eval_score, _ = minimax(
                new_cards, new_player1, new_player2, depth - 1, True, alpha, beta
            )
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move


def get_move(cards, player1, player2):
    """
    Get the best move using the minimax algorithm with combined heuristics.

    Parameters:
        cards (list): list of Card objects
        player1 (Player): the player making the move
        player2 (Player): the opponent

    Returns:
        move (int): the best move for the player
    """
    _, best_move = minimax(cards, player1, player2, 5, True, float('-inf'), float('inf'))
    return best_move
