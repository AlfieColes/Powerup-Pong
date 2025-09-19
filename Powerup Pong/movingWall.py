import wall
import movableObject
import globals

class MovingWall(movableObject.MovableObject, wall.Wall):
    def __init__(self, pos, dimensions, surface):
        super().__init__(pos, dimensions, surface)
        globals.movingWallList.append(self)


    def onCollide(self, ball, isHorizontal, gameContext = {}): #uses relative velocities

        ballVel = ball.getVel() #get velocity of ball
        ballPos = ball.getPos() #get pos of ball
        relativeBallVel = [ballVel[0] + -self.velocity[0], ballVel[1] + -self.velocity[1]]

        #is the collision being resolved horizontally or vertically?
        if isHorizontal:
            #move the ball to the outside of the wall that it collided with

            if relativeBallVel[0] < 0: #if moving left
                ball.setPos((self.rect.x + self.rect.width, ballPos[1]))


            else: #if moving right
                ball.setPos((self.rect.x - ball.rect.width, ballPos[1]))

            #reflect the ball horizontally

            #use this if you want the bounces to be physically accurate
            #results in the ball being "launched"
            #if I were to add this the ball would have to decelerate in some way
            #maybe decelerates slightly when hitting a normal wall, until back to default velocity?

            #ball.setVel((-relativeBallVel[0], ballVel[1]))
            
            ball.setVel((-ballVel[0], ballVel[1]))

            
        else:

            if relativeBallVel[1] < 0: #if moving up
                ball.setPos((ballPos[0], self.rect.y + self.rect.height))

            else: #if moving down
                ball.setPos((ballPos[0], self.rect.y - ball.rect.height))


            #reflect the ball vertically

            #ball.setVel((ballVel[0], -relativeBallVel[1]))

            ball.setVel((ballVel[0], -ballVel[1]))

#do EVERYTHINGS horizontal movment first, then vertical