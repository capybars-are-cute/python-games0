import pgzrun
import random

WIDTH = 735
HEIGHT = 435
TITLE = "Catch birds"

birds = []        
score = 0
finished = False
WIN_SCORE = 100
SPEED = 4       


def spawn_bird():
    if finished:
        return
    if random.randint(1, 2) == 1:
        bird = Actor("goodb")
        bird.kind = "good"
    else:
        bird = Actor("badb")
        bird.kind = "bad"
    bird.y = random.randint(50, 400)
    bird.x = 0            
    birds.append(bird)


def update():
    
    global finished
    if finished:
        return
    for bird in birds[:]:     
        bird.x += SPEED
        if bird.left > WIDTH:
            birds.remove(bird)
    if score >= WIN_SCORE:
        finished = True


def draw():
    
    screen.fill("skyblue")
    for bird in birds:
        bird.draw()
    screen.draw.text(f"Score: {score}", (10, 10), fontsize=40, color="white")
    if finished:
        screen.draw.text("You win!", center=(WIDTH // 2, HEIGHT // 2),
                         fontsize=80, color="yellow")


def on_mouse_down(pos):
    """Runs when you click: checks if you clicked a bird."""
    global score
    if finished:
        return
    for bird in reversed(birds):   
        if bird.collidepoint(pos):
            if bird.kind == "good":
                score += 1
            else:
                score -= 1
            birds.remove(bird)
            break                 


clock.schedule_interval(spawn_bird, 1.0)
pgzrun.go()