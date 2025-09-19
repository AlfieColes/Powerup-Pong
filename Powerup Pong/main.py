import pygame
import globals
import ball
import random
import wall
import movingWall
import userInput
import paddle
import userInput
import outOfBounds
import scoring
import powerup
import timerMan
import math

pygame.init()
pygame.font.init()

def makeBorders(): #makes borders of the field
    wall.Wall((globals.fieldPos), (globals.fieldWidth + (globals.borderWidth * 2), globals.borderWidth), globals.sprites["wall top"],
               collideFunction = lambda : (
                   scoring.setScore(scoring.getScore()+1))) #top
    
    wall.Wall((globals.fieldPos[0], globals.fieldPos[1] + globals.borderWidth), (globals.borderWidth, globals.fieldHeight), globals.sprites["wall left"]) #left
    wall.Wall((globals.fieldPos[0], globals.fieldPos[1] + globals.fieldHeight + globals.borderWidth), (globals.fieldWidth + (globals.borderWidth * 2), globals.borderWidth), globals.sprites["wall bottom"]) #bottom
    wall.Wall((globals.fieldPos[0] + globals.fieldWidth + globals.borderWidth, globals.fieldPos[1] + globals.borderWidth), (globals.borderWidth, globals.fieldHeight), globals.sprites["wall right"]) #right
    outOfBounds.OutOfBounds((globals.fieldPos[0] + globals.borderWidth, globals.fieldPos[1] + globals.fieldHeight + globals.borderWidth - 50), (globals.fieldWidth + globals.borderWidth, 50), globals.sprites["wall side old"])

    outOfBounds.OutOfBounds((0, -500), (2000, 500), globals.wallImage) #offscreen top
    outOfBounds.OutOfBounds((-500, 0), (500, 2000), globals.wallImage) #offscreen left
    outOfBounds.OutOfBounds((0, globals.scrH + 1), (2000, 500), globals.wallImage) #offscreen bottom
    outOfBounds.OutOfBounds((globals.scrW + 1, 0), (500, 2000), globals.wallImage)

for i in range(0):
    wall.Wall((random.randint(0,800), random.randint(0,800)), (random.randint(0,100), random.randint(0,100)), globals.wallImage)


def drawStats(powerupTimerMan):
    globals.screen.blit(globals.smallFont.render("Score: " + str(scoring.getScore()), True, globals.scoreTextColour), globals.scoreTextPos)
    globals.screen.blit(globals.smallFont.render("Lives: " + str(scoring.getLives()), True, globals.livesTextColour), globals.livesTextPos)

    for index, powerupTimer in enumerate(powerupTimerMan.getTimerList()):
        timerName = powerupTimer.getName()
        timeRemaining = powerupTimer.getTime()
        globals.screen.blit(globals.smallFont.render(timerName + " : " + str(round(timeRemaining, 2)), True, globals.powerupTimerTextColour), (globals.scoreTextPos[0], globals.livesTextPos[1] + 40 + (20*index)))




def runAllOnUpdates(dt, warpedDT, gameContext, timerMans):
    #first everything moves horizontally
    #this is to make handling collisions easier between two moving things
    for movWall_ in globals.movingWallList:
        movWall_.moveHorizontally(warpedDT)
    for ball_ in globals.ballList:
        ball_.moveHorizontally(warpedDT, gameContext)

    #then move everything vertically
    for movWall_ in globals.movingWallList:
        movWall_.moveVertically(warpedDT)
    for ball_ in globals.ballList:
        ball_.moveVertically(warpedDT, gameContext)
    
    #finally call onUpdate
    for movWall_ in globals.movingWallList:
        movWall_.onUpdate(warpedDT)
    for ball_ in globals.ballList:
        ball_.onUpdate(warpedDT)

    for timerMan in timerMans:
        timerMan.runTimers(dt)

        

def runAllOnRenders(powerupTimerMan):
    #render everything
    for ball_ in globals.ballList:
        ball_.onRender()
    for wall_ in globals.wallList:
        wall_.onRender()
    for movWall_ in globals.movingWallList:
        movWall_.onRender()
    for powerup_ in globals.powerupList:
        powerup_.onRender()
    drawStats(powerupTimerMan)


def mainGameLoop():
    globals.wallList = []
    globals.ballList = []
    globals.movingWallList = []
    globals.powerupList = []


    scoring.setScore(0)
    scoring.setLives(20)

    paddle1 = paddle.Paddle((globals.fieldPos[0] + (globals.fieldWidth/2) - (globals.defaultPaddleWidth/2), (globals.fieldHeight + globals.fieldPos[1]) - globals.defaultPaddleY), (globals.defaultPaddleWidth, globals.paddleHeight), globals.wallImage, globals.defaultPaddleVel)


    testBall = ball.Ball((250,250), 10, globals.ballImage)
    testBall.setVel((500,500))
    makeBorders()




    #timers
    generalTimerMan = timerMan.TimerMan()
    powerupTimerMan = timerMan.TimerMan()

    gameContext = {
        "paddle1" : paddle1,
        "generalTimerMan" : generalTimerMan,
        "powerupTimerMan" : powerupTimerMan,
        "dtMult" : 1
        }


    powerup.spawnPowerup(gameContext)





    while scoring.getLives() > 0:
        dt = min(globals.clock.tick(globals.fps) / 1000, 0.1) #time between the last and current frame in seconds
        warpedDT = dt * gameContext["dtMult"] #used for time warp

        #min stops lagspikes ruining everything by capping dt to 0.1
        

        eventList = pygame.event.get() #get user inputs
        for event in eventList:  #for some reason deleting this results in movement not working
                if event.type == pygame.QUIT:
                    quit()

        paddle1.setVel((0,0)) #set paddle's vel to 0, so it only moves when player is holdimg movement key
        #this is because I cant be bothered to code acceleration
        

        userInput.userInput(eventList, paddle1) #handle user input

        runAllOnUpdates(dt, warpedDT, gameContext, (generalTimerMan, powerupTimerMan)) #update everything

        


        globals.screen.fill((0,0,0)) #fill screen in black
        
        runAllOnRenders(powerupTimerMan) #render everything

        pygame.display.flip() #update the screen

    
def gameOverScreen():
    globals.screen.fill((0,0,0))
    globals.screen.blit(globals.bigFont.render(("YOU LOSE"), True, globals.scoreTextColour), (globals.scrW / 2, globals.scrH / 2))
    globals.screen.blit(globals.bigFont.render(("Your Score: " + str(globals.score)), True, globals.scoreTextColour), (globals.scrW / 2, (globals.scrH / 2) + 50))
    globals.screen.blit(globals.medFont.render(("Press enter to try again"), True, globals.scoreTextColour), (globals.scrW / 2, (globals.scrH / 2) + 100))
    pygame.display.flip()
    running = True
    while running:
        eventList = pygame.event.get() #get user inputs
        for event in eventList:  #for some reason deleting this results in movement not working
                if event.type == pygame.QUIT:
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        running = False


def titleScreen():
    globals.screen.fill((0,0,0))
    globals.screen.blit(globals.bigFont.render(("Press any key to play"), True, globals.scoreTextColour), ((globals.scrW / 2) - 200, 100))
    pygame.display.flip()
    running = True
    while running:
        eventList = pygame.event.get() #get user inputs
        for event in eventList:  #for some reason deleting this results in movement not working
                if event.type == pygame.QUIT:
                    quit()
                if event.type == pygame.KEYDOWN:
                    running = False


    
titleScreen()

while True:
    mainGameLoop()
    gameOverScreen()
