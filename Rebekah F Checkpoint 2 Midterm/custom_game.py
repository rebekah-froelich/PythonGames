# Rebekah Froelich
# The legend of Zelda
# The object of the game is to explore by using the arrow keys.
# To defeat the villains in each screen without dying you have to first get the sword and learn how to control it with the space bar, this kills the villains.
# By the end of the game you hope to win with the most amount of health possible.
WIDTH = 1000
HEIGHT = 800
SPEED = 2
#Music
music.play('title')
#bush1 = Actor('sing', pos = (20,330))
#Draw all actors
bumper = Actor('rect1',pos = (770,210))
bumper2 = Actor('bumper2',pos = (655,90))
bumper3 = Actor('bumper2',pos = (955,135))
bumper4 = Actor('rect1',pos = (-40,450))
bumper5 = Actor('rect1',pos = (1070,430))
bumper6 = Actor('bumper2',pos = (1010,500))
bumper7 = Actor('bumper2',pos = (15,500))
bumper8 = Actor('rect1',pos = (230,590))
bumper9 = Actor('rect1',pos = (530,590))
bumper10 = Actor('rect1',pos = (830,590))
bumper11 = Actor('bumper2',pos = (380,-25))
bumper12 = Actor('bumper2',pos = (380,-25))
bumper13 = Actor('bumper2',pos = (150,-25))
bumper14 = Actor('rect1',pos = (150,-30))
bumper15 = Actor('pine',pos = (100,90))
bumper16 = Actor('bumper2',pos = (40,100))
wall = Actor('long_rect', pos = (400,600))
wall2 = Actor('long_rect', pos = (400,0))
wall3 = Actor('long_rect2', pos = (0,300))
wall4 = Actor('rect1', pos = (900,650))
wall5 = Actor('rect1', pos = (900,-25))
wall6 = Actor('bumper2', pos = (1000,110))
wall7 = Actor('bumper2', pos = (1000,510))
obst = Actor('long_rect', pos = (400,20))
obst2 = Actor('long_rect', pos = (150,600))
obst3 = Actor('long_rect2', pos = (50,300))
obst4 = Actor('long_rect', pos = (600,20))
obst5 = Actor('long_rect2', pos = (600,700))
obst6 = Actor('long_rect2', pos = (1000,100))
obst7 = Actor('long_rect', pos = (910,385))
bar = Actor('long_rect2', pos = (1000,400))
bar2 = Actor('long_rect2', pos = (20,400))
bar3 = Actor('long_rect', pos = (570,300))
bar4 = Actor('long_rect', pos = (0,300))
bar5 = Actor('long_rect', pos = (800,600))
bar6 = Actor('long_rect', pos = (-30,600))
square = Actor('square', pos = (450,200))
square2 = Actor('square', pos = (450,230))
square3 = Actor('square', pos = (420,200))
square4 = Actor('square', pos = (480,200))
logb = Actor('spacecraft', pos = (200,420))
logb2 = Actor('spacecraft', pos = (185,430))
logb3 = Actor('alien', pos = (215,430))
logb4 = Actor('spacecraft', pos = (200,445))
logb5 = Actor('spacecraft', pos = (810,170))
logb6 = Actor('spacecraft', pos = (795,180))
logb7 = Actor('alien', pos = (825,180))
logb8 = Actor('spacecraft', pos = (810,195))
bush1 = Actor('sing', pos = (20,330))
log = Actor('log2', pos = (200,430))
log2 = Actor('log2', pos = (810,180))
space = Actor('space', pos =(280,85))
space2 = Actor('space', pos =(400,675))
pine = Actor('pine', pos =(-5,300))
pine2 = Actor('pine', pos =(1200,300))
pine3 = Actor('pine', pos =(540,-100))
pine4 = Actor('pine', pos =(540,800))
stat = Actor('stat3', pos = (222,230))
bl = Actor('bl', pos = (222,230))
fairy = Actor('fairy', pos =(540,-100))
sword = Actor('sword2', pos =(500,400))
barrier = Actor('barrier1', pos =(90,300))
barrier2 = Actor('barrier2', pos =(900,300))
barrier3 = Actor('barrier1', pos =(500,50))
octo = Actor('octo',pos = (540,450))
spider = Actor('spide1', pos =(300,300))
spider2 = Actor('spide1', pos =(700,300))
moblin = Actor('moblin', pos =(700,300))
moblin2 = Actor('moblin', pos =(300,500))
moblin3 = Actor('moblin', pos =(500,100))
mc = Actor('main',pos = (300,500))
mc.backround = 'scr'
# these are all my conditionals
mc.level = -1
#mc.level = 2
octo.health = 1
octo.dead = False
spider.health = 1
spider.dead = False
spider2.health =1
spider2.dead = False
moblin.health =1
moblin.dead = False
moblin2.health =1
moblin2.dead = False
moblin3.health =1
moblin3.dead = False
mc.health = 5
mc.dead = False
sword.grabbed = False
mc.over = False
mc.passed = 0
mc.win = False
mc.w = False
def draw():
    #I draw blockades to the screen first
    bumper.draw()
    bumper2.draw()
    bumper3.draw()
    bumper4.draw()
    bumper5.draw()
    bumper6.draw()
    bumper7.draw()
    bumper8.draw()
    bumper9.draw()
    bumper10.draw()
    bumper11.draw()
    bumper12.draw()
    bumper13.draw()
    bumper14.draw()
    bumper15.draw()
    bumper16.draw()
    if mc.level == 2:
        wall.draw()
        wall2.draw()
        wall3.draw()
        wall4.draw()
        wall5.draw()
        wall6.draw()
        wall7.draw()
        square.draw()
    #This is where I draw the actual game screen
    screen.clear()
    screen.blit(mc.backround,(-10,80))
    #This is the code for a block that when touched changes the level
    if mc.colliderect(space) and mc.level == 1:
        mc.level = 0
        mc.pos = (400,550)
    #This changes the level back to 1
    if mc.colliderect(space2) and mc.level == 0:
        mc.level = 1
        mc.pos = (280, 150)
    #What is drawn during level 0
    if mc.level ==0:
        mc.level = 0
        screen.blit('level0',(-100,-90))
        sword.draw()
        space2.draw()
        if mc.colliderect(sword) and sword.image == 'sword2':
            sounds.accept.play()
            sword.image = 'space'
            sword.grabbed = True
    #Changes level to 2
    if mc.colliderect(pine) and mc.level == 1 and octo.dead == True:
        mc.level = 2
        mc.pos = ( 800, 300)
    #Draw during level 1
    if mc.level == 1:
        mc.level = 1
        screen.clear()
        screen.blit('back',(-10,0))
        barrier2.draw()
    if mc.level == 1 and octo.dead == False:
        octo.draw()
        barrier.draw()
    if mc.level == 1 and spider.dead == False and spider2.dead == False:
        barrier3.draw()
    #Draw during level 2
    if mc.level == 2:
        mc.level = 2
        screen.clear()
        screen.blit('level22',(-100,-70))
    #Changes level back to 1
    if mc.colliderect(pine2) and mc.level == 2:
        mc.level = 1
        mc.pos = (200, 300)
        #mc.backround = 'level2'
    #if mc.top > 600:
        #mc.level = 1
    #screen.blit(mc.backround,(-10,0))
    #Changes level to 3
    if mc.colliderect(pine3) and mc.level ==1 and spider.dead == True and spider2.dead == True:
        mc.level = 3
        mc.pos = (540,600)
    #Draws during level 3
    if mc.level == 3:
        mc.level = 3
        screen.clear()
        screen.blit('level3',(-100,-90))
        bl.draw()
        stat.draw()
    #Changges back to level 1
    if mc.colliderect(pine4) and mc.level == 3:
        mc.level = 1
        mc.pos = (540, 100)
    #Draws end screen
    if mc.over == True:
        screen.clear()
        screen.draw.text(f"Game Over\n HEALTH: 0 LEVELS PASSED: {mc.passed}\n Press R to play Again",
    midtop=(WIDTH//2, 300),
    color=("white"),
    fontname = 'press',
    fontsize = 35
    )
    #Draws to screen if greater than or = to level 1
    if mc.level >= 1:
        screen.draw.text(f"HEALTH: {mc.health}   LEVEL: {mc.level}  LEVELS PASSED: {mc.passed}",
    midtop=(WIDTH//2, 725),
    color=("white"),
    fontname = 'press',
    fontsize = 20
    )
    #Draws only if level 0
    if mc.level == 0:
        screen.draw.text(f"HEALTH: {mc.health}   LEVEL: 1   LEVELS PASSED: {mc.passed}",
    midtop=(WIDTH//2, 725),
    color=("white"),
    fontname = 'press',
    fontsize = 20
    )
    #Draws if level 2
    if mc.level == 2:
        log.draw()
        log2.draw()
    #Draws vilains
    if mc.level == 2 and spider.dead == False:
        spider.draw()
    if mc.level == 2 and spider2.dead == False:
        spider2.draw()
    if mc.level == 3 and moblin.dead == False:
        moblin.draw()
    if mc.level == 3 and moblin2.dead == False:
        moblin2.draw()
    if mc.level == 3 and moblin3.dead == False:
        moblin3.draw()
    if mc.level >= 0:
        mc.draw()
    #Secret passage Code
    if mc.colliderect(stat) and stat.image == 'stat3' and mc.level == 3:
        clock.schedule(stair, 0.5)
        music.stop()
        sounds.secret2.play()
        music.play('over')
    #Win Screen
    if mc.win == True:
        screen.clear()
        music.stop()
        screen.draw.text(f"You Win!\n HEALTH: {mc.health} LEVELS PASSED: {mc.passed}\n Press R to play Again",
    midtop=(WIDTH//2, 300),
    color=("white"),
    fontname = 'press',
    fontsize = 35
    )
def stair():
    stat.image = 'stair'
def update():
    update_bumper()
    update_barrier()
    update_octo()
    update_spider()
    update_spider2()
    update_moblin()
    update_moblin2()
    update_moblin3()
    update_mc()
    clock.schedule(on_key_down, 0.5)
    #Controls levels passed
    if spider.dead == True and spider2.dead == True:
        mc.passed = 2
    if moblin.dead == True and moblin2.dead == True and moblin3.dead == True and mc.health >= 1:
        mc.passed = 3
        mc.w = True
        if mc.w == True:
            clock.schedule(win,0.5)
    #Start game key
    if keyboard.s and mc.level == -1:
        music.play('over')
        mc.level = 1
        mc.pos = (300,400)
        anima()
        up2()
        up3()
        one()
        one1()
        one2()
def win():
    mc.win = True
    mc.level = -2
    mc.pos = (500,200)

    #These functions are all of my villain animations
def anima():
    #mc.level = 1
    animate(octo, tween = 'linear', duration =3,on_finished = side, pos = (590,450))
def side():
    animate(octo, tween = 'linear', duration =4,on_finished = down, pos = (octo.x, octo.y - 150))
def down():
    animate(octo, tween = 'linear', duration =3,on_finished = side2, pos = (octo.x-350, octo.y))
def side2():
    animate(octo, tween = 'linear', duration =4,on_finished = anima,pos = (octo.x, octo.y+150))

def up2():
    animate(spider, tween = 'bounce_end', duration =6,on_finished = dow,pos = (300,500))
def dow():
    animate(spider, tween = 'bounce_end', duration =4,on_finished = sid, pos = (300,200))
def sid():
    animate(spider, tween = 'bounce_end', duration =1,on_finished = sid2, pos = (350,200))
def sid2():
    animate(spider, tween = 'bounce_end', duration =3,on_finished = sid3, pos = (100,200))
def sid3():
    animate(spider, tween = 'bounce_end', duration =2,on_finished = up1, pos = (350,200))
def up1():
    animate(spider, tween = 'bounce_end', duration =1,on_finished = up2, pos = (300,200))

def up3():
    animate(spider2, tween = 'bounce_end', duration =4,on_finished = dow3,pos = (750,200))
def dow3():
    animate(spider2, tween = 'bounce_end', duration =5,on_finished = sid4, pos = (750,500))
def sid4():
    animate(spider2, tween = 'bounce_end', duration =1,on_finished = sid5, pos = (900,500))
def sid5():
    animate(spider2, tween = 'bounce_end', duration =2,on_finished = sid6, pos = (650,500))
def sid6():
    animate(spider2, tween = 'bounce_end', duration =1,on_finished = up4, pos = (750,500))
def up4():
    animate(spider2, tween = 'bounce_end', duration =2,on_finished = up3, pos = (750,500))

def one():
    animate(moblin, tween = 'linear', duration =3,on_finished = two, pos = (900,300))
def two():
    animate(moblin, tween = 'linear', duration =4,on_finished = three, pos = (900,100))
def three():
    animate(moblin, tween = 'linear', duration =2,on_finished = four, pos = (700,100))
def four():
    animate(moblin, tween = 'linear', duration =3,on_finished = one, pos = (700,300))

def one1():
    animate(moblin3, tween = 'linear', duration =4,on_finished = two1, pos = (500,100))
def two1():
    animate(moblin3, tween = 'linear', duration =5,on_finished = one1, pos = (100,100))

def one2():
    animate(moblin2, tween = 'linear', duration =5,on_finished = two2, pos = (100,500))
def two2():
    animate(moblin2, tween = 'linear', duration =6,on_finished = one2, pos = (500,500))


def update_mc():
    #maiin character death code
    if mc.colliderect(octo) and mc.level == 1 and not octo.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.colliderect(spider) and mc.level == 2 and not spider.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.colliderect(spider2) and mc.level == 2 and not spider2.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.colliderect(moblin) and mc.level == 3 and not moblin.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.colliderect(moblin2) and mc.level == 3 and not moblin2.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.colliderect(moblin3) and mc.level == 3 and not moblin3.dead:
        clock.schedule_unique(mc_coll,0.1)
    if mc.health ==0:
        mc.dead = True
        #mc.health = 0
        #mc.over = True
        mc.image = 'linkd'
        music.stop()
        if mc.dead == True:
            clock.schedule(over,0.5)
def over():
    mc.over = True
    sounds.lose.play()
    mc.level = -2
def mc_coll():
    #health bar goes down
    mc.health = mc.health - 1

#villain death code
def update_octo():
    if mc.image == 'link4' and mc.colliderect(octo) and mc.level == 1:
        octo.health = octo.health -1
        octo.dead = True
        sounds.it.play()
        mc.passed = 1
def update_spider():
    if mc.image == 'link4' and mc.colliderect(spider) and mc.level == 2:
        spider.health = spider.health -1
        spider.dead = True
        sounds.it.play()
        mc.passed = 1
def update_spider2():
    if mc.image == 'link4' and mc.colliderect(spider2) and mc.level == 2:
        spider2.health = spider.health -1
        spider2.dead = True
        sounds.it.play()
        mc.passed = 1
def update_moblin():
    if mc.image == 'link4' and mc.colliderect(moblin) and mc.level == 3:
        moblin.health = moblin.health -1
        moblin.dead = True
        sounds.it.play()
        mc.passed = 1
def update_moblin2():
    if mc.image == 'link4' and mc.colliderect(moblin2) and mc.level == 3:
        moblin2.health = moblin2.health -1
        moblin2.dead = True
        sounds.it.play()
        mc.passed = 1
def update_moblin3():
    if mc.image == 'link4' and mc.colliderect(moblin3) and mc.level == 3:
        moblin3.health = moblin3.health -1
        moblin3.dead = True
        sounds.it.play()
        mc.passed = 1
# These next functions update the walls/barriers for the whole game
def update_bumper():
    if mc.level == 0:
        if mc.colliderect(bar):
            mc.right -=10
        if mc.colliderect(bar2):
            mc.left +=10
        if mc.colliderect(bar3) or mc.colliderect(bar4):
            mc.top +=10
        if mc.colliderect(bar5)or mc.colliderect(bar6):
            mc.bottom -=10
    if mc.level ==1:
        if mc.colliderect(bumper)or mc.colliderect(bumper3) or mc.colliderect(bumper11) or mc.colliderect(bumper14) or mc.colliderect(bumper15)or mc.colliderect(bumper16):
            mc.top +=10
        if mc.colliderect(bumper2)or mc.colliderect(bumper5):
            mc.right-=10
        if mc.colliderect(bumper6) or mc.colliderect(bumper7) or mc.colliderect(bumper8) or mc.colliderect(bumper9)or mc.colliderect(bumper10):
            mc.bottom -=10
        if  mc.colliderect(bumper4) or mc.colliderect(bumper12) or mc.colliderect(bumper13):
            mc.left+=10
    if mc.level == 2:
        if mc.colliderect(wall) or mc.colliderect(wall4) or mc.colliderect(square) or mc.colliderect(logb)or mc.colliderect(logb5):
            mc.bottom -= 10
        if mc.colliderect(wall2) or mc.colliderect(wall5) or mc.colliderect(square2) or mc.colliderect(logb4)or mc.colliderect(logb8):
            mc.top += 10
        if mc.colliderect(wall3) or mc.colliderect(square4) or mc.colliderect(logb3) or mc.colliderect(logb7):
            mc.left += 10
        if mc.colliderect(wall6) or mc.colliderect(wall7) or mc.colliderect(square3)or mc.colliderect(logb2)or mc.colliderect(logb6):
            mc.right -=10
    if mc.level == 3:
        if mc.colliderect(obst) or mc.colliderect(obst4):
            mc.top +=10
        if mc.colliderect(obst2)or mc.colliderect(obst7):
            mc.bottom -=10
        if mc.colliderect(obst3):
            mc.left += 10
        if mc.colliderect(obst5)or mc.colliderect(obst6):
            mc.right -=10
    if mc.level == 1:
        if mc.colliderect(barrier2):
            mc.right -=10
            sounds.boing.play()
def update_barrier():
    if octo.dead == False and mc.level == 1:
        if mc.colliderect(barrier):
            mc.left +=10
            sounds.boing.play()
    if spider.dead == False and spider2.dead == False and mc.level == 1:
        if mc.colliderect(barrier3):
            mc.top +=10
            sounds.boing.play()
# In this function I have the restart button and the main character controls
def on_key_down():
    if keyboard.r and mc.level == -2:
        sounds.lose.stop()
        octo.pos = (540,450)
        mc.dead = False
        music.play('title')
        mc.backround = 'scr'
        #mc.dead = False
        octo.dead = False
        sword.image ='sword2'
        stat.image = 'stat3'
        sword.grabbed = False
        octo.health = 1
        spider.health = 1
        spider.dead = False
        spider2.health = 1
        spider2.dead = False
        moblin.health = 1
        moblin.dead = False
        moblin2.health = 1
        moblin2.dead = False
        moblin3.health = 1
        moblin3.dead = False
        mc.health = 5
        mc.level = -1
        mc.image = 'main'
        mc.over = False
        mc.passed = 0
        mc.w = False
        mc.win = False
        draw()
    if keyboard.SPACE and not mc.dead and sword.grabbed == True:
        mc.image = 'link4'
        sounds.swoosh.play()
    if keyboard.LEFT and not mc.dead:
        if mc.image == 'main'or mc.image == 'link4' or mc.image == 'main2'or mc.image == 'main3' or mc.image == 'main4'or mc.image == 'main8'or mc.image =='main9'or mc.image =='main10'or mc.image =='main11'or mc.image =='main12'or mc.image =='main13' or mc.image== 'main14' or mc.image == 'main15' or mc.image =='main16':
            mc.image = 'main5'
        elif mc.image =='main5':
            mc.image ='main6'
        elif mc.image =='main6':
            mc.image ='main7'
        elif mc.image =='main7':
            mc.image ='main8'

        mc.right -=10
    if keyboard.RIGHT and not mc.dead:
        if mc.image == 'main'or mc.image == 'link4' or mc.image == 'main5'or mc.image == 'main6' or mc.image =='main7' or mc.image =='main8'or mc.image =='main9'or mc.image =='main10'or mc.image =='main11'or mc.image =='main12'or mc.image =='main13' or mc.image== 'main14' or mc.image == 'main15' or mc.image =='main16':
            mc.image = 'main2'
        elif mc.image=='main2':
            mc.image ='main3'
        elif mc.image=='main3':
            mc.image ='main4'
        elif mc.image=='main4':
            mc.image ='main'
        mc.right +=10
    if keyboard.UP and not mc.dead:
        if mc.image == 'main'or mc.image == 'link4' or mc.image == 'main12' or mc.image =='main2' or mc.image =='main3'or mc.image =='main4' or  mc.image == 'main5'or mc.image == 'main6' or mc.image =='main7' or mc.image =='main8'or mc.image =='main13' or mc.image== 'main14' or mc.image == 'main15' or mc.image =='main16':
            mc.image = 'main9'
        elif mc.image=='main9':
            mc.image ='main10'
        elif mc.image=='main10':
            mc.image ='main11'
        elif mc.image=='main11':
            mc.image ='main12'
        mc.top -=10

    if keyboard.DOWN and not mc.dead:
        if mc.image == 'main'or mc.image == 'link4' or mc.image == 'main16' or mc.image =='main2' or mc.image =='main3'or mc.image =='main4' or  mc.image == 'main5'or mc.image == 'main6' or mc.image =='main7' or mc.image =='main8'or mc.image =='main9'or mc.image =='main10'or mc.image =='main11'or mc.image =='main12':
            mc.image = 'main13'
        elif mc.image=='main13':
            mc.image ='main14'
        elif mc.image=='main14':
            mc.image ='main15'
        elif mc.image=='main15':
            mc.image ='main16'
        mc.top +=10