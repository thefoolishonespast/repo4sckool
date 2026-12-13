a = 190
b = 6
aOverB: bool = False

def aIsBigger(a : int, b : int)-> bool:
    if(a > b):
        aOverB = True
    elif(a <= b):
        aOverB = False
    return aOverB


print(f"The statement {a} is greater than {b} is {aIsBigger(a, b)}")
