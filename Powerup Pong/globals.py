import pygame
from pathlib import Path
import os
import time
import timerMan


#1:4 pixel size
base_dir = Path(__file__).parent.resolve()



pygame.font.init()
#screen stuff
scrW, scrH = 1000, 1000
screen = pygame.display.set_mode((scrW, scrH))


#fps stuff
clock = pygame.time.Clock()
fps = 60

#surfaces / sprites
ballImage = pygame.Surface.convert_alpha(pygame.Surface((50,50)))
ballImage.fill((0,0,0,0))
pygame.draw.circle(ballImage, (255,255,255), (25,25), 25)

wallImage = pygame.Surface.convert(pygame.Surface((1,1)))
wallImage.fill((255,255,255))

#lists
ballList = []
wallList = []
movingWallList = []
powerupList = []


#scoring
score = 0
lives = 5



#fonts
smallFont = pygame.font.SysFont("Arial", 15)
medFont = pygame.font.SysFont("Arial", 20)
bigFont = pygame.font.SysFont("Arial", 25)

#constants
scaleFactor = 4

defaultPaddleWidth = 100
paddleHeight = 20
defaultPaddleY = 50 #how far the paddle is above the bottom of the field
defaultPaddleVel = 600

fieldPos = [140,0]
fieldWidth, fieldHeight = 700,900
borderWidth = 48
fieldCenter = (fieldPos[0] + borderWidth + fieldWidth/2, fieldPos[1] + borderWidth + fieldHeight/2)

scoreTextPos = (0,0)
scoreTextColour = (255,255,255)
livesTextPos = (0,20)
livesTextColour = (255,255,255)
powerupTimerTextColour = (255,255,255)

maxNumberOfBalls = 1

ballSpawnPoint = ((fieldWidth/2) + fieldPos[0], (fieldHeight/2) + fieldPos[1] - 200)
defaultBallVel = 700
currentBallVel = defaultBallVel
defaultBallRadius = 10

minPowerupSpawnTime = 1
maxPowerupSpawnTime = 2
maxPowerupsOnScreen = 2

powerupSpawnRadius = 200
powerupSpawnCenter = fieldCenter
powerupDimensions = (36,36)





def getSprites(base_dir): #returns a dict of sprite surfaces
    sprites = {}
    folderList = [base_dir/"Assets"]
    while len(folderList) > 0: #performs a breadth first search of the assets folder
        currentDir = folderList[0]
        currentDirList = os.listdir(currentDir)
        for file in currentDirList:
            if "." not in file: #if its a folder
                folderList.append(currentDir/file) #add it to folder list
            else: #if its a file
                try:
                    spriteName = file.rsplit(".")[0]
                    sprite = pygame.image.load(currentDir/file)
                    #sprites[spriteName] = pygame.Surface.convert_alpha(pygame.transform.scale_by(sprite, scaleFactor))
                    sprites[spriteName] = sprite
                except:
                    print("ERROR LOADING SPRITE:", file)


        folderList.remove(currentDir)

    return sprites


            

              
sprites = getSprites(base_dir)
