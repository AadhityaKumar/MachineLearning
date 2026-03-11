#Aadhitya Kumar
#1001918897
#CSE 4309 - 001
#Assignment 7

#Example run: python value_iteration_main.py

import copy

def Bellman(s, a, i, j, blocked_states):
    results = []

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
        utility = 0
        if a[x] == ">":
            utility = utility_right * 0.8 + utility_down * 0.1 + utility_up * 0.1
        if a[x] == "<":
            utility = utility_left * 0.8 + utility_down * 0.1 + utility_up * 0.1
        if a[x] == "^":
            utility = utility_up * 0.8 + utility_left * 0.1 + utility_right * 0.1
        if a[x] == "v":
            utility = utility_down * 0.8 + utility_left * 0.1 + utility_right * 0.1
        results.append(utility)

    return max(results)

def policyFinder(s, i, j, a, blocked_states):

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



def valueIteration(s, a, y, blocked_states, k):
    uprime = []

    for i in range(len(s)):
        usmall = []
        for j in range(len(s[0])):
            usmall.append(0.00)      
        uprime.append(usmall)

    for i in range(k+1):
        u = copy.deepcopy(uprime)
        for i in range(len(s)):
            for j in range(len(s[0])):
                if [i, j] not in blocked_states:
                    if abs(s[i][j]) == 1.00:
                        uprime[i][j] = s[i][j]
                    else:
                        uprime[i][j] = s[i][j] + y * Bellman(u, a, i, j, blocked_states)

    return uprime


def value_iteration(environment_file, non_terminal_reward, gamma, k):
    numbers = []
    blocked_states = []
    blockedx = 0
    blockedy = 0

    with open(environment_file, 'r') as file:
        for line in file:
            lines = []
            dataline = line.strip().split(",")

            for nums in dataline:
                if nums == "X":
                    lines.append(0.00)
                    blocked_states.append([blockedx, blockedy])
                elif nums == ".":
                    lines.append(non_terminal_reward)
                else:
                    lines.append(float(nums))
                blockedy += 1

            numbers.append(lines)
            blockedx += 1
            blockedy = 0


    actions = [">", "<", "^", "v"]


    utilities = valueIteration(numbers, actions, gamma, blocked_states, k)

    print("utilities:")
    for i in range(len(numbers)):
        for j in range(len(numbers[0])):
            print(f"{utilities[i][j]:6.3f}", end=" ")
        print()
    print()

    print("Policy:")
    for i in range(len(numbers)):
        for j in range(len(numbers[0])):
            if [i, j] in blocked_states:
                print("%6s" % "x", end=" ")
            elif abs(utilities[i][j]) == 1.00:
                print("%6s" % "o", end=" ")
            else:
                print("%6s" % policyFinder(utilities, i, j, actions, blocked_states), end=" ")
        print()

"""
def ADP(prev_state, prev_action, curr_state, reward, policy, discount, k, states, rewards, utilities, p, nsa, nsat, x, y):
    if curr_state not in states:
        curr_state.reward = reward
        curr_state.utility = reward
        states.append(curr_state)
    elif curr_state is not None:
        if [prev_state, prev_action] in nsa:
            nsa[prev_state][prev_action] += 1
        else:
            nsa[prev_state][prev_action] = 1

        if [prev_state, prev_action, curr_state] in nsa:
            nsa[prev_state][prev_action][curr_state] += 1
        else:
            nsa[prev_state][prev_action][curr_state] = 1
        
        for t in states:
            t.prob = nsa[prev_state][prev_action][curr_state] / nsa[prev_state][prev_action]
        
        states = PolicyEvaluation(states, discount, policy, k)
"""
