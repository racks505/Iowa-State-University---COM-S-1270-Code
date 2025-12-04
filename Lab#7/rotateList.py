# Noah Sauer
# COMS 1270
# Lab 7
# rotates a list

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

def rotatar(getList, rotate):
    length = len(getList)
    if rotate >= 0:
        newer_list = []
        newer_list = (getList[length - rotate:length] + getList[0:length - rotate])
        return newer_list
    elif rotate < 0:
        newer_list = []
        rotate = abs(rotate)
        newer_list = (getList[rotate:length] + getList[0:rotate])
        return newer_list
    else:
        print("Invalid input, please enter an integer.")
        return None
    
def main():
    getList = Listy()
    print("The list is:", getList)
    rotate = int(input("how many places would you like to rotate: "))
    new_list = rotatar(getList, rotate)
    print(new_list)

if __name__ == "__main__":
    main()