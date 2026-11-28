# Artificial Intelligence Course Projects — SBU

This repository contains projects and programming assignments related to the **Artificial Intelligence and Expert Systems** course at Shahid Beheshti University.

The repository is divided into two parts: work completed as a student and assignments or projects designed while serving as a teaching assistant. Each item is labeled clearly to distinguish my role.

## Repository Contents

| Category | Project | Main Topics |
| --- | --- | --- |
| Student Work | Hand of the King — Phase 1 | Minimax, alpha-beta pruning, heuristic evaluation |
| Student Work | Hand of the King — Phase 2 | Genetic algorithms, selection, crossover, mutation |
| Student Work | Maximal Clique | Simulated annealing, genetic algorithms, Bron–Kerbosch |
| Teaching Assistant Work | Search Algorithms Assignment | BFS, Bidirectional IDDFS, UCS, A* |
| Teaching Assistant Work | XOShift Agent Project | Adversarial search, heuristic design, intelligent agents |

## Student Work

### Hand of the King AI Agents

Two agents were developed for the board game **Hand of the King**:

- **Phase 1 — Minimax Agent:** uses Minimax with alpha-beta pruning and a heuristic based on banners, collected house cards, and remaining cards.
- **Phase 2 — Genetic Algorithm Agent:** uses a genetic algorithm to evolve weights for normal moves, houses, and companion cards.

The game environment, agent implementations, assets, and project reports are included in the corresponding phase directories.

### Maximal Clique Using Metaheuristic Algorithms

This programming assignment explores the maximal-clique problem using **Simulated Annealing** and a **Genetic Algorithm**. The exact Bron–Kerbosch algorithm is used as a reference for comparing execution time and the cliques discovered by the metaheuristic approaches.

## Teaching Assistant Work

### Search Algorithms Programming Assignment

This assignment asks students to implement four search agents in a grid environment containing obstacles, diagonal movement, and teleporters:

- Breadth-First Search
- Bidirectional Iterative Deepening DFS
- Uniform-Cost Search
- A* Search

The environment, visualization tools, map generator, starter code, and assignment document were designed and provided as part of the exercise.

### XOShift Intelligent Agent Project

This final project is based on **XOShift**, a variation of tic-tac-toe in which players shift rows or columns when placing their pieces. Students are given a complete game framework and implement an intelligent agent under a time limit.

The framework supports multiple board sizes, human and AI players, agent loading, replay recording, and a graphical interface. Students are evaluated based on the quality of their move-selection strategy and heuristic function.

## Structure

```text
Artificial_Intelligence_course_SBU/
├── student-work/
│   ├── hand-of-the-king/
│   │   ├── phase-1-minimax/
│   │   └── phase-2-genetic-algorithm/
│   └── maximal-clique-metaheuristics/
└── teaching-assistant-work/
    ├── search-algorithms-assignment/
    └── xoshift-agent-project/
```

## Technologies

The projects are implemented in Python and use libraries such as **Pygame**, **NetworkX**, **NumPy**, and **MoviePy**. Individual directories may contain their own reports, assignment documents, assets, and execution entry points.

