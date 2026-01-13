# dfa implementation to check if a binary string has an even number of 0's and 1's

def dfa(string):
    state = 0
    for ch in string:
        if ch == '0':
            if state == 0:
                state = 1
            elif state == 1:
                state = 0
            elif state == 2:
                state = 3
            elif state == 3:
                state = 2
        elif ch == '1':
            if state == 0:
                state = 2
            elif state == 1:
                state = 3
            elif state == 2:
                state = 0
            elif state == 3:
                state = 1
        else:
            print("Invalid Input")
    if state == 0:
        print("Accepted")
    else:
        print("rejected")

s = input("Enter your binary string here: ")
dfa(s)            