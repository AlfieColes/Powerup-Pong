import pygame
import wall
import globals
import ball
import random
import paddle
import scoring

class Powerup(wall.Wall):
    def __init__(self, pos, dimensions, surface):
        self.rect = pygame.Rect(pos, dimensions)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(surface, dimensions))
        globals.powerupList.append(self)

    def delete(self):
        if self in globals.powerupList:
            globals.powerupList.remove(self)


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        self.delete()

        #start a new timer that spawns a new powerup when finished
        gameContext["generalTimerMan"].newTimer(random.randint(globals.minPowerupSpawnTime, globals.maxPowerupSpawnTime),
                                                name= "Powerup Spawn Cooldown",
                                                 onEnd = spawnPowerup,
                                                  onEndParams = gameContext)


class PowerupSpawnBall(Powerup): #spawns a ball
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupSpawnBall"], dimensions))



    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        newBall = ball.Ball(globals.ballSpawnPoint, globals.defaultBallRadius, globals.ballImage)
        newBallVel = pygame.math.Vector2((-globals.currentBallVel, 0))
        newBallVel = newBallVel.rotate(random.randint(30,150))
        newBall.setVel(newBallVel)



class PowerupShrinkPaddle(Powerup): #halves the paddle size
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupShrinkPaddle"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        shrinkFactor = 2 #how much the paddle is shrunk by

        currentPaddleDimensions = gameContext["paddle1"].getDimensions()
        paddleCenterX = gameContext["paddle1"].getRect().centerx #get this before resizing

        gameContext["paddle1"].setDimensions((currentPaddleDimensions[0] /shrinkFactor, currentPaddleDimensions[1])) #set new shrunk dimensions
        gameContext["paddle1"].setCenterX(paddleCenterX) #recenter paddle

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Shrink Paddle",
                                                onEnd = lambda onEndParams : (onEndParams["paddle1"].setDimensions((onEndParams["paddle1"].getDimensions()[0] * shrinkFactor, onEndParams["paddle1"].getDimensions()[1]))), #good luck reading this idiot
                                                onEndParams = gameContext)



class PowerupGrowPaddle(Powerup): #increase width of paddle
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupGrowPaddle"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        growFactor = 2

        currentPaddleDimensions = gameContext["paddle1"].getDimensions()
        paddleCenterX = gameContext["paddle1"].getRect().centerx #get this before resizing

        gameContext["paddle1"].setDimensions((currentPaddleDimensions[0] * growFactor, currentPaddleDimensions[1]))
        gameContext["paddle1"].setCenterX(paddleCenterX) #recenter paddle

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Grow Paddle",
                                                onEnd = lambda onEndParams : (onEndParams["paddle1"].setDimensions((onEndParams["paddle1"].getDimensions()[0] / growFactor, onEndParams["paddle1"].getDimensions()[1]))), 
                                                onEndParams = gameContext)
        



class PowerupReverseControls(Powerup): #reverse controls of paddle
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupReverseControls"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        gameContext["paddle1"].setMoveVel(-gameContext["paddle1"].getMoveVel())
        gameContext["powerupTimerMan"].newTimer(5, 
                                                name="Reverse Controls",
                                                 onEnd = lambda onEndParams: (onEndParams["paddle1"].setMoveVel(-onEndParams["paddle1"].getMoveVel())), 
                                                 onEndParams = gameContext)
        

class PowerupTimeSlowdown(Powerup): #slow down time
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupTimeSlowdown"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        factor = 2

        gameContext["dtMult"] = gameContext["dtMult"] / factor

        def onEndFunc(onEndParams):
            onEndParams["dtMult"] = onEndParams["dtMult"] * factor

        gameContext["powerupTimerMan"].newTimer(10,
                                                name = "Time Slowdown",
                                                onEnd = onEndFunc, 
                                                onEndParams = gameContext)
        

class PowerupTimeSpeedup(Powerup): #speed up time
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupTimeSpeedup"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        factor = 1.5

        gameContext["dtMult"] = gameContext["dtMult"] * factor

        def onEndFunc(onEndParams):
            onEndParams["dtMult"] = onEndParams["dtMult"] / factor

        gameContext["powerupTimerMan"].newTimer(10,
                                                name = "Time Speedup",
                                                onEnd = onEndFunc, 
                                                onEndParams = gameContext)
        

class PowerupSpawnWalls(Powerup): #spawn some square walls in random places
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupSpawnWalls"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)
        wallDimensions = (100,100)
        numOfWalls = 3
        createdWallList = []

        for i in range(numOfWalls):
            pos = (random.randint(globals.fieldCenter[0] - (globals.fieldWidth/2), globals.fieldCenter[0] + (globals.fieldWidth/2) - (wallDimensions[0])), random.randint(globals.fieldCenter[1] - 400, globals.fieldCenter[1]))
            createdWallList.append(wall.Wall(pos, wallDimensions, globals.sprites["wall square"]))

        def onEndFunc(onEndParams):
            for wall in onEndParams["createdWallList"]:
                wall.delete()


        gameContext["powerupTimerMan"].newTimer(10,
                                               name = "Walls",
                                               onEnd = onEndFunc,
                                               onEndParams = {"createdWallList": createdWallList}

        )

class PowerupRaisePaddle(Powerup): #raise paddle
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupRaisePaddle"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        moveAmount = 50

        paddlePos = gameContext["paddle1"].getPos()

        gameContext["paddle1"].setPos((paddlePos[0], paddlePos[1] - moveAmount))

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Raised Paddle", 
                                                onEnd = lambda onEndParams : onEndParams["paddle1"].setPos((onEndParams["paddle1"].getPos()[0], onEndParams["paddle1"].getPos()[1] + moveAmount)),
                                                onEndParams = gameContext)
        

class PowerupBallAcceleration(Powerup): #apply acceleration (gravity) to ball
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupGravity"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        acceleration = (0, 1000)
        currentBallAcceleration = ball_.getAcceleration()
        ball_.setAcceleration((currentBallAcceleration[0] + acceleration[0], currentBallAcceleration[1] + acceleration[1]))

        def onEndFunc(onEndParams): #reset the acceleration
            appliedAcceleration = onEndParams["acceleration"]
            currentBallAcceleration = onEndParams["ball"].getAcceleration()
            ballVel = onEndParams["ball"].getVel()

            onEndParams["ball"].setAcceleration((currentBallAcceleration[0] - appliedAcceleration[0], currentBallAcceleration[1] - appliedAcceleration[1])) #reset acceleration

            if abs(ballVel[1]) < 200: #prevent the vertical velocity being too small when ending acceleration
                if ballVel[1] < 0:
                    onEndParams["ball"].setVel((ballVel[0], -200))
                else:
                    onEndParams["ball"].setVel((ballVel[0], 200))

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Ball Acceleration", 
                                                onEnd = onEndFunc, 
                                                onEndParams = {"ball" : ball_, "acceleration" : acceleration})
        

class PowerupChangeBallVel(Powerup): #reverses ball vel, with a small angle change
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupChangeBallVel"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        ballVel = ball_.getVel()
        ball_.setVel(ballVel.rotate(random.randint(150,210)))


class PowerupPointGiverWall(Powerup):
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupPointGiverWall"], dimensions))


    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        wallDimensions = (100,100)

        pos = (globals.fieldCenter[0] - wallDimensions[0]/2, globals.fieldCenter[1] - wallDimensions[1]/2)

        pointGiverWall = wall.Wall(pos, wallDimensions, globals.sprites["pointGiverWall square"], collideFunction = lambda : scoring.setScore(scoring.getScore() + 1))

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Point Wall", 
                                                onEnd = lambda onEndParams : onEndParams["pointGiverWall"].delete(),
                                                onEndParams = {"pointGiverWall" : pointGiverWall})



class PowerupBarrier(Powerup):
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(globals.sprites["powerupBarrier"], dimensions))

    def onCollide(self, ball_, isHorizontal, gameContext = {}):
        super().onCollide(ball_, isHorizontal, gameContext)

        barrierDimensions = (400, 48)

        pos = (globals.fieldCenter[0] - barrierDimensions[0]/2, globals.fieldPos[1]+ globals.fieldHeight - globals.defaultPaddleY - barrierDimensions[1])

        barrier = wall.Wall(pos, barrierDimensions, globals.sprites["barrier"])

        gameContext["powerupTimerMan"].newTimer(10, 
                                                name = "Barrier", 
                                                onEnd = lambda onEndParams : onEndParams["barrier"].delete(),
                                                onEndParams = {"barrier" : barrier})



        


def spawnPowerup(gameContext):
    #powerupList = [PowerupBallAcceleration]
    powerupList = [PowerupSpawnBall, PowerupGrowPaddle, PowerupShrinkPaddle, PowerupReverseControls, PowerupTimeSpeedup, PowerupTimeSlowdown, PowerupSpawnWalls, PowerupRaisePaddle, PowerupBallAcceleration, PowerupChangeBallVel, PowerupPointGiverWall, PowerupBarrier]

    singlePowerups = [PowerupGrowPaddle, PowerupShrinkPaddle, PowerupTimeSpeedup] #powerups that there should only be one of at once

    for powerup in globals.powerupList: #removes powerups that shouldnt spawn more than one at a time
        if type(powerup) in singlePowerups:
            powerupList.remove(type(powerup))



    angle = random.randint(0,360)
    length = random.randint(0,globals.powerupSpawnRadius)
    vector = pygame.math.Vector2(length, 0)
    vector = vector.rotate(angle)
    pos = (vector[0] + globals.powerupSpawnCenter[0], vector[1] + globals.powerupSpawnCenter[1])
    powerupList[random.randint(0, len(powerupList)-1)](pos, globals.powerupDimensions, globals.sprites["powerup"])

    if len(globals.powerupList) < globals.maxPowerupsOnScreen:
        gameContext["generalTimerMan"].newTimer(random.randint(globals.minPowerupSpawnTime, globals.maxPowerupSpawnTime),
                                                name= "Powerup Spawn Cooldown",
                                                 onEnd = spawnPowerup,
                                                  onEndParams = gameContext)



        