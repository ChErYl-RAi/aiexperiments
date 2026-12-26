import os
import sys
from PIL import Image
import random
import pygame
from pygame.locals import *

# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
import tkinter as tk
from tkinter import ttk
global prethreshold
global presg
prethreshold=0
presg= False
global proceed
proceed=False

global rb
rb=0


class Application:
    def __init__(self, root):
        self.root = root
        root.title("Deadgirl Evolutionary Image Generator Setup")
        root.geometry("420x280")
        root

        self.savegif_var = tk.IntVar()
        self.savegif_var.set(1)
        self.bias_var = tk.IntVar()
        self.bias_var.set(1)

        self.title = tk.Label(root, text="Deadgirl Evolutionary Image Generator", font=("Helvetica", 10, "bold"))
        self.title.place(x=80, y=20, width=260, height=30)

        self.threshold = tk.Scale(root, from_=1000, to=100000, orient="horizontal")
        self.threshold.place(x=85, y=75, width=250, height=50)

        self.savegif = tk.Checkbutton(root, text="Save gif?", variable=self.savegif_var)
        self.savegif.place(x=170, y=125, width=80, height=30)

        self.savegif = tk.Checkbutton(root, text="Add random bias?", variable=self.bias_var)
        self.savegif.place(x=85, y=160, width=250, height=30)

        self.enter = tk.Button(root, text="enter", command=self.on_enter)
        self.enter.place(x=162, y=230, width=96, height=32)

    def on_enter(self):
        global prethreshold
        global presg
        if self.savegif_var.get()==1:
            presg=True
        prethreshold=int(self.threshold.get())
        global proceed
        global rb
        rb=self.bias_var.get()==1
        proceed=True
        root.quit()
        root.destroy()
        


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()

threshold=prethreshold
sg= presg
rmore=rb
if not proceed:
    sys.exit()

pygame.init()
if sg:
    screen = pygame.display.set_mode((640, 520))
else:
    screen=0
    class Application:
        def __init__(self, root):
            def on_closing():
                print("no")
            self.root = root
            root.title("Main")
            root.geometry("200x120")
            root.overrideredirect(True)
            root.protocol("WM_DELETE_WINDOW", on_closing)
            root.update_idletasks()
            root.geometry(
                f"+{(root.winfo_screenwidth() - 200) // 2}"
                f"+{(root.winfo_screenheight() - 120) // 2}"
            )

            self.label1 = tk.Label(root, text="girls are generating... please wait peacefully", wraplength=200)
            self.label1.place(x=0, y=0, width=200, height=120)
                


    if __name__ == "__main__":
        root = tk.Tk()
        app = Application(root)
        root.update()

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

if rmore:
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
                    scorenew-=abs(randtmp-srcimg[x][y])
                if scorenew>score:
                    randimages[randimgnum+30][x][y]=randtmp
        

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
