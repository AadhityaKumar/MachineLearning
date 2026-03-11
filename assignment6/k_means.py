#Aadhitya Kumar
#1001918897
#CSE 4309 - 001
#Assignment 6

#Example run: python k_means_main.py

import numpy as np
import random

def find_means(dots, assignments, k):
    means = []
    for i in range(k):
        clus_num = 0
        small_means = np.zeros(len(dots[0]))
        for j in range(len(assignments)):
            if assignments[j] == i+1:
                for x in range(len(dots[j])):
                    small_means[x] += dots[j][x]
                clus_num += 1
        if clus_num != 0:
            small_means = small_means/clus_num
        means.append(small_means)
    return means




def reassign(means, dots, assignments):
    changes = 0
    for i in range(len(dots)):
        dists = [np.linalg.norm(dots[i] - mean) for mean in means]
        reassignment = np.argmin(dists) + 1
        if reassignment != assignments[i]:
            assignments[i] = reassignment
            changes = 1
    return assignments, changes
            


def k_means(data_file, k, initialization):
    numbers = []
    t = []


    with open(data_file, 'r') as file:
        for line in file:
            data_line = line.split()
            row = []
            for nums in data_line:
                if nums != '\t' and nums != ' ':
                    row.append(float(nums))
            numbers.append(row)

    n2 = np.array(numbers)

    kstar = 1
    assignments = []

    if initialization == "round_robin":

        for s in numbers:
            assignments.append(kstar)
            kstar += 1
            if kstar == k+1:
                kstar = 1
    else:

        for s in numbers:
            assignments.append(random.randint(1, k))


    changes = 1

    while (changes == 1):
        #find means based on assignments
        means = find_means(n2, assignments, k)

        #make reassignments based on means until changes == 0
        assignments, changes = reassign(means, n2, assignments)

    if len(numbers[0]) == 1:
        for v in range(len(numbers)):
            print('%10.4f --> cluster %d' % (numbers[v][0], assignments[v]))
    else:
        for t in range(len(numbers)):
            print("(", end='')

            for c in range(len(numbers[0])):
                print('%10.4f' % (numbers[t][c]), end='')
                if c != len(numbers[0])-1:
                    print(", ", end='')

            print(")", end='')
            print(' --> cluster %d' % (assignments[t]))