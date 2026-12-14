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
    
    fringe = Stack()  
    visited = set() 
    
    start_point = problem.getStartState()
    fringe.push((start_point, []))  
    
    while not fringe.isEmpty():
        position, path = fringe.pop()

        if position in visited:
            continue
            
        visited.add(position)
        
        if problem.isGoalState(position):
            return path
            
        for next_pos, action, _ in problem.getSuccessors(position):
            if next_pos not in visited:
                new_path = path + [action]
                fringe.push((next_pos, new_path))
                
    return [] 


def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    
    search_queue = Queue()  
    explored = set()      
    
    initial_state = problem.getStartState()
    search_queue.push((initial_state, []))  
    explored.add(initial_state)  
    
    while not search_queue.isEmpty():
        current_state, current_path = search_queue.pop()
        
        if problem.isGoalState(current_state):
            return current_path  
            
        for neighbor, action, _ in problem.getSuccessors(current_state):
            if neighbor not in explored:
                explored.add(neighbor)
                path_to_neighbor = current_path + [action]
                search_queue.push((neighbor, path_to_neighbor))
    
    return []  

    util.raiseNotDefined()


def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    
    frontier = PriorityQueue()  
    explored = set()         
    path_costs = {}       
    
    start = problem.getStartState()
    frontier.push((start, []), 0)  
    path_costs[start] = 0         
    
    while not frontier.isEmpty():
        current_state, path = frontier.pop()
        
        if problem.isGoalState(current_state):
            return path
            
        if current_state not in explored:
            explored.add(current_state)
            
            for next_state, action, step_cost in problem.getSuccessors(current_state):
                total_cost = path_costs[current_state] + step_cost
                
                if next_state not in path_costs or total_cost < path_costs[next_state]:
                    path_costs[next_state] = total_cost
                    path_to_next = path + [action]
                    frontier.push((next_state, path_to_next), total_cost)
    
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

    openSet = PriorityQueue()
    initialState = problem.getStartState()
    openSet.push((initialState, [], 0), heuristic(initialState, problem))
    
    bestPathCosts = {initialState: 0}
    expandedNodes = []
    
    while not openSet.isEmpty():
        currentState, pathToState, costToState = openSet.pop()
        
        if problem.isGoalState(currentState):
            return pathToState
        
        if currentState not in bestPathCosts or costToState <= bestPathCosts[currentState]:
            if currentState not in expandedNodes:
                expandedNodes.append(currentState)
            bestPathCosts[currentState] = costToState
            
            for neighbor, action, transitionCost in problem.getSuccessors(currentState):
                pathCost = costToState + transitionCost
                newPath = pathToState + [action]
                
                if neighbor not in bestPathCosts or pathCost < bestPathCosts[neighbor]:
                    bestPathCosts[neighbor] = pathCost
                    estimatedTotalCost = pathCost + heuristic(neighbor, problem)
                    openSet.push((neighbor, newPath, pathCost), estimatedTotalCost)
    
    return []
    
    util.raiseNotDefined()

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
