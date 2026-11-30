def drawStar():
    for i in range(2):
        for j in range(2):
            print("*", end=" ")
        print(" ")

def drawStarNew(x, y):
    for i in range(x):
        for j in range(y):
            print("*", end=" ")
        print(" ")

def args_parameter(*args):
    sum = 0
    for i in args:
        sum += i
    return sum

def kwargs_parameter(**kwargs):
    sum = 0
    for i in kwargs.values():
        sum += i
    return sum

def add(n):
    if n == 1:
        return 1
    else:
        return n + add(n-1)

if __name__ == "__main__":
    dict_sum1 = {
        "a": 1,
        "b": 2,
        "c": 3,
        "d": 4
     }
    drawStar()
    drawStarNew(2, 4)
    print(args_parameter(1, 2, 3, 4))
    print(kwargs_parameter(**dict_sum1))