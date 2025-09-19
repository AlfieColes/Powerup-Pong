import movableObject
import wall
import movingWall
import globals

#the paddle
class Paddle(movingWall.MovingWall):
    def __init__(self, pos, dimensions, surface, moveVel):
        super().__init__(pos, dimensions, surface)
        self.moveVel = moveVel

    def getMoveVel(self):
        return self.moveVel
    
    def setMoveVel(self, newMoveVel):
        self.moveVel = newMoveVel
    
    def moveHorizontally(self, dt):
        super().moveHorizontally(dt)
        self.setPos(
            (min(
                max(self.getPos()[0], globals.fieldPos[0] + globals.borderWidth), 
                         globals.fieldPos[0] + globals.fieldWidth + (globals.borderWidth) - self.rect.width)
                         , self.getPos()[1]))
        
        #im sorry if you need to change this, good luck
        #basically this keeps the paddle within the field
    
    def onCollide(self, ball, isHorizontal, gameContext = {}):
        super().onCollide(ball, isHorizontal)
 
    



def paddleLeft(paddle): #move paddle left
    paddle.setVel((-paddle.moveVel, paddle.getVel()[1]))
    

def paddleRight(paddle): #move paddle right
    paddle.setVel((paddle.moveVel, paddle.getVel()[1]))