# Noah Sauer 9/26/2025
# Lab Week 4 - 
# tells user if a year is a leap year or not

def findLeapYear(year):
    leapyear = False
    if (year % 4 == 0) and not (year % 100 == 0):
        leapyear = True
    elif (year % 100 == 0) and (year % 400 == 0):
        leapyear = True
    return leapyear



def main():
    year = int(input("Enter A Year: "))
    leapyear = findLeapYear(year)
    if leapyear == True:
        print("Yes, its a leap year")
    elif leapyear == False:
        print("No, not a leap year")
    else:
        print("error")



if __name__ == "__main__":
    main()