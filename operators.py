# Arithmetic operators

y = 20
x = 30

def add(numI, numII):
    return numI + numII

def subtract(numI, numII):
    return numI - numII

print(add(x, y))
print(subtract(x, y))

d = 25

if d % 2 == 0:
    print("even") 

elif d % 2 != 0:
    print("odd") 


def check_number(num):
    if num % 2 == 0:
        print("even")
    else:
        print("odd")

check_number(27)
check_number(51)
check_number(23.5)