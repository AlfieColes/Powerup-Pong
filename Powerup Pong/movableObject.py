import pygame
import globals


#superclass for a on-screen object that can move
#has the pos attribute as pygame rect.topleft only stores intagers, so using pos allows for more accurate movement
#surface is a pygame surface object
class MovableObject():
    def __init__(self, pos, dimensions, surface):
        self.pos = [pos[0], pos[1]]
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(surface, dimensions))
        self.velocity = pygame.math.Vector2(0,0)
        self.rect = pygame.Rect(pos, dimensions)
        self.acceleration = pygame.math.Vector2(0,0)

    def setPos(self, newPos):
        #update pos and topleft of rect
        self.pos[0], self.pos[1] = newPos[0], newPos[1]
        self.rect.x = round(self.pos[0])
        self.rect.y = round(self.pos[1])

    def getPos(self):
        return self.pos
    
    def setAcceleration(self, newAcc):
        self.acceleration[0], self.acceleration[1] = newAcc[0], newAcc[1]

    def getAcceleration(self):
        return self.acceleration
    
    def getRect(self):
        return self.rect
    
    def setCenter(self, newCenter):
        dimensions = self.getDimensions()
        newPos = (newCenter[0] - (dimensions[0]/2), newCenter[1] - (dimensions[1]/2))
        self.setPos(newPos)

    def setCenterX(self, newCenterX):
        dimensions = self.getDimensions()
        newPos = (newCenterX - (dimensions[0]/2), self.getPos()[1])
        self.setPos(newPos)

    def setCenterY(self, newCenterY):
        dimensions = self.getDimensions()
        newPos = (self.getPos()[0], newCenterY - (dimensions[1]/2))
        self.setPos(newPos)



    def setVel(self, newVel):
        self.velocity[0] = newVel[0]
        self.velocity[1] = newVel[1]

    def getVel(self):
        return self.velocity
    
    def setDimensions(self, newDimensions):
        self.rect.width = newDimensions[0]
        self.rect.height = newDimensions[1]

        #rescale the image to new dimensions
        self.surface = pygame.Surface.convert_alpha(pygame.transform.scale(self.surface, newDimensions))

    def getDimensions(self):
        return (self.rect.width, self.rect.height)

    #def move(self, dt):
    #    self.setPos((self.pos[0] + (self.velocity[0] * dt), self.pos[1] + (self.velocity[1] * dt)))


    def accelerateHorizontally(self, dt):
        vel = self.getVel()
        acceleration = self.getAcceleration()
        self.setVel((vel[0] + (acceleration[0] * dt), vel[1]))


    def accelerateVertically(self, dt):
        vel = self.getVel()
        acceleration = self.getAcceleration()
        self.setVel((vel[0], vel[1] + (acceleration[1] * dt)))


    def moveHorizontally(self, dt):
        self.accelerateHorizontally(dt)
        self.setPos((self.pos[0] + (self.velocity[0] * dt), self.pos[1]))#

    def moveVertically(self, dt):
        self.accelerateVertically(dt)
        self.setPos((self.pos[0], self.pos[1] + (self.velocity[1] * dt)))

    def onUpdate(self, dt):
        #self.move(dt)
        pass

    def onRender(self):
        globals.screen.blit(self.surface, self.rect.topleft)