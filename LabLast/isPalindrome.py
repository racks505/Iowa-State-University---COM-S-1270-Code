







def isPalindromeRecursive(input_string):
    input_string = input_string.replace(" ", "").lower()
    if len(input_string) <= 1:
        return True
    if input_string[0] != input_string[-1]:
        return False
    else:
        return isPalindromeRecursive(input_string[1:-1])
    



def main():
    input_string = input("input your string: ")
    print(isPalindromeRecursive(input_string))




if __name__ == "__main__":
    main()