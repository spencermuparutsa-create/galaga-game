import pgzrun


WIDTH = 1200
HEIGHT = 600


bugs = []
for j in range(3):
    for i in range(4):
        bug = Actor("bug")
        bug.x = 20 + 70 * i
        bug.y = 20 + 60 * j
        bugs.append(bug)
galaga = Actor("galaga")
galaga.x = 600
galaga.y = 550




def draw():
    screen.fill("blue")
    galaga.draw()
    for i in bugs:
        i.draw()










pgzrun.go()