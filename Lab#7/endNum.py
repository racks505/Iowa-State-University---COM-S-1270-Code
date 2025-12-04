# Noah Sauer
# COMS 1270
# Lab 7
# adds a number to the end of a list

def endNum(user_list, newer):
    newer = int(newer)
    newer_count = user_list.count(newer)
    while newer in user_list:
        user_list.remove(newer)
    for i in range(newer_count):
        user_list.append(int(newer))
    return user_list

def Listy():
    user_list = []
    while True:
        user_input = input("Enter an integer or * to stop: ")
        if user_input == "*":
            return user_list
        elif user_input != "*":
            user_list.append(int(user_input))
        else:
            print("Invalid input, please enter an integer or * to stop.")


def main():
    getList = Listy()
    print("The list is:", getList)
    newer = input("Enter a number to add to the end of the list: ")
    new_list = endNum(getList, newer)
    print(new_list)


if __name__ == "__main__":
    main()