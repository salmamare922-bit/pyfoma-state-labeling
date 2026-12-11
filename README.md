# PyFoma State Labeling - Simplified Implementation

## 1. Project Overview
This project is an independent and simplified Python implementation inspired by the state traversal and labeling algorithm discussed in the PyFoma research paper.

The implementation focuses on labeling reachable states using Breadth-First Search (BFS) and Depth-First Search (DFS).

This project does not reimplement the complete PyFoma toolkit.

## 2. Research Paper
**Title:** PyFoma: A Python Finite-State Compiler Module

**Authors:** Mans Hulden, Michael Ginn, Miikka Silfverberg, and Michael Hammond.

**Publication:** ACL 2024, System Demonstrations, pages 258–265.

**DOI:** https://doi.org/10.18653/v1/2024.acl-demos.24

**Paper:** https://aclanthology.org/2024.acl-demos.24/

**Original Toolkit:** https://github.com/mhulden/pyfoma

## 3. Project Features
- Breadth-First Search (BFS).
- Depth-First Search (DFS).
- Sequential state labeling (q0, q1, ...).
- Prevents repeated discovery of states in cyclic graphs.
- Processes only states reachable from the initial state.
- Validates the traversal strategy.

## 4. Technologies Used
- Python 3.
- Dictionary for graph representation.
- Deque for BFS and DFS traversal.
- Set for tracking discovered states.
- Python unittest for testing.

## 5. Project Files
- `main.py`: Main implementation and example execution.
- `test_main.py`: Contains six unit tests.
- `README.md`: Project documentation.

## 6. Requirements
- Python 3.8 or newer.
- No external packages are required.

## 7. How to Run
Run the main program using: `python main.py`

Run the unit tests using: `python -m unittest -v`

## 8. Example Results
For the following graph:

A → B, C  
B → D  
C → E

Expected traversal orders:
- BFS: A, B, C, D, E
- DFS: A, C, E, B, D

The program assigns sequential labels according to the traversal order.

## 9. Testing
The implementation was tested using six test cases:
1. BFS on a branching graph.
2. DFS on a branching graph.
3. Cycle handling without repeated states.
4. Single-state graph.
5. Unreachable state handling.
6. Invalid traversal strategy.

**Test Result:** 6 tests passed successfully.

## 10. Scope and Limitations
This implementation focuses on state traversal and labeling only.

It is a simplified independent implementation inspired by the paper and does not include the complete functionality of PyFoma, such as finite-state compilation and advanced automata operations.

## 11. Author
Individual CS311 Final Project.
