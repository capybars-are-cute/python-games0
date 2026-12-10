import pgzrun,random

WIDTH=735
HEIGHT=435
TITLE="PUNCH DR.DOOM"
doom=Actor("dr.doom")
doom.pos=(365,215)
hit=0
stoped=False
def draw():
    screen.blit("dooms_bg",(0,0))
    doom.draw()
    screen.draw.text(f"You have delt {hit} damage",(30,10),color="YELLOW",fontsize=34)
    if stoped==True:
        screen.fill("black")
        screen.draw.text("You have stoped dr.doom",(50,100),color="YELLOW",fontsize=75)

def on_mouse_down(pos):
    global hit
    

    if doom.collidepoint(pos):
        x=random.randint(40,WIDTH-40)
        y=random.randint(40,HEIGHT-40)
        doom.pos=(x,y)
        hit+=1


def update():
    global stoped
    if hit>=100:
        doom.pos=(1000,1000)
        stoped=True






pgzrun.go()