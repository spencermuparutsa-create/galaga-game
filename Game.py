import pgzrun


WIDTH = 1200
HEIGHT = 600

time = False
score = 0
gameover = False
bulletstoremove = []
bugstoremove = []
direct = 1
movedown = False
bugs = []
bullets = []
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
    for b in bullets:
        b.draw()
    if gameover == True:
        gO()
        screen.draw.text("You Won! \n Your score is " + str(score), (400,300), color = "white", fontsize = 70) 
    if time == True:
        timer()
        
        


def update():
    global score
    global direct
    global movedown
    movedown = False
    if keyboard.left:
        galaga.x -= 5
        if galaga.x < 0:
            galaga.x = 0

    if keyboard.right:
        galaga.x += 5
        if galaga.x > 1200:
            galaga.x = 1200
    for bullet in bullets:
        bullet.y -= 5
        for bug in bugs:
            if bug.colliderect(bullet):
                score += 1
                bugstoremove.append(bug)
                bulletstoremove.append(bullet)
    
    for bug in bugstoremove:
        if bug in bugs:
            bugs.remove(bug)
    
    for bullet in bulletstoremove:
        if bullet in bullets:
            bullets.remove(bullet )


    if len(bugs) >0 and (bugs[0].x <0 or bugs[-1].x >1200):
        movedown = True
        direct = direct * -1
    for bug in bugs:
        bug.x+=direct*5
        if movedown == True:
            if bug.y<=HEIGHT:
                bug.y+=50
    if len(bugs) == 0:
        gO()
def on_key_down(key):
    global bullets
    if key == keys.SPACE:
        bullet = Actor("bullet")
        bullets.append(bullet)
        bullet.x = galaga.x
        bullet.y = galaga.y - 50


def gO():
    global gameover
    gameover = True
    screen.fill("blue")
    screen.draw.text("Game Over", (300,600), color = "white")
    clock.unschedule(timer)


def timer():
    global time
    time = True
    screen.fill("purple")
    screen.draw.text("Times Up!", (600,300), color = "white", fontsize = 100)

if gameover == False:
    clock.schedule(timer, 15.9)



pgzrun.go()