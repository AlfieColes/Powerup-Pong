import pygame
import globals
import math
import time

class Wall():
    def __init__(self, pos, dimensions, surface, collideFunction = lambda : True):
        self.rect = pygame.Rect(pos, dimensions)
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(surface, dimensions))
        self.collideFunction = collideFunction
        globals.wallList.append(self)
        


    def onCollide(self, ball, isHorizontal, gameContext = {}):
        ballVel = ball.getVel() #get velocity of ball
        ballPos = ball.getPos() #get pos of ball

        #is the collision being resolved horizontally or vertically?
        if isHorizontal:
            #move the ball to the outside of the wall that it collided with

            if ballVel[0] < 0: #if moving left
                ball.setPos((self.rect.x + self.rect.width, ballPos[1]))

            else: #if moving right
                ball.setPos((self.rect.x - ball.rect.width, ballPos[1]))

            #reflect the ball horizontally
            ball.setVel((-ballVel[0], ballVel[1]))

            


        else:

            if ballVel[1] < 0: #if moving up
                ball.setPos((ballPos[0], self.rect.y + self.rect.height))

            else: #if moving down
                ball.setPos((ballPos[0], self.rect.y - ball.rect.height))


            #reflect the ball vertically
            ball.setVel((ballVel[0], -ballVel[1]))

        self.collideFunction()

            

    def delete(self):
        if self in globals.wallList:
            globals.wallList.remove(self)

    def onRender(self):
        globals.screen.blit(self.surface, self.rect.topleft)
        #pygame.draw.rect(globals.screen, (255,255,255), self.rect)
