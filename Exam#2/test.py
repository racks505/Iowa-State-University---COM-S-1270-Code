



def evenSumCount(n):
    count = 0
    for i in range(len(n)):
        for j in range(i + 1, len(n)):
            if (n[i] + n[j]) % 2 == 0:
                count += 1
            else:
                pass
    return(count)

def doubleNeibhors(s):
    s = s.lower()
    new = ""
    compa = ""
    for i in range(len(s)):
        if s[i] == compa:
            new += (2 * s[i])
        else:
            new += s[i]
        compa = s[i]
    return(new)

def frequantWords(s):
    freq = {}
    newer = ""

    for i in range(len(s)):
        if s[i] in (",",".","!","?","/"):
            newer += ""
        else:
            newer += s[i]

    newer = newer.split()

    for i in range(len(newer)):
        if newer[i] in freq:
            freq[newer[i]] += 1
        else:
            freq[newer[i]] = 1

    return(freq)

def calculate_total(std, prem, isMember):
    total_before = 12.99 + (std * 4) + (prem *7) # required membership
    off_from_std = (std // 3)
    total_before = (total_before - (off_from_std * 2))
    if isMember == True:
        total_before = (total_before - 5)
    else:
        pass
    total_before = (total_before + (total_before * .07))
    return(total_before)

    
    

def longestword(s):
    s = s.split()
    if not s:
        return("")
    base = ""
    for i in range(len(s)):
        if len(s[i]) > len(base):
            base = (s[i])
    return(base)

def charFrequency(s):
    chara = {}
    for i in range(len(s)):
        if s[i] in chara:
            chara[s[i]] += 1
        else:
            chara[s[i]] = 1
    return(chara)

def tripleNeighbors(s):
    result = ""
    for i in range(len(s)):
        result += s[i]
        if i < len(s) - 2 and s[i] == s[i + 1] and s[i] == s[i + 2]:
            result += s[i] # double current if next is same
    return result

def summembership(std, pmd, plus):
    base_membership = 10
    regular_item = 5
    prem_item = 8
    tax = .06
    total = (base_membership + (std * regular_item) + (pmd * prem_item))
    reg_dis = std // 4
    pre_dis = pmd // 2
    total = (total - ((reg_dis *3) + (pre_dis * 2)))
    if plus:
        total -= 5
    total = (total * (1 + tax))
    return(total)



def bar(x, y, z):
    return((x < y or z == 0) and not (x * y == z))

def uniqueWords(s):
    words = []
    puncrem = ""
    for i in range(len(s)):
        if s[i] in '!,.?:':
            puncrem += ""
        else:
            puncrem += s[i]
    puncrem = puncrem.lower().split()
    for i in range(len(puncrem)):
        if puncrem[i] in words:
            pass
        else:
            words.append(puncrem[i])
    return(words)
        
def realunique(s):
    words = []
    puncrem = ""
    for i in range(len(s)):
        if s[i] in '!,.?:':
            puncrem += ""
        else:
            puncrem += s[i]
    puncrem = puncrem.lower().split()
    
    freq = {}
    for word in puncrem:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    uniques = []
    for i in freq:
        if freq[i] == 1:
            uniques.append(i)
        else:
            pass
    return(uniques)





def main():
    print(evenSumCount([2,2,2]))
    print("-----")
    print(doubleNeibhors("srrt"))
    print("-----")
    print(frequantWords("whats, up guys guys today whats up!"))
    print("____")
    print(calculate_total(4, 3, False))
    print("----")
    print(longestword("my name is noah sauer alright man you got it"))
    print(charFrequency("My Name Is Noahaaaaaaa"))
    print(tripleNeighbors("my name is noooahh"))
    print(uniqueWords("My name is noah sauer my name"))
    print(realunique("Noah Noah Noah my"))



if __name__ == "__main__":
    main()