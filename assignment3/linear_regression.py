#Aadhitya Kumar
#1001918897
#CSE 4309 - 001
#Assignment 3

#Example run: python linear_regression_main.py

import numpy as np

def linear_regression(training_file, test_file, degree, l):
    numbers = []
    t = []
    row_size = 0

    with open(training_file, 'r') as file:
        for line in file:
            data_line = line.split()
            row = []
            row.append(1.0)
            for nums in data_line:
                if nums == data_line[-1]:
                    t.append(float(nums))
                elif nums != '\t' and nums != ' ':
                    for x in range(degree):
                        row.append(pow(float(nums), x+1))
            numbers.append(row)

    n2 = np.array(numbers)
    t2 = np.array(t)

    row_size = len(numbers[1])

    #identity matrix
    ii = np.identity(n2.shape[1])

    #Weight formula
    w = np.linalg.pinv(n2.T @ n2 + l * ii) @ (n2.T @ t2)

    for b in range(len(w)):
        print("w" + str(b) + " = " + str(round(w[b], 4)))


    numbers2 = []
    t3 = []

    with open(test_file, 'r') as file:
        for line in file:
            data_line = line.split()
            row = []
            row.append(1.0)
            for nums in data_line:
                if nums == data_line[-1]:
                    t3.append(float(nums))
                elif nums != '\t' and nums != ' ':
                    for x in range(degree):
                        row.append(pow(float(nums), x+1))
            numbers2.append(row)

    n3 = np.array(numbers2)
    t4 = np.array(t3)
    output = 0

    for g in range(len(n3)):
        output = 0

        #output formula
        for o in range(row_size):
            output += (n3[g][o] * w[o])

        print("ID = " + str("{:5d}".format(g+1)) + ", output = " + str("{:14.4f}".format(output)) + ", target value = " + str("{:10.4f}".format(t4[g])) + ", squared error = " + str("{:.4f}".format(pow(t4[g] - output, 2))))

if __name__ == "__main__":
    print("stuff I don't need")