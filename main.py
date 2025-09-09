import numpy as np
import time

canvas =[]
size=1
density=25
a=1
rpm=50

for i in range(-size*density,density*size+1):
    curY=[]
    for i in range(-size*density,density*size+1):
        curY.append(". ")
    canvas.append(curY)

def graph(x,y):
    xInd=int(round(density*x+density*size))
    yInd=int(round(density*-y+density*size))
    canvas[yInd][xInd]="# "

def graphLine(x1,y1,x2,y2,points):
    xSet=np.linspace(x1,x2,points)
    ySet=np.linspace(y1,y2,points)
    for i in range(0,len(xSet)):
        graph(xSet[i],ySet[i])


def printCanvas():
    for n in range(0,len(canvas)):
        curRow=""
        for i in range(0,len(canvas[n])):
            curRow+=canvas[n][i]
        print(curRow)

def clearCanvas():
    global canvas
    canvas=[]
    for i in range(-size*density,density*size+1):
        curY=[]
        for i in range(-size*density,density*size+1):
            curY.append(". ")
        canvas.append(curY)
    
clearCanvas()

for n in np.linspace(-1,1,50):
    graph(n,0)
    graph(0,n)


'''
for i in np.linspace(1,360,360):
    time.sleep(.05)
    clearCanvas()
    graph(np.sin(i*np.pi/180),np.cos(i*np.pi/180))
    printCanvas()
'''

for i in np.linspace(0,4*np.pi,720):
    time.sleep(60/(rpm*360))
    clearCanvas()
    #sides
    for a in np.linspace(0,2*np.pi,5):
        graphLine(np.sin(i+a),1/3*np.cos(i+a)+.5,np.sin(i+a),1/3*np.cos(i+a)-.5,int(density*1.5))
        graphLine(np.sin(i+a),1/3*np.cos(i+a)+.5,np.sin(i+a+2*np.pi/4),1/3*np.cos(i+a+2*np.pi/4)+.5,int(density*1.5))
        graphLine(np.sin(i+a),1/3*np.cos(i+a)-.5,np.sin(i+a+2*np.pi/4),1/3*np.cos(i+a+2*np.pi/4)-.5,int(density*1.5))

    printCanvas()