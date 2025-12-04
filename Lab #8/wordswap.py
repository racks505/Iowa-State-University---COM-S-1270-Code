
import random

def wordSwap():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    map = {}
    for word in set(words):
        map[word] = random.choice(words)
    swapped_sentence = [map[word] for word in words]
    print(" ".join(swapped_sentence))


def main():
    wordSwap()


if __name__ == "__main__":
    main()