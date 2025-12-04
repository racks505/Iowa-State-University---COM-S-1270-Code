# Noah Sauer
# COMS 1270
# Lab 7
# checks if a list of words is a palindrome


def doStuff():
    list_of_words = []
    while True:
        word = input("input a word or * to stop: ")
        if word == "*":
            return list_of_words
        elif word != "*":
            list_of_words.append(word)
        
def calculatePalindrome(list_of_words):
    if list_of_words == list_of_words[::-1]:
        print("The list is a palindrome")
    else:
        print("The list is not a palindrome")


def main():
    words = doStuff()
    print("Words entered:", words)
    calculatePalindrome(words)


if __name__ == "__main__":
    main()