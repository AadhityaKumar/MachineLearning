#Aadhitya Kumar
#1001918897


import math
import numpy as np
from collections import Counter


def map_strings(st):
    if st == "zero" or st == "class0":
        return 0
    if st == "one" or st == "class1":
        return 1
    if st == "two" or st == "class2":
        return 2
    if st == "three" or st == "class3":
        return 3
    if st == "four" or st == "class4":
        return 4
    if st == "five" or st == "class5":
        return 5
    if st == "six" or st == "class6":
        return 6
    if st == "seven" or st == "class7":
        return 7
    if st == "eight" or st == "class8":
        return 8
    if st == "nine" or st == "class9":
        return 9
    if st == "ten" or st == "class10":
        return 10
    if st == "eleven" or st == "class8":
        return 11
    else:
        return int(st)

def ret_norm_arr(training_file, means, stds):
    examples = []
    row2 = []
    subst = "string"
    with open(training_file, 'r') as file:
        for line in file:
            numbers = line.split()
            if numbers:
                fts = [float(x) for x in numbers[:-1]]
                examples.append(fts)
                if subst in training_file:
                    row2.append(float(map_strings(numbers[-1])))
                else:
                    row2.append(float(numbers[-1]))
           

    row_size = len(examples[1])

    ex = np.array(examples)
    mns = []
    sds = []


    tot = 0
    std_tot = 0
    if means == [] and stds == []:

        for i in range(row_size):

            tot = 0
            std_tot = 0

            for j in range(len(ex)):
                tot += ex[j][i]
            
            mean = tot / len(ex)

            for j in range(len(ex)):
                std_tot += pow((ex[j][i] - mean), 2)
            std_dev = math.sqrt(std_tot / (len(ex) - 1))
            if std_dev == 0:
                std_dev = 1
            
            for j in range(len(ex)):
                ex[j][i] = (ex[j][i]-mean)/std_dev
            mns.append(mean)
            sds.append(std_dev)

        return ex, row2, mns, sds

    else:
        for i in range(row_size):
            for j in range(len(ex)):
                ex[j][i] = (ex[j][i]-means[i])/stds[i]
        return ex, row2

def knn_classify(training_file, test_file, knn):
    empty = []

    training_arr, training_labels, m, s = ret_norm_arr(training_file, empty, empty)
    test_arr, test_labels = ret_norm_arr(test_file, m, s)

    accuracies = []

    for i in range(len(test_arr)):
        results = []
        k_closest = []

        for j in range(len(training_arr)):

            lv = math.sqrt(sum(pow((test_arr[i] - training_arr[j]), 2)))
            results.append([lv, training_labels[j]])

        results.sort(key=lambda x: x[0])
        k_closest = [label for _, label in results[:knn]]
        selected = Counter(k_closest)
        max_selected = max(selected.values())

        tieCount = [label for label, count in selected.items() if count == max_selected]
        winner = min(tieCount)

        if len(tieCount) == 1:
            if winner == test_labels[i]:
                accuracy = 1
            else:
                accuracy = 0 
        else:
            if test_labels[i] in tieCount:
                accuracy = 1/len(tieCount)
            else:
                accuracy = 0
        
        print('ID=%5d, predicted=%10s, true=%10s, accuracy=%4.2f' % (i+1, int(winner), int(test_labels[i]), accuracy))
        accuracies.append(accuracy)

    print("classification accuracy = " + str(round((sum(accuracies) / len(accuracies)), 4)))