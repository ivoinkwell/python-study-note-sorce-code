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

if __name__ == "__main__":
    drawStar()
    drawStarNew(2, 4)