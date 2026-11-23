import pgzrun

r = 1

def draw():
    screen.clear()
    screen.draw.circle((300, 250), r, "red")

def update():
    global r
    r += 1

pgzrun.go()