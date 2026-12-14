# multiAgents.py
# --------------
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


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """

        "*** YOUR CODE HERE ***"
        
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        pacman_position = successorGameState.getPacmanPosition()
        remaining_food = successorGameState.getFood()
        ghost_states = successorGameState.getGhostStates()
        ghost_timer = [ghostState.scaredTimer for ghostState in ghost_states]

        total_score = successorGameState.getScore()

        available_food = remaining_food.asList()
        if available_food:

            closest_food_distance = min([manhattanDistance(pacman_position, food) for food in available_food])
            total_score += 1.0 / closest_food_distance

        for ghost in ghost_states:
            ghost_position = ghost.getPosition()
            distance_to_ghost = manhattanDistance(pacman_position, ghost_position)
            if distance_to_ghost < 2:
                total_score -= 500  

        return total_score

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        
        def minimax(state, depth, agentIndex):
            
            if state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            
            if depth == 0 and agentIndex == 0:
                return self.evaluationFunction(state)
            
            possibleMoves = state.getLegalActions(agentIndex)
            
            if agentIndex == 0:  
                bestValue = float("-inf")

                for move in possibleMoves:
                    nextState = state.generateSuccessor(agentIndex, move)
                    moveValue = minimax(nextState, depth, 1) 
                    bestValue = max(bestValue, moveValue)
                return bestValue
                
            else: 
                bestValue = float("inf")
                nextAgent = agentIndex + 1
               
                if nextAgent == state.getNumAgents():
                    nextAgent = 0 
                    depth = depth - 1  
    
                for move in possibleMoves:
                    nextState = state.generateSuccessor(agentIndex, move)
                    moveValue = minimax(nextState, depth, nextAgent)
                    bestValue = min(bestValue, moveValue)
                return bestValue
        
        possibleActions = gameState.getLegalActions(0)
        bestScore = float("-inf")
        bestMove = None
        
        for action in possibleActions:
            nextState = gameState.generateSuccessor(0, action)
            score = minimax(nextState, self.depth, 1)  
      
            if score > bestScore:
                bestScore = score
                bestMove = action
                
        return bestMove
        

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        
        def alphaBetaValue(state, depth, agentIndex, alpha, beta):
            if state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            
            if depth == 0 and agentIndex == 0:
                return self.evaluationFunction(state)
                
            legalMoves = state.getLegalActions(agentIndex)
            
            if agentIndex == 0:
                value = float("-inf")
                for action in legalMoves:
                    successor = state.generateSuccessor(agentIndex, action)
                    value = max(value, alphaBetaValue(successor, depth, 1, alpha, beta))
                    if value > beta:
                        return value
                    alpha = max(alpha, value)
                return value
                
            else:
                value = float("inf")
                nextAgent = agentIndex + 1
                if nextAgent == state.getNumAgents():
                    nextAgent = 0
                    depth = depth - 1
                for action in legalMoves:
                    successor = state.generateSuccessor(agentIndex, action)
                    value = min(value, alphaBetaValue(successor, depth, nextAgent, alpha, beta))
                    if value < alpha:
                        return value
                    beta = min(beta, value)
                return value

        actions = gameState.getLegalActions(0)
        bestValue = float("-inf")
        bestAction = None
        alpha = float("-inf")
        beta = float("inf")
        
        for action in actions:
            successor = gameState.generateSuccessor(0, action)
            value = alphaBetaValue(successor, self.depth, 1, alpha, beta)
            if value > bestValue:
                bestValue = value
                bestAction = action
            alpha = max(alpha, value)
            
        return bestAction

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        
        def expectimax(gameState, currentDepth, agentIndex):
            if gameState.isWin() or gameState.isLose():
                return self.evaluationFunction(gameState)
                
            if currentDepth == 0 and agentIndex == 0:
                return self.evaluationFunction(gameState)
                
            possibleMoves = gameState.getLegalActions(agentIndex)
            
            if agentIndex == 0:
                maxValue = float("-inf")
                for move in possibleMoves:
                    nextState = gameState.generateSuccessor(agentIndex, move)
                    moveValue = expectimax(nextState, currentDepth, 1)  
                    maxValue = max(maxValue, moveValue)
                return maxValue
                
            else:
                totalValue = 0
                nextAgent = agentIndex + 1
                if nextAgent == gameState.getNumAgents():
                    nextAgent = 0  
                    currentDepth = currentDepth - 1  
                
                moveCount = len(possibleMoves)
                for move in possibleMoves:
                    nextState = gameState.generateSuccessor(agentIndex, move)
                    moveValue = expectimax(nextState, currentDepth, nextAgent)
                    totalValue += moveValue / moveCount
                return totalValue
        
        legalActions = gameState.getLegalActions(0)  
        bestValue = float("-inf")
        bestMove = None
        
        for action in legalActions:
            nextState = gameState.generateSuccessor(0, action)
            moveValue = expectimax(nextState, self.depth, 1)
       
            if moveValue > bestValue:
                bestValue = moveValue
                bestMove = action
                
        return bestMove
    

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"

    pacmanPosition = currentGameState.getPacmanPosition()
    foodGrid = currentGameState.getFood()
    ghostStates = currentGameState.getGhostStates()
    scaredTimers = [ghost.scaredTimer for ghost in ghostStates]
    powerPellets = currentGameState.getCapsules()
    
    totalScore = currentGameState.getScore()
    
    if currentGameState.isWin(): return float("inf")
    if currentGameState.isLose(): return float("-inf")
    
    remainingFood = foodGrid.asList()
    if remainingFood:
        distanceToClosestFood = min([manhattanDistance(pacmanPosition, food) for food in remainingFood])
        totalScore += 10.0 / (distanceToClosestFood + 1)
        totalScore -= len(remainingFood) * 4
    
    if powerPellets:
        distanceToClosestPellet = min([manhattanDistance(pacmanPosition, pellet) for pellet in powerPellets])
        totalScore += 20.0 / (distanceToClosestPellet + 1)
    totalScore -= len(powerPellets) * 10
    
    for ghostIndex, ghost in enumerate(ghostStates):
        distanceToGhost = manhattanDistance(pacmanPosition, ghost.getPosition())
        
        if scaredTimers[ghostIndex] > 0:
            totalScore += 200.0 / (distanceToGhost + 1)
        else:
            if distanceToGhost <= 1:    
                totalScore -= 500
            elif distanceToGhost <= 2:  
                totalScore -= 200
            elif distanceToGhost <= 3:   
                totalScore -= 100
            else:                       
                totalScore -= 10         
    
    return totalScore

# Abbreviation
better = betterEvaluationFunction
