import pygame
import globals
import math
import movableObject
import random

class Ball(movableObject.MovableObject):
    def __init__(self, pos, radius, sprite):
        super().__init__(pos, (radius*2, radius*2), sprite)
        globals.ballList.append(self)

    def delete(self):
        if self in globals.ballList:
            globals.ballList.remove(self)


    def moveHorizontally(self, dt, gameContext = {}):
        super().moveHorizontally(dt)
        self.checkForCollisions(True, gameContext) #we are resolving horizontally
    
    def moveVertically(self, dt, gameContext = {}):
        super().moveVertically(dt)
        self.checkForCollisions(False, gameContext)

    def checkForCollisions(self, isHorizontal, gameContext = {}):
        #loop through every wall and check if ball is colliding with the wall
        for wall in globals.wallList:
            if self.rect.colliderect(wall.rect):
                #if they are colliding, run the wall's onCollide method
                wall.onCollide(self, isHorizontal, gameContext)

                

        for movWall in globals.movingWallList:
            if self.rect.colliderect(movWall.rect):
                movWall.onCollide(self, isHorizontal, gameContext)

        for powerup in globals.powerupList:
            if self.rect.colliderect(powerup.rect):
                powerup.onCollide(self, isHorizontal, gameContext)

                
                


                

        



