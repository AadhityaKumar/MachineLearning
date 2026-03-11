#Aadhitya Kumar
#1001918897
#CSE 4309 - 001
#Assignment 8

#Example run: python passive_q_learning_main.py

import random

class State:
    def __init__(self, reward, utility, x, y, prob, isNull, isTerminal):

        self.reward = reward
        self.utility = utility
        self.x = x
        self.y = y
        self.prob = prob
        self.isNull = isNull
        self.isTerminal = isTerminal
        #Nsa and Q tables are stored within each State
        self.Nsa = [0, 0, 0, 0]
        self.q = [0, 0, 0, 0, 0]

def SenseStateAndReward(env, x, y, non_term_rew, states):
    #If environment position is already in states, return.
    for ss in states:
        if ss.x == x and ss.y == y:
            if env[x][y] == "." or env[x][y] == "I":
                ss.reward = non_term_rew
            else:
                ss.reward = float(env[x][y])

            return ss, states

    #Assign nt reward or max reward based on environment
    if env[x][y] == "." or env[x][y] == "I":
        sprime = State(non_term_rew, 0, x, y, 0, False, False)
        states.append(sprime)
        return sprime, states
    else:
        sprime = State(float(env[x][y]), 0, x, y, 0, False, True)
        states.append(sprime)
        return sprime, states


def ExecuteAction(a, env, x, y):
    #slots and move variables used to determine direction. 80% chance of correct action (x) and 20% chance of incorrect action (z or y)
    slots = ["x", "x", "x", "x", "x", "x", "x", "x", "z", "y"]
    move = random.randint(0, 9)

    #Reset position to x or y if hitting a blocked state
    if (a == 0 and slots[move] == "x") or (a == 2 and slots[move] == "z") or (a == 3 and slots[move] == "z"):
        y += 1
        if env[x][y] == "X":
            y -= 1
        return x, y
    elif (a == 1 and slots[move] == "x") or (a == 2 and slots[move] == "y") or (a == 3 and slots[move] == "y"):
        y -= 1
        if env[x][y] == "X":
            y += 1
        return x, y
    elif (a == 2 and slots[move] == "x") or (a == 0 and slots[move] == "z") or (a == 1 and slots[move] == "z"):
        x -= 1
        if env[x][y] == "X":
            x += 1
        return x, y
    elif (a == 3 and slots[move] == "x") or (a == 0 and slots[move] == "y") or (a == 1 and slots[move] == "y"):
        x += 1
        if env[x][y] == "X":
            x -= 1
        return x, y

def AgentModel_QLearning(gamma, initialX, initialY, env, non_term_rew, num_of_moves, actions):
    x = initialX
    y = initialY
    states = []
    o = 0

    while o < num_of_moves:
        s = State(0, 0, 0, 0, 0, True, False)
        #Setting s to null also resets r and a to null
        x = initialX
        y = initialY
        a = 2
        while True:
            #Find values of current state
            sprime, states = SenseStateAndReward(env, x, y, non_term_rew, states)

            #Update and break if terminal
            s, sprime = Q_Learning_Update(s, a, sprime, gamma)
            if sprime.isTerminal == True:
                break

            #Determine and execute action a
            a = int(actions[x][y])
            x, y = ExecuteAction(a, env, x, y)
            s = sprime
            o += 1
    return states

def Q_Learning_Update(s, a, sprime, gamma):
    if sprime.isTerminal == True:
        sprime.q[4] = sprime.reward
        #Terminal state has highest gain from doing nothing
    if s.isNull == False:
        s.Nsa[a] += 1
        c = 20/(19+s.Nsa[a])
        s.q[a] = (1-c) * s.q[a] + c * (s.reward + gamma * max(sprime.q))
        #Calculate Q[s, a]
    return s, sprime

def policyFinder(s, i, j, a, blocked_states):

    #Find utilities for all directions
    if i == 0 or [i-1, j] in blocked_states:
        utility_up = s[i][j]
    else:
        utility_up = s[i-1][j]

    if i == len(s) - 1 or [i+1, j] in blocked_states:
        utility_down = s[i][j]
    else:
        utility_down = s[i+1][j]

    if j == 0 or [i, j-1] in blocked_states:
        utility_left = s[i][j]
    else:
        utility_left = s[i][j-1]

    if j == len(s[0]) - 1 or [i, j+1] in blocked_states:
        utility_right = s[i][j]
    else:
        utility_right = s[i][j+1]

    for x in range(len(a)):
        if a[x] == ">":
            utility_right2 = utility_right * 0.8 + utility_down * 0.1 + utility_up * 0.1
        if a[x] == "<":
            utility_left2 = utility_left * 0.8 + utility_down * 0.1 + utility_up * 0.1
        if a[x] == "^":
            utility_up2 = utility_up * 0.8 + utility_left * 0.1 + utility_right * 0.1
        if a[x] == "v":
            utility_down2 = utility_down * 0.8 + utility_left * 0.1 + utility_right * 0.1

    selected_move = max(utility_up2, utility_right2, utility_left2, utility_down2)

    if selected_move == utility_right2:
        return ">"
    if selected_move == utility_left2:
        return "<"
    if selected_move == utility_up2:
        return "^"
    if selected_move == utility_down2:
        return "v"

def AgentModel_Q_Learning_Passive(environment_file, actions_file, non_terminal_reward, gamma, moves):
    environment = []
    blocked_states = []
    actions = []
    blockedx = 0
    blockedy = 0
    initialx = 0
    initialy = 0


    with open(environment_file, 'r') as file:
        for line in file:
            lines = []
            line2 = []
            line2.append("X")
            dataline = line.strip().split(",")

            lines.append("X")
            blockedy += 1
            for nums in dataline:
                if len(environment) == 0:
                    line2.append("X")
                lines.append(nums.replace(" ", ""))
                if nums == "I":
                    initialx = blockedx
                    initialy = blockedy
                blockedy += 1
            lines.append("X")
            line2.append("X")

            if len(environment) == 0:
                    environment.append(line2)
                    blockedx += 1
            environment.append(lines)
            blockedx += 1
            blockedy = 0

        #Read actions
        with open(actions_file, 'r') as file:
            for line in file:
                lines = []
                line2 = []
                line2.append("X")
                dataline = line.strip().split(",")

                lines.append("X")
                blockedy += 1
                for nums in dataline:
                    if len(actions) == 0:
                        line2.append("X")
                    nums = nums.replace(" ", "")
                    if nums == ">":
                        lines.append("0")
                    elif nums == "<":
                        lines.append("1")
                    elif nums == "^":
                        lines.append("2")
                    elif nums == "v":
                        lines.append("3")
                    else:
                        lines.append(5)
                    
                    blockedy += 1
                lines.append("X")
                line2.append("X")

                if len(actions) == 0:
                        actions.append(line2)
                        blockedx += 1
                actions.append(lines)
                blockedx += 1
                blockedy = 0

    line3 = []
    for i in range(len(environment[0])):
        line3.append("X")
    environment.append(line3)
    actions.append(line3)

    #Main function
    final = AgentModel_QLearning(gamma, initialx, initialy, environment, non_terminal_reward, moves, actions)

    #Organize into neater arrays
    finalfinalfinal = []
    for i in range(1, len(environment)-1):
        finalfinal = []
        for j in range(1, len(environment[0])-1):
            if environment[i][j] == "X":
                finalfinal.append(0)
                blocked_states.append([i-1,j-1])
            else:
                for gg in final:
                    if gg.x == i and gg.y == j:
                        if gg.isTerminal == True:
                            finalfinal.append(gg.q[4])
                        else:
                            tt = max(gg.q)
                            finalfinal.append(tt)
        finalfinalfinal.append(finalfinal)

    actions = [">", "<", "^", "v"]

    #Print results
    print("utilities:")
    for i in range(len(finalfinalfinal)):
        for j in range(len(finalfinalfinal[0])):
            print(f"{finalfinalfinal[i][j]:6.3f}", end=" ")
        print()
    print()


