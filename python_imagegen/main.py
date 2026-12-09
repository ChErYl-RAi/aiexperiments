import os
from PIL import Image
import random
import pygame
from pygame.locals import *
pygame.init()
threshold=int(input("input thresshold (recommended 20000-30000)      "))
sg= input("save gif? Y/n      ").lower() == "y"
screen = pygame.display.set_mode((640, 520))

# to store files in a list
rawlist = []

# dirs=directories
for (root, dirs, file) in os.walk("dataset/"):
    for f in file:
        if '.png' in f:
            rawlist.append("dataset/"+f)

#print(rawlist)

rampup=False
stagnationcounter=0

dataset=[]
for fil in rawlist:
    im = Image.open(fil)
    px = im.load()
    rows=[]
    for i in range(64):
        column=[]
        for j in range(64):
            column.append((float(px[i,j][0])/255+float(px[i,j][1])/255+float(px[i,j][2])/255)/3)
        rows.append(column)
    dataset.append(rows)

for i in range(random.randint(1,7)):
    dataset.append(random.choice(dataset))
for i in range(random.randint(3,5)):
    dataset.append(random.choice(dataset))
    dataset.append(random.choice(dataset))
for i in range(random.randint(1,3)):
    dataset.append(random.choice(dataset))
    dataset.append(random.choice(dataset))
    dataset.append(random.choice(dataset))

#print(dataset)

randimages=[]
randimagescores=[]
for img in range(100):
    rows=[]
    for i in range(64):
        column=[]
        for j in range(64):
            column.append(
                round(random.random(),3)
            )
        rows.append(column)
    randimages.append(rows)
    randimagescores.append(0)
framse=[]
lastbest=0
shouldgo=True
fr=0
simto=[0]*len(rawlist)
overtime=[[0 for i in range(100)] for i in range(10)]
previousscores=[0]*100
#print(randimages[0])
while shouldgo:
    for event in pygame.event.get():
        if event.type == QUIT:
            shouldgo=False
    for randimgnum in range(len(randimages)):
        randimg=randimages[randimgnum]
        score = 0
        for srcimg in dataset:
            for x in range(64):
                for y in range(64):
                    score-=abs(randimg[x][y]-srcimg[x][y])
        randimagescores[randimgnum]=score

    ottemp=[0]*100
    for randimgnum in range(len(randimages)):
        ottemp[randimgnum]=randimagescores[randimgnum]-previousscores[randimgnum]
    previousscores=randimagescores.copy()
    overtime.insert(0,ottemp)
    overtime.pop()
    

    
    randimgzzz=randimages[0]
    score = 0
    for srcimgid in range(len(rawlist)):
        srcimgzzz=dataset[srcimgid]
        zzzcore=0
        scc=0
        for x in range(64):
            for y in range(64):
                zzzcore-=abs(randimgzzz[x][y]-srcimgzzz[x][y])
                scc+=1
        simto[srcimgid]=float(zzzcore)/float(scc)
        

    #print(randimagescores)

    #print("hola mundo B)")

    combined = list(zip(randimagescores, randimages))
    combined.sort(key=lambda x: x[0], reverse=True)
    randimagescores = [x[0] for x in combined]
    randimages = [x[1] for x in combined]
    print(randimagescores[0]-lastbest, "                    ", randimagescores[0])
    #if randimagescores[0]-lastbest!=0.0:
    if sg:
        screen.fill((0, 0, 0))
        for row in range(10):
                for column in range(5):
                    for x in range(64):
                        for y in range(64):
                            n=row+column*10
                            col=randimages[n][x][y]*255
                            pygame.draw.rect(screen,(col,col,col),(x+row*64,y+column*64,1,1))
    if randimagescores[0]>-threshold and randimagescores[0]-lastbest>0:
        shouldgo= False
    if stagnationcounter>20:
        shouldgo= False
    if randimagescores[0]-lastbest<15:
        rampup=True
        stagnationcounter+=1
        print(stagnationcounter)
    else:
        rampup=False
        stagnationcounter=max(stagnationcounter-1,0)
    tmp=-2000000000
    if sg:
        for h in range(len(simto)):
        #    pygame.draw.rect(screen,(0,255,0),(0,320+(200/len(simto))*h,int(40/(-simto[h])),(200/len(simto))-1))
            if simto[h]>tmp:
                screen.blit(pygame.image.load(rawlist[h]),(500,410))
                tmp=simto[h]

        maxdelta=max(abs(v) for row in overtime for v in row)
        if maxdelta==0:
            maxdelta=1

        for row in range(len(overtime)-1):
            for imag in range(len(overtime[row+1])):
                pygame.draw.line(
                    screen,
                    (0,255,0),
                    (
                        300-30*row,
                        int(420-90*(overtime[row][imag]/maxdelta))
                    ),
                    (
                        300-30*(row+1),
                        int(420-90*(overtime[row+1][imag]/maxdelta))
                    ),
                    1
                )
        pygame.image.save(screen, "resultstimelapse/frame"+str(fr)+".png")
        framse.append("resultstimelapse/frame"+str(fr)+".png")
        pygame.display.flip()
    fr+=1
    lastbest=randimagescores[0]
    randimagescores=[]
    randimages=randimages[0:50]
    randimages.extend([ [row[:] for row in img] for img in randimages ])
    randimagescores = [0] * 100

    for randimgnum in range(70):
        randimg=randimages[randimgnum+30]
        score = 0
        for x in range(64):
            for y in range(64):
                orig=randimg[x][y]
                randtmp=random.random()
                score = 0
                scorenew = 0
                for srcimg in dataset:
                    score-=abs(orig-srcimg[x][y])
                    if rampup:
                        scorenew-=abs(randtmp-srcimg[x][y])
                    else:
                        scorenew-=abs((orig*0.4+randtmp*0.6)-srcimg[x][y])
                if scorenew>score:
                    if rampup:
                        randimages[randimgnum+30][x][y]=randtmp
                    else:
                        randimages[randimgnum+30][x][y]=orig*0.4+randtmp*0.6
                
        

screen = pygame.display.set_mode((64, 64))
for x in range(64):
    for y in range(64):
        col=randimages[0][x][y]*255
        pygame.draw.rect(screen,(col,col,col),(x,y,1,1))
pygame.image.save(screen, "final.png")


if sg:
    ima2ges=[]
    for img in framse:
        ima2ges.append(Image.open(img))
    ima2ges[0].save('resultstimelapse/gif.gif',
        save_all=True, append_images=ima2ges[1:], optimize=False, duration=1, loop=0)
    import os
    for img in framse:
        os.remove(img)
