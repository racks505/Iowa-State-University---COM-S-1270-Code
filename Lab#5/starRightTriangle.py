

def starRightTriangle(num):
    for i in range(1, num + 1):
        print("*" * i)


if __name__ == "__main__":
    num = int(input("Enter the number of rows: "))
    starRightTriangle(num)