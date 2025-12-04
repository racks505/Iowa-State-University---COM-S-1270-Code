

def cleanfile(text):
    clean = ""
    for char in text:
        if ord(char) < 128:
            clean += char
    return clean

def newFile(cleanedtext):
    outsidefile = open("cleanedFile.txt", "w")
    outsidefile.write(cleanedtext)
    outsidefile.close()

def main():
    with open("cleanedFile.txt", "w") as outsidefile:
        outsidefile.write("")
    with open("testFile.txt", "r") as insidefile:
        contents = insidefile.read()
    cleanedtext = cleanfile(contents)
    newFile(cleanedtext)



if __name__ == "__main__":
    main()