



def multiplicationTable(x, y):
    for i in range(x, y + 1):
        for j in range(x, y + 1):
            print(f"{i * j:4}", end="")
        print()


if __name__ == "__main__":
    lowNum = int(input("Enter the low number: "))
    highNum = int(input("Enter the high number: "))
    multiplicationTable(lowNum, highNum)