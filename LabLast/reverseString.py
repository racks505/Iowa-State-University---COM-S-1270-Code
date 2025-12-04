


def reverseRecursive(s):
    if len(s) <= 1:
        return(s)
    return s[-1] + reverseRecursive(s[:-1])


def main():
    s = input("Enter your string: ")
    print(reverseRecursive(s))


if __name__ == "__main__":
    main()
