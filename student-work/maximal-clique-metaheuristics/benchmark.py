import time
from collections import Counter

import networkx as nx

from maximal_clique import simulated_annealing, genetic_algorithm


def bron_kerbosch(R, P, X, G):
    # R: currently growing clique
    # P: potential candidates to be added to the clique
    # X: excluded nodes (nodes already tried and rejected)
    # G: the graph (adjacency list)

    # Base case: if P and X are both empty, R is a maximal clique
    if not P and not X:
        return [R]

    cliques = []

    # Choose a pivot node from P ∪ X
    # Pivoting strategy: choose a node with a high degree to reduce the search space
    pivot = max(P.union(X), key=lambda u: len(P & set(G[u])))

    # Iterate through P \ N(pivot) (neighbors of pivot)
    for v in P - set(G[pivot]):
        new_R = R | {v}  # add node v to the current clique
        new_P = P & set(G[v])  # neighbors of v that are still in P
        new_X = X & set(G[v])  # neighbors of v that are already in X
        cliques.extend(bron_kerbosch(new_R, new_P, new_X, G))  # Recurse
        P.remove(v)
        X.add(v)

    return cliques


def find_maximal_cliques(G):
    R = set()  # Currently growing clique
    P = set(G.nodes)  # All nodes are initially in P
    X = set()  # No nodes are excluded initially
    return bron_kerbosch(R, P, X, G)


def calculate_accuracy(found_cliques, correct_cliques):
    # Convert each clique to a frozenset (to handle them as sets)
    correct_clique_counter = Counter(frozenset(clique) for clique in correct_cliques)
    found_clique_counter = Counter(frozenset(clique) for clique in found_cliques)

    # Count matching cliques
    matching_cliques = sum(
        min(correct_clique_counter[clique], found_clique_counter[clique])
        for clique in found_clique_counter
    )

    # Calculate accuracy
    total_correct_cliques = sum(correct_clique_counter.values())
    if total_correct_cliques > 0:
        accuracy = (matching_cliques / total_correct_cliques) * 100
    else:
        accuracy = 0

    return accuracy


# graph_sizes = [5, 10, 15, 20, 25, 30, 40, 50]
graph_sizes = [5, 10]
results = {}

for n in graph_sizes:
    g = nx.erdos_renyi_graph(n=n, p=0.5)

    # Simulated Annealing
    start = time.time()
    sa_result = simulated_annealing(g, T=100, alpha=0.9, max_iter=5000)
    sa_time = time.time() - start

    # Genetic Algorithm
    start = time.time()
    ga_result = genetic_algorithm(g, population_size=100, mutation_rate=0.1, max_iter=5000)
    ga_time = time.time() - start

    # Bron-Kerbosch
    start = time.time()
    bk_result = find_maximal_cliques(g)
    bk_time = time.time() - start

    # Calculate accuracy for SA and GA
    sa_accuracy = calculate_accuracy(sa_result, bk_result)
    ga_accuracy = calculate_accuracy(ga_result, bk_result)

    results[n] = {
        "Simulated Annealing": {"time": sa_time, "clique": sa_result, "accuracy": sa_accuracy},
        "Genetic Algorithm": {"time": ga_time, "clique": ga_result, "accuracy": ga_accuracy},
        "Kerbosch": {"time": bk_time, "clique": bk_result}
    }

for n, res in results.items():
    print(f"Results for n = {n}:")
    for alg, data in res.items():
        print(f"  {alg}: Time = {data['time']:.2f}s, Accuracy = {data.get('accuracy', 100):.2f}%")
    # length of the biggest clique found by bk
    max_size = max(len(clique) for clique in res["Kerbosch"]["clique"])
    print("*" * 50)
