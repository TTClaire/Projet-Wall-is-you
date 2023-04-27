from random import randint

def hasard():
    for i in range(10):
        a = randint(0,1)
        if (a==0):
            print("a is zero")
        else:
            continue

print()
hasard()
