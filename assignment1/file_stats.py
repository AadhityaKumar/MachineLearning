import math
import sys

numbers = []
row_size = 0

with open(sys.argv[1], 'r') as file:
    for line in file:
        row = []
        data_line = line.split(' ')
        for nums in data_line:
            if nums != '':
                row.append(float(nums))
        numbers.append(row)
        

row_size = len(numbers[1])

tot = 0
std_tot = 0

for i in range(row_size):

    tot = 0
    std_tot = 0

    for j in range(len(numbers)):
        tot += numbers[j][i]
    
    mean = tot / len(numbers)

    for j in range(len(numbers)):
        std_tot += pow((numbers[j][i] - mean), 2)
        std_dev = math.sqrt(std_tot / (len(numbers) - 1))

    print("column " + str(i + 1) + ": " + "mean = " + str(round(mean, 4)) + ", std = " + str(round(std_dev, 4)))
