
def numberDiamond(num):
    for i in range(1, num + 1,):
        print(" " * (num - i) + " ".join(str(x) for x in range(1, i + 1)))
    for i in range(num - 1, 0, -1):
        print(" " * (num - i) + " ".join(str(x) for x in range(1, i + 1)))
    


if __name__ == "__main__":
    num = int(input("Enter the number of rows: "))
    numberDiamond(num)
    