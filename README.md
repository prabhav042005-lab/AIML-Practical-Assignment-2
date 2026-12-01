
# AIML Practical Assignment 2

## Title
Implementation of A* (A-Star) Algorithm

## Problem Statement
Write a Python program to implement the A* algorithm to find
the least-cost path between a start node and a goal node.

## Objective
To find the optimal path from start node A to goal node G
in a weighted graph using heuristic search.

## Algorithm
1. Initialize the priority queue with the start node.
2. Set the start node's path cost g(n) to zero.
3. Select the node with the lowest f(n) = g(n) + h(n).
4. If the goal is reached, reconstruct the path.
5. Otherwise, explore neighboring nodes and update their costs.
6. Repeat until the goal is found or no path exists.

## Technologies Used
- Python
- heapq (priority queue)

## Result
Optimal path: A -> E -> D -> G
Total path cost: 10

## Complexity Analysis
Time Complexity: O(b^d)
Space Complexity: O(b^d)

Where b is the branching factor and d is the depth
of the optimal solution, as described in the assignment.

## Conclusion
The A* algorithm finds a least-cost path by combining
the actual path cost and a heuristic estimate.
