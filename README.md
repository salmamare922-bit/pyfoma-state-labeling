# Simplified PyFoma State Labeling Project

## Overview
This project is an independent, simplified implementation inspired by the
`label_states_topology` state-traversal idea discussed in the PyFoma paper.

It does **not** reimplement the complete PyFoma toolkit.

## Features
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Sequential state labels (`q0`, `q1`, ...)
- Prevents repeated discovery in cyclic graphs
- Labels only states reachable from the initial state

## Requirements
- Python 3.8 or newer
- No external packages are required (Python standard library only)

## Run the program
Open a terminal in this folder and run:

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## Run tests

```bash
python -m unittest -v
```

On some Windows installations:

```bash
py -m unittest -v
```

## Example
For the graph `A -> B, C`, `B -> D`, and `C -> E`:

- BFS order: A, B, C, D, E
- DFS order: A, C, E, B, D

DFS order depends on the order in which neighbors are added to the deque.

## Simplifications
This project focuses only on traversal and labeling. It does not implement
the full finite-state compilation and optimization functionality of PyFoma.
