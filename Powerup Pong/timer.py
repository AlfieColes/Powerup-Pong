import time

class Timer():
    def __init__(self, time, name = "", onEnd = lambda p: True, onEndParams = {}):
        self.time = time
        self.name = name
        self.onEnd = onEnd #function that runs when timer finishes
        self.onEndParams = onEndParams #params for onEnd

    def setTime(self, newTime):
        self.time = newTime
    
    def getTime(self):
        return self.time
    
    def setName(self, newName):
        self.name = newName

    def getName(self):
        return self.name
    
    def setOnEnd(self, newOnEnd):
        if type(newOnEnd) == function:
            self.onEnd = newOnEnd

    def setOnEndParams(self, newOnEndParams):
        if type(newOnEndParams) == dict:
            self.onEndParams = newOnEndParams

    def decrement(self, dt): #decrease the time by the time passed since last decrement
        self.setTime(self.getTime() - dt)
