# Noah Sauer 10/6/2025
# COMS127
# Lab Week 6 -
# check if a word is a palindrome using two different methods

import reverseString

def main():
    word = input("Enter a word: ")
    versiony = input("Which version do you want to use? (1 or 2): ")
    if versiony == "1":
        palindromeCheckv1(word)
    elif versiony == "2":
        palindromeCheckv2
    if palindromeCheckv1(word):
        print(word + " is a palindrome.")
    else:
        print(word + " is not a palindrome.")

def palindromeCheckv1(word):
    reversedword = reverseString.reverseStringv1(word)
    if word == reversedword:
        return True
    else:
        return False

def palindromeCheckv2(word):
    reversedword = reverseString.reverseStringv2(word)
    lenword = len(word)
    for i in range(lenword):
        if word[i] != reversedword[i]:
            return False
    return True

if __name__ == "__main__":
    main()