#Aadhitya Kumar
#1001918897

import tensorflow as tf
import numpy as np
import os
import sys

from uci_data import *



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
    

def nn_keras(directory, dataset, layer_num, units_per_layer, epocH):
    print(tf.__version__)


    correct_classes = []
    cc = []

    # loading the dataset
    (training_set, test_set) = read_uci1(directory, dataset)
    (training_inputs, training_labels) = training_set
    (test_inputs, test_labels) = test_set
    max_value = np.max(np.abs(training_inputs))
    training_inputs  = training_inputs / max_value
    test_inputs = test_inputs/ max_value

    train_file = directory + "/" + dataset + "_training.txt"
    tesT_file = directory + "/" + dataset + "_test.txt"

    subst = "string"

    with open(tesT_file, 'r') as file:
        for line in file:
            data_line = line.split()
            
            if subst in dataset:
                correct_classes.append(map_strings(data_line[-1]))
            else:            
                correct_classes.append(int(data_line[-1]))

    with open(train_file, 'r') as file2:
        for line in file2:
            data_line = line.split()

            if subst in dataset:
                cc.append(map_strings(data_line[-1]))
            else:
                cc.append(int(data_line[-1]))


    n2 = np.array(correct_classes)
    t2 = np.array(cc)

    true_classes1 = t2.T
    true_classes2 = n2.T

    # Creating the model
    input_shape = training_inputs[0].shape
    number_of_classes = np.max([np.max(true_classes1), np.max(true_classes2)]) + 1

    model = tf.keras.Sequential()

    model.add(tf.keras.Input(shape = input_shape))

    for i in range(layer_num-2):
        model.add(tf.keras.layers.Dense(units_per_layer, activation='sigmoid'))

    model.add(tf.keras.layers.Dense(number_of_classes, activation='sigmoid'))

    model.compile(optimizer='adam',
                loss=tf.keras.losses.SparseCategoricalCrossentropy(),
                metrics=['accuracy'])


    # Training the model
    model.fit(training_inputs, true_classes1, epochs=epocH)



    total_inp = 0
    fin_acc = 0
    siz = len(test_inputs[1])

    # applying the model on a specific input vector 
    for i in range(int(len(test_inputs))):
        test_index = i 
        input_vector = test_inputs[test_index,:]
        input_vector = np.reshape(input_vector, (1, siz))
        nn_output = model.predict(input_vector, verbose = 0)
        nn_output = nn_output.flatten()
        total_inp = total_inp + 1

        predicted_class = np.argmax(nn_output)
        actual_class = true_classes2[test_index]

        (indices,) = np.nonzero(nn_output == nn_output[predicted_class])
        number_of_ties = np.prod(indices.shape)

        if (nn_output[actual_class] == nn_output[predicted_class]):
            accuracy = 1.0 / number_of_ties
            fin_acc += accuracy
        else:
            accuracy = 0
            
        print('ID=%5d, predicted=%10s, true=%10s, accuracy=%4.2f' % (i+1, predicted_class, actual_class, accuracy))

    print('classification accuracy=%6.4f\n' % (fin_acc/total_inp))

