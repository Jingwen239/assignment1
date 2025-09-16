from turtle import *
def drawPatternOne():
    for i in range(100):
        fd(2 * i)
        lt(90)
    done()

def drawPatternTwo():
    speed(10)
    for i in range(200):
        fd(2 * i)
        lt(92)
    done()

drawPatternOne()
clear()

drawPatternTwo()
clear()