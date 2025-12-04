# Noah Sauer 10/6/2025
# COMS127
# Lab Week 6 -
# find the substring in a string using three different methods


def findSubStringV1(word, word2):
    if word.find(word2) != -1:
        return True
    else:
        return False
    
def findSubStringV2(word, word2):
    lenword = len(word)
    if (lenword >= len(word2) and word2 in word):
        if word.index(word2) != -1:
            return True
        else:
            return False
    else:
        return False

def findSubStringV3(word, word2):
    wordlength = len(word)
    word2length = len(word2)
    if word2length > wordlength:
        return False
    for i in range(wordlength - word2length + 1):
        if word[i:i+word2length] == word2:
            return True
    else:
        return False

def main():
    word = input("Enter a word: ")
    word2 = input("Enter another word: ")
    subversion = input("Which version do you want to use? (1, 2, or 3): ")
    if subversion == "1":
        if findSubStringV1(word, word2):
            print(word2, "is a substring of", word)
        else:
            print(word2, "is not a substring of", word)
    elif subversion == "2":
        if findSubStringV2(word, word2):
            print(word2, "is a substring of", word)
        else:
            print(word2, "is not a substring of", word)
    elif subversion == "3":
        if findSubStringV3(word, word2):
            print(word2, "is a substring of", word)
        else:
            print(word2, "is not a substring of", word)
    else:
        print("Invalid version selected.")
        main()
if __name__ == "__main__":
    main()