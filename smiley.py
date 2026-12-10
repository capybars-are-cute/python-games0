import pgzrun
WIDTH=600
HEIGHT=400
def draw():
    screen.fill("yellow")
    screen.draw.filled_circle((150, 170), 50, "black")
    screen.draw.filled_circle((400, 170), 50, "black")
    screen.draw.filled_circle((275, 300), 50, "black")
    screen.draw.filled_circle((275, 290), 50, "yellow")
    screen.draw.filled_circle((160, 195), 19, "white")
    screen.draw.filled_circle((400, 195), 19, "white")
    screen.draw.circle((260, 210), 220, "black")
    screen.draw.circle((260, 210), 221, "black")
    screen.draw.circle((260, 210), 222, "black")
    screen.draw.circle((260, 210), 223, "black")
    screen.draw.circle((260, 210), 224, "black")
    screen.draw.circle((260, 210), 225, "black")
pgzrun.go()