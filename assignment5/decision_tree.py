#Aadhitya Kumar
#1001918897

import numpy as np
import random

class tree_node:
    def __init__(self, attribute, threshold, nodeid, gain, tree_id, right_child=None, left_child=None):
        self.attribute = attribute
        self.threshold = threshold
        self.nodeid = nodeid
        self.gain = gain
        self.tree_id = tree_id
        self.right_child = right_child
        self.left_child = left_child

class leaf_node:
    def __init__(self, class_of_node, prob):
        self.class_of_node = class_of_node
        self.prob = prob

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

def INFORMATION_GAIN(examples, a, threshold):
    examples = np.array(examples)
    y = examples[:, -1]
    x = examples[:, a]

    values, counts = np.unique(y, return_counts=True)
    probs = counts / len(y)
    entropy = -np.sum(probs * np.log2(probs))

    left_mask = x < threshold
    right_mask = ~left_mask

    if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
        return 0

    def subset_entropy(sub_y):
        vals, cts = np.unique(sub_y, return_counts=True)
        p = cts / np.sum(cts)
        return -np.sum(p * np.log2(p))

    left_entropy = subset_entropy(y[left_mask])
    right_entropy = subset_entropy(y[right_mask])

    info_gain = entropy - (
        (np.sum(left_mask) / len(y)) * left_entropy +
        (np.sum(right_mask) / len(y)) * right_entropy
    )
    return info_gain

def tree_test(example, tree):
    while isinstance(tree, tree_node):
        if example[tree.attribute] < tree.threshold:
            tree = tree.left_child
        else:
            tree = tree.right_child
    return tree


def DISTRIBUTION(examples):
    counts = []
    just_classes = []
    for i in examples:
        if i[-1] not in counts:
            counts.append([i[-1], 1])
            just_classes.append(i[-1])
        else:
            for j in range(len(counts)):
                if i[-1] == counts[j][0]:
                    counts[j][1] += 1
    
    dists = []
    tot = len(examples)

    for k in counts:
        dists.append(k[1]/tot)

    return leaf_node(dists, just_classes)

def CHOOSE_ATTRIBUTE_RAND(examples, attributes):
    max_gain = -1
    a = random.choice(attributes)
    best_threshold = -1
    attribute_values = [row[a] for row in examples]
    l = min(attribute_values)
    m = max(attribute_values)
    for k in range(1, 50):
        threshold = l + ((k*(m-l))/51)
        gain = INFORMATION_GAIN(examples, a, threshold)
        if gain > max_gain:
            max_gain = gain
            best_threshold = threshold
    return(a, best_threshold, max_gain)

def CHOOSE_ATTRIBUTE(examples, attributes):
    max_gain = -1
    best_attribute = -1
    best_threshold = -1
    for a in attributes:
        attribute_values = [row[a] for row in examples]
        l = min(attribute_values)
        m = max(attribute_values)
        for k in range(1, 50):
            threshold = l + ((k*(m-l))/51)
            gain = INFORMATION_GAIN(examples, a, threshold)
            if gain > max_gain:
                max_gain = gain
                best_attribute = a
                best_threshold = threshold
    return(best_attribute, best_threshold, max_gain)


def DTL_TopLevel(attributes, examples, pruning_thr, option, tree_id):

    default = DISTRIBUTION(examples)
    return DTL(examples, attributes, default, pruning_thr, 1, option, tree_id)

def DTL(examples, attributes, default, pruning_thr, nodeid, option, tree_id):
    examples_left = []
    examples_right = []
    labls = [row[-1] for row in examples]

    if len(examples) < pruning_thr:
        return default
    elif len(set(labls)) == 1:
        return leaf_node([1.0],[examples[0][-1]])
    else:
        if option == "optimized":
            best_attribute, best_thr, gain = CHOOSE_ATTRIBUTE(examples, attributes)
        else:
            best_attribute, best_thr, gain = CHOOSE_ATTRIBUTE_RAND(examples, attributes)
        if best_attribute == -1 or gain <= 0:
            return DISTRIBUTION(examples)
        tree = tree_node(best_attribute, best_thr, nodeid, gain, tree_id)
        print(f"tree={tree.tree_id}, node={tree.nodeid}, feature={tree.attribute}, thr={tree.threshold:.3f}, gain={gain:.6f}")        
        for i in examples:
            if i[best_attribute] < best_thr:
                examples_left.append(i)
            else:
                examples_right.append(i)
        dis = DISTRIBUTION(examples)
        tree.left_child = DTL(examples_left, attributes, dis, pruning_thr, nodeid*2, option, tree_id)
        tree.right_child = DTL(examples_right, attributes, dis, pruning_thr, (nodeid*2)+1, option, tree_id)
        return tree
def decision_tree(training_file, test_file, option, pruning_thr):
    attributes = []
    examples = []
    att = 0
    subst = "string"

    with open(training_file, 'r') as file:
        for line in file:
            if subst in training_file:
                row = []
                nums = line.split()
                for x in nums:
                    if x == nums[-1]:
                        row.append(float(map_strings(x)))
                    else:
                        row.append(float(x))
                examples.append(row)
            else:
                numbers = [float(x) for x in line.split()]
                if numbers:
                    examples.append(numbers)

    for i in range (len(examples[1]) - 1):
        attributes.append(att)
        att += 1

    forest = []
    tree_id = 1
    if option == 1 or option == "optimized":
        tree = DTL_TopLevel(attributes, examples, pruning_thr, option, tree_id)
    else:
        for i in range(option):
            tree = DTL_TopLevel(attributes, examples, pruning_thr, option, tree_id)
            forest.append(tree)
            tree_id += 1

    examples2 = []
    row2 = []
    with open(test_file, 'r') as file:
        for line in file:
            numbers = line.split()
            if numbers:
                fts = [float(x) for x in numbers[:-1]]
                examples2.append(fts)
                if subst in training_file:
                    row2.append(float(map_strings(numbers[-1])))
                else:
                    row2.append(float(numbers[-1]))
    accuracies = 0
    if option == 1 or option == "optimized":
        for t in range(len(examples2)):
            dd = tree_test(examples2[t], tree)
            yy = max(dd.class_of_node)

            if dd.prob[dd.class_of_node.index(yy)] == row2[t]:
                accuracy = 1
                accuracies += 1
            else:
                accuracy = 0
            print('ID=%5d, predicted=%10s, true=%10s, accuracy=%4.2f' % (t+1, dd.prob[dd.class_of_node.index(yy)], row2[t], accuracy))

    else:
        for t in range(len(examples2)):
            probs = []
            classes = []
            probsum = []
            clasum = []
            for tr in forest:
                dd = tree_test(examples2[t], tr)
                probs.append(dd.class_of_node)
                classes.append(dd.prob)
            for j in range(len(probs[1])):
                ww = classes[1][j]
                sum = 0
                for w in range(len(probs)):
                    if ww in classes[w]:
                        sum += probs[w][classes[w].index(ww)]
                probsum.append(sum)
                clasum.append(classes[1][j])
            selected_class = clasum[probsum.index(max(probsum))]
            if selected_class == row2[t]:
                accuracies += 1
                accuracy = 1
            else:
                accuracy = 0
            print('ID=%5d, predicted=%10s, true=%10s, accuracy=%4.2f' % (t+1, selected_class, row2[t], accuracy))


    print('classification accuracy=%6.4f' % ((accuracies/len(examples2))))
