# Noah Sauer
# COMS 1270
# Lab 7
# finds the minimum and maximum in a list

def getList():
    list_of_numbers = []
    while True:
        number = input("input an intager or * to stop: ")
        if number == "*":
            break
        if number != "*":
            list_of_numbers.append(int(number))
    return list_of_numbers

def findmax(numbers):
    max = numbers[0]
    for i in numbers:
        if i > max:
            max = i
    print("the maximum number is: ", max)

def findmin(numbers):
    min = numbers[0]
    for i in numbers:
        if i < min:
            min = i
    print("the minimum number is: ", min)

def main():
    numbers = getList()
    findmax(numbers)
    findmin(numbers)

if __name__ == "__main__":
    main()