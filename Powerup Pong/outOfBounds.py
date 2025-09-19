import wall
import scoring
import globals
import random
import pygame

class OutOfBounds(wall.Wall):
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        self.surface = False

    def onCollide(self, ball, isHorizontal, gameContext = {}):
        onOutOfBounds(ball)

    def onRender(self):
        pass #prevent it rendering so its invisible


def onOutOfBounds(ball):
    scoring.setLives(scoring.getLives()-1)
    if len(globals.ballList) > globals.maxNumberOfBalls:
        globals.ballList.remove(ball)
    
    else:
        ball.setPos(globals.ballSpawnPoint)
        #ball.setVel((500,-500))

        
        newBallVel = pygame.math.Vector2((-globals.currentBallVel, 0))
        newBallVel = newBallVel.rotate(random.randint(30,150))
        ball.setVel(newBallVel)
