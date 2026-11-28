import random
import numpy as np

# Global variables for genetic algorithm
POPULATION_SIZE = 50
GENERATIONS = 100
MUTATION_RATE = 0.2
TOURNAMENT_SIZE = 10
CROSSOVER_RATE = 0.8

class Individual:
    def __init__(self, weights=None):
        if weights is None:
            # Initialize weights for different aspects of the strategy
            self.move_weights = {
                'row': random.random(),
                'col': random.random()
            }

            self.companion_weights = {
                'Jon': random.random(),
                'Gendry': random.random(),
                'Ramsay': random.random(),
                'Sandor': random.random(),
                'Jaqen': random.random(),
                'Melisandre': random.random(),
                'Margaery': random.random(),
                'Brienne': random.random(),
                'Bronn': random.random(),
                'Petyr': random.random(),
            }
            self.house_weights = {
                'Stark': random.random(),
                'Greyjoy': random.random(),
                'Lannister': random.random(),
                'Targaryen': random.random(),
                'Baratheon': random.random(),
                'Tyrell': random.random(),
                'Tully': random.random()
            }
        else:
            self.move_weights = weights['move']
            self.companion_weights = weights['companion']
            self.house_weights = weights['house']
        
        self.fitness = 0

def find_varys(cards):
    """Find Varys's location."""
    varys = [card for card in cards if card.get_name() == 'Varys']
    return varys[0].get_location()

def get_valid_moves(cards):
    """Get valid normal moves."""
    varys_location = find_varys(cards)
    varys_row, varys_col = varys_location // 6, varys_location % 6
    
    moves = []
    for card in cards:
        if card.get_name() == 'Varys':
            continue
        row, col = card.get_location() // 6, card.get_location() % 6
        if row == varys_row or col == varys_col:
            moves.append(card.get_location())
    return moves

def get_valid_ramsay(cards):
    """Get valid moves for Ramsay."""
    return [card.get_location() for card in cards]

def get_valid_jon_sandor_jaqen(cards):
    """Get valid moves for Jon Snow, Sandor, and Jaqen."""
    return [card.get_location() for card in cards if card.get_name() != 'Varys']

def evaluate_move(move, cards, individual):
    """Evaluate a move based on the individual's weights."""
    card = next(card for card in cards if card.get_location() == move)
    house = card.get_house()
    row_score = (move // 6) * individual.move_weights['row']
    col_score = (move % 6) * individual.move_weights['col']
    house_score = individual.house_weights[house]
    return row_score + col_score + house_score

def evaluate_fitness(individual, cards, player1, player2, companion_cards):
    """
    Evaluate the fitness of an individual strategy based on the game state.

    Parameters:
        individual (Individual): the individual to evaluate
        cards (list): list of Card objects
        player1 (Player): the player making the move
        player2 (Player): the opponent
        companion_cards (dict): available companion cards

    Returns:
        fitness (float): the fitness score of the individual
    """
    banner_weight = 4
    population_weight = 3
    influence_weight = 1

    # Calculate house size (number of cards belonging to each house)
    house_sizes = {}
    for card in cards:
        house = card.get_house()
        if house not in house_sizes:
            house_sizes[house] = 0
        house_sizes[house] += 1

    player1_score = 0
    player2_score = 0

    # Calculate player1's score based on banners, population, and influence
    for house, banner in player1.get_banners().items():
        house_weight = 1 / house_sizes.get(house, 1)
        if banner == 1:
            population = len(player1.get_cards().get(house, []))
            remaining_cards = sum(1 for c in cards if c.get_house() == house and c.get_name() != 'Varys')
            player1_score += (
                house_weight * banner_weight
                + population_weight * population
                + influence_weight * remaining_cards
            )

    # Calculate player2's score based on banners, population, and influence
    for house, banner in player2.get_banners().items():
        house_weight = 1 / house_sizes.get(house, 1)
        if banner == 1:
            population = len(player2.get_cards().get(house, []))
            remaining_cards = sum(1 for c in cards if c.get_house() == house and c.get_name() != 'Varys')
            player2_score += (
                house_weight * banner_weight
                + population_weight * population
                + influence_weight * remaining_cards
            )

    # Combine individual weights with the calculated scores
    fitness = player1_score - player2_score

    # Add companion card weights if available
    if companion_cards:
        companion_scores = sum(
            individual.companion_weights.get(companion, 0)
            for companion in companion_cards
        )
        fitness += companion_scores

    return fitness


def tournament_selection(population, cards, player1, player2, companion_cards):
    """Select an individual using tournament selection."""
    tournament = random.sample(population, TOURNAMENT_SIZE)
    return max(tournament, 
              key=lambda x: evaluate_fitness(x, cards, player1, player2, companion_cards))

def crossover(parent1, parent2):
    """Perform crossover between two parents."""
    if random.random() < CROSSOVER_RATE:
        child_weights = {
            'move': {},
            'companion': {},
            'house': {}
        }
        
        # Crossover move weights
        for key in parent1.move_weights:
            child_weights['move'][key] = random.choice(
                [parent1.move_weights[key], parent2.move_weights[key]]
            )
        
        # Crossover companion weights
        for key in parent1.companion_weights:
            child_weights['companion'][key] = random.choice(
                [parent1.companion_weights[key], parent2.companion_weights[key]]
            )
        
        # Crossover house weights
        for key in parent1.house_weights:
            child_weights['house'][key] = random.choice(
                [parent1.house_weights[key], parent2.house_weights[key]]
            )
        
        return Individual(child_weights)
    return Individual(weights={
        'move': parent1.move_weights.copy(),
        'companion': parent1.companion_weights.copy(),
        'house': parent1.house_weights.copy()
    })

def mutate(individual):
    """Mutate an individual's weights."""
    for weights in [individual.move_weights, individual.companion_weights, individual.house_weights]:
        for key in weights:
            if random.random() < MUTATION_RATE:
                weights[key] = random.random()
    return individual

def evolve_population(population, cards, player1, player2, companion_cards):
    """Evolve the population for one generation."""
    new_population = []
    
    # Keep the best individual
    best_individual = max(
        population,
        key=lambda x: evaluate_fitness(x, cards, player1, player2, companion_cards)
    )
    new_population.append(Individual(weights={
        'move': best_individual.move_weights.copy(),
        'companion': best_individual.companion_weights.copy(),
        'house': best_individual.house_weights.copy()
    }))
    
    # Create new individuals through selection, crossover, and mutation
    while len(new_population) < POPULATION_SIZE:
        parent1 = tournament_selection(population, cards, player1, player2, companion_cards)
        parent2 = tournament_selection(population, cards, player1, player2, companion_cards)
        offspring = crossover(parent1, parent2)
        offspring = mutate(offspring)
        new_population.append(offspring)
    
    return new_population

def get_move(cards, player1, player2, companion_cards, choose_companion):
    """Get the best move using genetic algorithm."""
    # Initialize population
    population = [Individual() for _ in range(POPULATION_SIZE)]
    
    # Evolve population
    for _ in range(GENERATIONS):
        population = evolve_population(population, cards, player1, player2, companion_cards)
    
    # Get best individual
    best_individual = max(
        population,
        key=lambda x: evaluate_fitness(x, cards, player1, player2, companion_cards)
    )
    
    if choose_companion and companion_cards:
        # Create a dictionary of available companion weights
        companion_scores = {}
        for companion in companion_cards:
            if companion in best_individual.companion_weights:
                companion_scores[companion] = best_individual.companion_weights[companion]
            else:
                # If we encounter an unknown companion, give it a random weight
                companion_scores[companion] = random.random()
        
        selected_companion = max(companion_scores, key=companion_scores.get)
        move = [selected_companion]
        
        choices = companion_cards[selected_companion]['Choice']
        if choices == 1:  # Jon Snow or Sandor
            move.append(random.choice(get_valid_jon_sandor_jaqen(cards)))
        elif choices == 2:  # Ramsay
            valid_moves = get_valid_ramsay(cards)
            if len(valid_moves) >= 2:
                move.extend(random.sample(valid_moves, 2))
        elif choices == 3:  # Jaqen
            valid_moves = get_valid_jon_sandor_jaqen(cards)
            remaining_companions = {
                k: v for k, v in companion_cards.items() 
                if k != selected_companion
            }
            if len(valid_moves) >= 2 and remaining_companions:
                move.extend(random.sample(valid_moves, 2))
                move.append(random.choice(list(remaining_companions.keys())))
        
        return move
    else:
        # Handle normal moves
        valid_moves = get_valid_moves(cards)
        if not valid_moves:
            return None
        
        # Evaluate moves using the best individual's weights
        move_scores = [
            evaluate_move(move, cards, best_individual)
            for move in valid_moves
        ]
        return valid_moves[move_scores.index(max(move_scores))]