# Noah Sauer 9/26/2025
# Lab Week 4 - 
# tells a simple story using if statments and text input

def story():
    print("This story takes place in Des Moines Iowa, you walk outside of a sushi restraunt and 3 dudes surround you and ask you for your wallet")
    tempVarParaS = input("Type a or b, do you say no or do you comply and give them your wallet: ")
    print("-----------")
    if tempVarParaS == "a":
        print("they are shocked you said no and pull out knifes")
        tempVarParaS = input("Type a or b, do you fight them off or do you run away: ")
        print("-----------")
        if tempVarParaS == "a":
            print("you fought them off but they call for backup")
            tempVarParaS = input("Type a or b, do you stay and fight or do you run away: ")
            if tempVarParaS == "a":
                print("you fought them off and won congrats you win the game")
                return True
            elif tempVarParaS == "b":
                print("you ran away but they caught you and stabbed you to death please try again")
                return False
            else:
                print("Error please try again")
                return False
        elif tempVarParaS == "b":
            print("you ran away but they caught you and stabbed you to death please try again")
            return False
        else:
            print("Error please try again")
            return False
    elif tempVarParaS == "b":
        print("they tale your wallet and now your homeless and starve to death please try again")
        return False
    else:
        print("Error please try again")
        return False


def main():
    while True:
        success = story()
        if success:
            break
        else:
            print("-----------")
            print("Restarting the story")

if __name__ == "__main__":
    main()