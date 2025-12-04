# Noah Sauer
# COMS 1270
# Lab 7
# generates a list of random numbers and finds the mean and median


import random


def generate_list():
    num_list = []
    for i in range(random.randint(200, 500)):
        num_list.append(random.randint(1, 2000))
    return num_list

def findSum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def findMean(numbers):
    total = findSum(numbers)
    return total / len(numbers)

def findMedian(numbers):
    sorted_numbers = sorted(numbers)
    sorted_len = len(sorted_numbers)
    if sorted_len % 2 == 0:
        mid1 = sorted_numbers[sorted_len // 2]
        mid2 = sorted_numbers[(sorted_len // 2) - 1]
        median = (mid1 + mid2) / 2
    else:
        median = sorted_numbers[sorted_len // 2]
    return median


def main():
    num_list = generate_list()
    mean = findMean(num_list)
    print("Mean:", mean)
    median = findMedian(num_list)
    print("Median:", median)
    print("Number of numbers in the list:", len(num_list))


if __name__ == "__main__":
    main()