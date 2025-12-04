
def shippingweight(weight):
    if weight <= 2:
        return("$" + str(10))
    if weight > 2:
        overweight = 10 + (8*(weight - 2))
        if overweight <= 25:
            return("$" + str(overweight))
        if overweight > 25:
            return("$" + str(25))
            
def busses(total_people):
    if (total_people)%50 == 0:
        return(int(total_people / 50))
    else:
        while (total_people)%50 != 0:
            total_people = total_people + 1
        return(int((total_people / 50)))

def credit_score(credit_score):
    if credit_score < 580:
        return("Bad credit you get Hellcat Monkey")
    elif credit_score >= 680 and (credit_score < 670):
        return("fair")
    elif credit_score >= 670 and credit_score < 740:
        return("good")
    elif credit_score >= 740 and credit_score < 800:
        return("hella good")
    elif credit_score >= 800:
        return("insane")
    else:
        return("error")
    
def digimask(phrase):
    masked = ""
    for ch in phrase:
        if ch.isdigit():
            masked += "*"
        else:
            masked += ch
    return(masked)

def sumSquareCube(num):
    sum = 0
    for i in range(1, num + 1):
        if i % 2 == 0:
            sum += i ** 2
        else:
            sum += i ** 3
    return(sum)

def tipAmount(bill, service):
    if service == "poor":
        return(bill + (bill * .1))
    elif service == "fair":
        return(bill + (bill * .15))
    elif service == "good":
        return(bill + (bill * .2))
    elif service == "excellent":
        return(bill + (bill * .25))
    else:
        return(bill)
    

def passwordStrength(password):
    has_di = False
    for ch in password:
        if ch.isdigit():
            has_di = True
    if len(password) >= 8 and (has_di == True):
        return("strong")
    else:
        return("weak")
    
def ticketprice(age):
    if age < 5:
        return("0")
    elif age >= 5 and age <= 12:
        return("8")
    elif age > 12 and age <= 64:
        return("12")
    else:
        return("10")
    
def maskVowels(text):
    new_text = ""
    for ch in text:
        if ch in ["a", "e", "i", "o", "u"]:
            new_text += "*"
        else:
            new_text += ch
    return(new_text)

def sumEvenOdd(n):
    evens = 0
    odds = 0
    for i in range(0, n + 1):
        if i % 2 == 0:
            evens += i
        else:
            odds += i
    
    sumu = (evens - odds)
    print("a")

def average(nums):
    total = 0
    for i in nums:
        total += i
    return(total / len(nums))

def countDigits(text):
    digicount = 0
    for i in text:
        if i in ["1,","2","3","4","5","6","7","8","9","0"]:
            digicount += 1
        else:
            digicount += 0
    return(digicount)







def main():
    print("----------------------")
    print(sumSquareCube(3))
    print("-----")
    print(passwordStrength("onetwosssssssss"))
    print("-----")
    print(ticketprice(7))
    print("--------")
    print(maskVowels("apple"))
    sumEvenOdd(3)
    print(average([10,5]))
    print(countDigits("text222"))

if __name__ == "__main__":
    main()