import random

def randomProduct(a, b, c):
    product = 1
    print("generating random numbers:")
    for i in range(a):
        random.number = random.randint(b, c + 1)
        print(random.number)
        product *= random.number
    return product
    
def main():
    a = int(input("Please input the number of random numbers to generate: "))
    b = int(input("Please input the lower number: "))
    c = int(input("Please input the upper number: "))
    answer  = randomProduct(a, b, c)
    print("The random product of these random numbers is:", answer)

if __name__ == "__main__":
    main()