import pygame
import paddle
import globals
import ball
import random

def userInput(eventList, paddle1):
    keys = pygame.key.get_pressed()  # Checking pressed keys

    if keys[pygame.K_a] or keys[pygame.K_LEFT]: #paddle left
        paddle.paddleLeft(paddle1)
    
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]: #paddle right
        paddle.paddleRight(paddle1)

    #if keys[pygame.K_w]: #(TEMP) paddle up
    #    paddle.paddle1.setVel((paddle.paddle1.getVel()[0],-globals.defaultPaddleVel))

    #if keys[pygame.K_s]:#(TEMP) paddle down
    #    paddle.paddle1.setVel((paddle.paddle1.getVel()[0],globals.defaultPaddleVel))

    if keys[pygame.K_2]: #(TEMP, HOLD) spawn new ball
        newBall = ball.Ball((random.randint(0,800),random.randint(0,800)), 10, globals.ballImage)
        newBall.setVel((random.randint(-1000,1000), random.randint(-1000,1000)))




    for event in eventList:
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1: #(TEMP) spawn new ball
                for i in range(1000):
                    #newBall = ball.Ball((200,200), 10, globals.ballImage)
                    newBall = ball.Ball((random.randint(0,800),random.randint(0,800)), 10, globals.ballImage)
                    newBall.setVel((random.randint(-1000,1000), random.randint(-1000,1000)))

            if event.key == pygame.K_l:
                print(len(globals.ballList))


