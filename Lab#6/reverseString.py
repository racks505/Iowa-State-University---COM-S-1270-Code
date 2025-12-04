# Noah Sauer 10/6/2025
# COMS127
# Lab Week 6 -
# reverse a string using five different methods

def reverseStringV3(word):
    numchar = len(word)
    reversedword = ""
    for i in range(numchar, 0, -1):
        reversedword = reversedword + word[i-1]
    return reversedword

def reverseStringv2(word):
    return "".join(reversed(word))

def reverseStringv1(word):
    return word[::-1]

def reverseStringV4(word):
    reversedword = ""
    for char in word:
        reversedword = char + reversedword
    return reversedword

def reverseStringv5(word):
    if len(word) == 0:
        return ""
    else:
        return word[-1] + reverseStringv5(word[:-1])

def main():
    word = input("Enter a word: ")
    whichversion = input("Which version do you want to use? (1, 2, 3, 4 or 5): ")
    if whichversion == "3":
        reversed_word = reverseStringV3(word)
    elif whichversion == "2":
        reversed_word = reverseStringv2(word)
    elif whichversion == "1":
        reversed_word = reverseStringv1(word)
    elif whichversion == "4":
        reversed_word = reverseStringV4(word)
    elif whichversion == "5":
        reversed_word = reverseStringv5(word)
    else:
        print("Invalid version selected.")
        main()
    print("The reversed word is:", reversed_word)
    again = input("Do you want to reverse another word? (y/n): ")
    if again == 'y':
        main()
    else:
        print("Goodbye!")


if __name__ == "__main__":
    main()
