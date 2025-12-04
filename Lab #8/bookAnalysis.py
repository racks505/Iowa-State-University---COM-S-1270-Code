import removeNonASCII


def analyzeBook(filename):
    with open(filename, 'r', encoding='utf-8', errors='ignore') as bookfile:
        cleaned_text = removeNonASCII.cleanfile(bookfile.read())
    count = {}
    for line in cleaned_text.splitlines():
        words = line.split()
        for word in words:
                word = word.lower().strip('.,!?;"()[]')
                if word.isalpha():
                    if word in count:
                        count[word] += 1
                    else:
                        count[word] = 1
    return count

def outPutAnalysis(filename, counts):
    outputfile = filename.replace('.txt', '_analysis.txt')
    keys = sorted(counts.keys())
    keys.sort()
    with open(outputfile, 'w') as outFile:
        for word in keys:
            outFile.write(f"{word}: {counts[word]}\n")


def main():
    whichBook = input("Enter the filename of the book to analyze: ")
    counts = analyzeBook(whichBook)
    outPutAnalysis(whichBook, counts)


if __name__ == "__main__":
    main()