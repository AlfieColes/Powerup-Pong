import time
import timer

class TimerMan():
    def __init__(self):
        self.timerList = []

    def getTimerList(self):
        return self.timerList
    
    
    def newTimer(self, time, name = "", onEnd = lambda p: True, onEndParams = {}):
        self.timerList.append(timer.Timer(time, name, onEnd, onEndParams))

    def runTimers(self, dt):
        for timer in self.timerList:
            timer.decrement(dt)

            if timer.getTime() < 0: #if the timer has run out
                if timer in self.timerList:
                    self.timerList.remove(timer) #remove timer and call onEnd
                    timer.onEnd(timer.onEndParams)
        