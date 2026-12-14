# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List
from util import Stack
from util import Queue 
from util import PriorityQueue

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    
    # Create stack and visited set to track the search process
    fringe = Stack()  # using fringe instead of stack for clarity
    visited = set()   # to keep track of visited states
    
    # Start from the initial position
    start_point = problem.getStartState()
    fringe.push((start_point, []))  # Store state and path
    
    # Loop until we find the goal or run out of paths
    while not fringe.isEmpty():
        # Get current position and path to it
        position, path = fringe.pop()
        
        # Skip if we've already visited this position
        if position in visited:
            continue
            
        # Mark as visited
        visited.add(position)
        
        # Check if we've reached the goal
        if problem.isGoalState(position):
            return path
            
        # Add next positions to stack for later visits
        for next_pos, action, _ in problem.getSuccessors(position):
            if next_pos not in visited:
                new_path = path + [action]
                fringe.push((next_pos, new_path))
                
    return []  # Return empty list if no path is found


def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    
    # Initialize search structures
    search_queue = Queue()  # Queue for managing breadth-first exploration
    explored = set()       # Keep track of explored states
    
    # Begin search from starting point
    initial_state = problem.getStartState()
    search_queue.push((initial_state, []))  # Store (state, path_to_state)
    explored.add(initial_state)  # Mark starting point as explored
    
    # Continue searching until queue is empty
    while not search_queue.isEmpty():
        # Get the next state to explore
        current_state, current_path = search_queue.pop()
        
        # Check if we've found the goal
        if problem.isGoalState(current_state):
            return current_path  # Return the path to goal
            
        # Explore neighboring states
        for neighbor, action, _ in problem.getSuccessors(current_state):
            # Only consider unexplored states
            if neighbor not in explored:
                # Mark as explored immediately to avoid duplicates
                explored.add(neighbor)
                
                # Create path to neighbor and add to queue
                path_to_neighbor = current_path + [action]
                search_queue.push((neighbor, path_to_neighbor))
    
    # No solution found
    return []  # Return empty path if no solution exists

    util.raiseNotDefined()


def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    
    # Initialize search structures
    frontier = PriorityQueue()  # Priority queue for cost-based exploration
    explored = set()           # Track explored states
    path_costs = {}           # Keep track of minimum costs to reach states
    
    # Start the search from initial state
    start = problem.getStartState()
    frontier.push((start, []), 0)  # (state, path_to_state), priority=cost
    path_costs[start] = 0         # Initial state has zero cost
    
    # Continue searching while frontier has unexplored states
    while not frontier.isEmpty():
        # Get the lowest-cost state to explore next
        current_state, path = frontier.pop()
        
        # Return path if goal is reached
        if problem.isGoalState(current_state):
            return path
            
        # Explore state if not already explored
        if current_state not in explored:
            explored.add(current_state)
            
            # Check all neighboring states
            for next_state, action, step_cost in problem.getSuccessors(current_state):
                # Calculate total cost to reach neighbor
                total_cost = path_costs[current_state] + step_cost
                
                # Update path if we found a cheaper route
                if next_state not in path_costs or total_cost < path_costs[next_state]:
                    path_costs[next_state] = total_cost
                    path_to_next = path + [action]
                    frontier.push((next_state, path_to_next), total_cost)
    
    # Return empty path if no solution exists
    return []
    
    util.raiseNotDefined()

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"

    # pq = PriorityQueue()
    # start = problem.getStartState()
    # pq.push((start, [], 0), heuristic(start, problem))
    
    # bestCosts = {start: 0}  # Track best cost to reach each state
    # expanded = []          # Track expanded states in order
    
    # while not pq.isEmpty():
    #     state, actions, currentCost = pq.pop()
        
    #     if problem.isGoalState(state):
    #         return actions
            
    #     # Only expand if we haven't found a better path
    #     if state not in bestCosts or currentCost <= bestCosts[state]:
    #         if state not in expanded:
    #             expanded.append(state)
    #         bestCosts[state] = currentCost
            
    #         for nextState, action, stepCost in problem.getSuccessors(state):
    #             newCost = currentCost + stepCost
    #             newActions = actions + [action]
                
    #             # Add to queue if we haven't seen this state or found a better path
    #             if nextState not in bestCosts or newCost < bestCosts[nextState]:
    #                 bestCosts[nextState] = newCost
    #                 priority = newCost + heuristic(nextState, problem)
    #                 pq.push((nextState, newActions, newCost), priority)
    
    # return []
    

    # Initialize search queue and tracking structures
    openSet = PriorityQueue()
    initialState = problem.getStartState()
    openSet.push((initialState, [], 0), heuristic(initialState, problem))
    
    # Keep track of costs and expansion order
    bestPathCosts = {initialState: 0}
    expandedNodes = []
    
    # Main search loop
    while not openSet.isEmpty():
        # Get next most promising state
        currentState, pathToState, costToState = openSet.pop()
        
        # Check if we've reached the goal
        if problem.isGoalState(currentState):
            return pathToState
        
        # Process state if it's worth expanding
        if currentState not in bestPathCosts or costToState <= bestPathCosts[currentState]:
            # Track expansion order
            if currentState not in expandedNodes:
                expandedNodes.append(currentState)
            bestPathCosts[currentState] = costToState
            
            # Explore neighboring states
            for neighbor, action, transitionCost in problem.getSuccessors(currentState):
                pathCost = costToState + transitionCost
                newPath = pathToState + [action]
                
                # Add neighbor to open set if path is better
                if neighbor not in bestPathCosts or pathCost < bestPathCosts[neighbor]:
                    bestPathCosts[neighbor] = pathCost
                    estimatedTotalCost = pathCost + heuristic(neighbor, problem)
                    openSet.push((neighbor, newPath, pathCost), estimatedTotalCost)
    
    # No path found
    return []
    
    util.raiseNotDefined()

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
