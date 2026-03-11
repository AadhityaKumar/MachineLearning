#Aadhitya Kumar
#1001918897
#CSE 4309 - 001
#Assignment 2

#Example run: py naive_bayes.py yeast_training.txt yeast_test.txt

import math
import sys

numbers = []
classProb = []
row_size = 0

num_of_objects = 0

with open(sys.argv[1], 'r') as file:
    for line in file:
        row = []
        data_line = line.split(' ')
        for nums in data_line:
            if nums != '':
                row.append(float(nums))

        while len(numbers) < int(row[-1]):
            numbers.append([])

        numbers[int(row[-1])-1].append(row)
        num_of_objects += 1
        

row_size = len(numbers[1][1]) - 1
attributesStats = []
tot = 0
std_tot = 0
num_of_classes = len(numbers)


for v in range(num_of_classes):

    class_ind = len(numbers[v])
    classProb.append(class_ind/num_of_objects)

    for i in range(row_size):

        means_and_stds = []

        tot = 0
        std_tot = 0

        #get mean a standard deviation for all class attributes

        for j in range(class_ind):
            tot += numbers[v][j][i]
        
        mean = tot / len(numbers[v])

        for j in range(class_ind):
            std_tot += pow((numbers[v][j][i] - mean), 2)
            std_dev = math.sqrt(std_tot / (class_ind - 1))
            if std_dev < 0.01:
                std_dev = 0.01

        print("Class " + str(v+1) + " attribute " + str(i + 1) + ": " + "mean = " + str(round(mean, 2)) + ", std = " + str(round(std_dev, 2)))

        means_and_stds.append(mean)
        means_and_stds.append(std_dev)
        attributesStats.append(means_and_stds)

ObjID = 0
accuracies = []

with open(sys.argv[2], 'r') as file:
    for line in file:

        argmax = []
        numerator = []
        attrs = 0
        pxCk = 1
        row2 = []

        data_line = line.split(' ')
        for nums in data_line:
            if nums != '':
                row2.append(float(nums))

        for s in range(num_of_classes):
            attrs = s * row_size
            pxCk = 1
            for attr in range(len(row2)-1):
                mean1 = attributesStats[attrs][0]
                std1  = attributesStats[attrs][1]

                #Gaussian formula
                pxCk *= (1 / (math.sqrt(2 * math.pi) * std1)) * math.exp(-1 * ((row2[attr] - mean1) ** 2) / (2 * (std1 ** 2)))
                attrs += 1
            numerator.append((pxCk * classProb[s]))
        
        #Sum Rule
        e = sum(numerator)

        #Bayes Theorem
        argmax = [num / e for num in numerator]

        #Look for highest value (classifier)
        pCkx = max(argmax)



        estimatedClass = argmax.index(pCkx)+1

        if estimatedClass == row2[-1]:
            accuracy = 1
        else:
            accuracy = 0

        tieCount = argmax.count(pCkx)
        if tieCount > 1:
            accuracy = 1/tieCount

        print("ID = " + str(ObjID + 1) + ", predicted= " + str(estimatedClass) + ", probability = " + str(round(pCkx, 4)) + ", true= " + str(row2[-1]) + ", accuracy=" + str(accuracy))
        ObjID += 1
        accuracies.append(accuracy)

print("classification accuracy = " + str(round((sum(accuracies) / len(accuracies)), 4)))


                
            
                

