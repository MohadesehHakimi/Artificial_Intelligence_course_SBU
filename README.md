# Artificial Intelligence Course Projects — SBU

This repository contains projects and programming assignments related to the **Artificial Intelligence and Expert Systems** course at Shahid Beheshti University.

It is divided into two main sections: projects completed as a student and assignments or project frameworks designed while serving as a teaching assistant. Each item is clearly labeled to distinguish my role.

## Repository Contents

| Category | Project | Main Topics |
| --- | --- | --- |
| Student Work | [Hand of the King — Phase 1](student-work/hand-of-the-king/phase-1-minimax) | Minimax, alpha-beta pruning, heuristic evaluation |
| Student Work | [Hand of the King — Phase 2](student-work/hand-of-the-king/phase-2-genetic-algorithm) | Genetic algorithms, selection, crossover, mutation |
| Student Work | [Maximal Clique](student-work/maximal-clique-metaheuristics) | Simulated annealing, genetic algorithms, Bron–Kerbosch |
| Teaching Assistant Work | [Search Algorithms Assignment](teaching-assistant-work/search-algorithms-assignment) | BFS, Bidirectional IDDFS, UCS, A* |
| Teaching Assistant Work | [XOShift Agent Project](teaching-assistant-work/xoshift-agent-project) | Adversarial search, heuristic design, intelligent agents |

## Student Work

### Hand of the King AI Agents

Two AI agents were developed for the board game **Hand of the King**:

- **Phase 1 — Minimax Agent:** uses Minimax with alpha-beta pruning and a heuristic based on banners, collected house cards, and the remaining cards on the board.
- **Phase 2 — Genetic Algorithm Agent:** uses a genetic algorithm to evolve strategy weights for normal moves, houses, and companion cards.

The game environment, agent implementations, assets, testing utilities, and project reports are included in the corresponding phase directories.

### Maximal Clique Using Metaheuristic Algorithms

This programming assignment explores the maximal-clique problem using **Simulated Annealing** and a **Genetic Algorithm**. The exact Bron–Kerbosch algorithm is used as a reference for comparing execution time and the maximal cliques discovered by the metaheuristic approaches.

## Teaching Assistant Work

### Search Algorithms Programming Assignment

This assignment asks students to implement four search agents in a grid environment containing obstacles, diagonal movement, and teleporters:

- Breadth-First Search
- Bidirectional Iterative Deepening DFS
- Uniform-Cost Search
- A* Search

The environment, visualization tools, map generator, starter code, and assignment document were designed and provided as part of the exercise.

<p align="center">
  <img src="images/search-algorithms-visualization.png"
       alt="Search algorithm visualization showing explored nodes and the final path"
       width="650">
</p>

### XOShift Intelligent Agent Project

This final project is based on **XOShift**, a variation of tic-tac-toe in which players shift rows or columns when placing their pieces. Students are given a complete game framework and are required to implement an intelligent agent under a time limit.

The framework supports multiple board sizes, human and AI players, agent loading, replay recording, and a graphical interface. Students are evaluated based on the quality of their move-selection strategy and heuristic function.

<p align="center">
  <img src="images/xoshift-interface.png"
       alt="XOShift game interface and available game modes"
       width="480">
</p>

## Repository Structure

```text
Artificial_Intelligence_course_SBU/
├── docs/
│   └── images/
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

The projects are implemented in Python and use libraries such as **Pygame**, **NetworkX**, **NumPy**, and **MoviePy**. Individual directories may also contain reports, assignment documents, assets, and their own execution entry points.

## License and Attribution

Code authored by me is provided under the MIT License. Third-party images, fonts, game artwork, and course-related materials remain the property of their respective owners and are included for educational and portfolio purposes.
