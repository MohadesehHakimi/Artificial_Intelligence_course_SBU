import math
import random

import networkx as nx


def is_clique(G, nodes):
    if len(nodes) <= 1:
        return True  # An empty set or a single node is trivially a clique
    return all(v in G[u] for u in nodes for v in nodes if u != v)


def is_maximal_clique(G, clique):
    if not clique:
        return False  # An empty set is not considered maximal
    for node in G.nodes:
        if node not in clique and all(G.has_edge(node, v) for v in clique):
            return False  # Found a larger clique
    return True


def simulated_annealing(G, T, alpha, max_iter, reheat_factor=1.5):
    # Initialize with a random set of connected nodes, starting with a valid small clique to improve convergence
    initial_nodes = random.sample(list(G.nodes), 3)
    if is_clique(G, initial_nodes):
        current_clique = set(initial_nodes)
    else:
        current_clique = {random.choice(list(G.nodes))}  # Wrap the single node in a set

    best_clique = current_clique.copy()
    all_cliques = set()

    for i in range(max_iter):
        T *= alpha
        if T <= 0.001:
            break

        # Neighborhood exploration: Generate neighbors by adding, removing, and swapping nodes
        neighbors = []

        # Add nodes to the clique
        candidates_to_add = [v for v in G.nodes if v not in current_clique and is_clique(G, current_clique | {v})]
        neighbors.extend([current_clique | {v} for v in candidates_to_add])

        # Remove nodes from the clique
        candidates_to_remove = list(current_clique)
        neighbors.extend([current_clique - {v} for v in candidates_to_remove])

        # Swap nodes (remove one, add another)
        for remove_node in current_clique:
            for add_node in G.nodes:
                if add_node not in current_clique:
                    swapped_clique = (current_clique - {remove_node}) | {add_node}
                    if is_clique(G, swapped_clique):
                        neighbors.append(swapped_clique)

        # Select a new state randomly from the neighbors
        if neighbors:
            new_clique = random.choice(neighbors)
        else:
            new_clique = current_clique

        # Accept the new state based on probability
        if len(new_clique) > len(best_clique) and is_maximal_clique(G, new_clique):
            best_clique = new_clique
        else:
            try:
                x = math.exp((len(new_clique) - len(current_clique)) / T)
            except OverflowError:
                x = float('inf')

            if x > random.random():
                current_clique = new_clique

        # Add the new clique to the history if maximal
        if is_maximal_clique(G, new_clique):
            all_cliques.add(frozenset(new_clique))

        # # Propose a new state
        # new_clique = current_clique.copy()
        # # Randomly add or remove a node
        # if random.random() < 0.5:
        #     # Add a node
        #     candidates = [v for v in G.nodes if v not in new_clique and is_clique(G, new_clique | {v})]
        #     if candidates:
        #         new_clique.add(random.choice(candidates))
        # else:
        #     # Remove a node
        #     if new_clique:
        #         new_clique.remove(random.choice(list(new_clique)))
        #
        # # Accept the new state based on probability
        # if is_clique(G, new_clique):
        #     if len(new_clique) > len(best_clique):
        #         best_clique = new_clique
        #     elif math.exp((len(new_clique) - len(current_clique)) / T) > random.random():
        #         current_clique = new_clique
        #
        #     all_cliques.append(new_clique.copy())

        # Reheat the system every 100 iterations
        if i % 100 == 0:
            T *= reheat_factor

    return [set(clique) for clique in all_cliques]


def heuristic_based_crossover(G, parent1, parent2):
    # Start with common nodes (intersection)
    child = parent1 & parent2

    # Add neighbors of the common nodes if they form a valid clique
    common_neighbors = {v for n in child for v in G.neighbors(n) if v not in child}
    for node in common_neighbors:
        if is_clique(G, child | {node}):
            child.add(node)

    # Add high-degree nodes from both parents that maintain clique property
    potential_nodes = sorted(
        (parent1 | parent2) - child,
        key=lambda n: G.degree(n),
        reverse=True
    )
    for node in potential_nodes[:len(potential_nodes) // 2]:
        if is_clique(G, child | {node}):
            child.add(node)

    return child


def genetic_algorithm(G, population_size, mutation_rate, max_iter):
    # Initialize with a random population
    population = [set(random.sample(list(G.nodes), random.randint(1, len(G.nodes)))) for _ in range(population_size)]
    all_cliques = set()

    for _ in range(max_iter):
        # Selection: Select the best half of the population, then tournament selection
        population = sorted(population, key=lambda x: len(x), reverse=True)
        new_population = population[:population_size // 2]

        for i in range(len(new_population) // 2):
            def tournament_selection(population, tournament_size=3):
                # Randomly select 'tournament_size' individuals for the tournament
                tournament_candidates = random.sample(population, tournament_size)

                # Select the best individual from the tournament based on clique size (or fitness)
                parent1 = max(tournament_candidates, key=lambda x: len(x))

                # Ensure the second parent is different, so we don't select the same individual twice
                tournament_candidates.remove(parent1)
                parent2 = max(tournament_candidates, key=lambda x: len(x))

                return parent1, parent2

            parent1, parent2 = tournament_selection(new_population)

            # Crossover: Use heuristic-based crossover
            child = heuristic_based_crossover(G, parent1, parent2)

            if is_clique(G, child) and is_maximal_clique(G, child):
                new_population.append(child)
                all_cliques.add(frozenset(child))

        # # Crossover: Combine two parents to produce children
        # for i in range(0, len(new_population), 2):
        #     parent1, parent2 = new_population[i], new_population[i + 1] if i + 1 < len(new_population) else \
        #         new_population[i]
        #     child = parent1 | parent2
        #     if is_clique(G, child):
        #         new_population.append(child)
        #         all_cliques.append(child.copy())  # Add to the list of cliques
        #     else:
        #         new_population.append(parent1)  # Keep the parent if the crossover doesn't result in a clique

        # Mutation: Mutate the population by adding or removing nodes
        for individual in new_population:
            if random.random() < mutation_rate:
                candidates = [v for v in G.nodes if v not in individual and is_clique(G, individual | {v})]
                if candidates:
                    individual.add(random.choice(candidates))
                    if is_maximal_clique(G, individual):
                        all_cliques.add(frozenset(individual))
            if random.random() < mutation_rate:
                if individual:
                    individual.remove(random.choice(list(individual)))

        # Replace the population with the new one
        population = new_population

    return [set(clique) for clique in all_cliques]


# g = nx.erdos_renyi_graph(n=10, p=0.5)
#
# sa = simulated_annealing(g, T=100, alpha=0.9, max_iter=5000)
# max_size = max(len(clique) for clique in sa)
# max_cliques = [clique for clique in sa if len(clique) == max_size]
# print(max_cliques, max_size)
#
# ga = genetic_algorithm(g, population_size=100, mutation_rate=0.1, max_iter=5000)
# max_size = max(len(clique) for clique in ga)
# max_cliques = [clique for clique in ga if len(clique) == max_size]
# print(max_cliques, max_size)
