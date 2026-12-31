import vocab
import random
import math
from tkinter import *

w=vocab.w
print("Vocab loaded")

def getcoords(i):
    return i["coords"]

def sigmoid(x):   # i feel so sigma :sungle:  # yes i stole this from the other ANN lol
    return 1 / (1 + math.exp(-x))

neuronslayer1=[]
for i in range(8):
    neuronslayer1.append(random.random())

hiddenlayer=[]
hiddenlayerweights=[]
for i in range(12):
    ws=[]
    for j in neuronslayer1:
        ws.append(random.random())
    hiddenlayer.append(ws)
    hiddenlayerweights.append(random.random())

print(w,"\n\n\n",neuronslayer1,"\n\n\n",hiddenlayer,"\n\n\n",hiddenlayerweights,file=open("w.txt","w"))

for i in range(100):
    word1=random.choice(w)
    while word1["is_adj"]:
        word1=random.choice(w)
    word2=random.choice(w)
    sentence=""
    if word2["is_adj"]:
        print("a",word1["word"],"is",word2["word"])
        sentence="a "+word1["word"]+" is "+ word2["word"]
    else:
        print("a",word1["word"],"is a",word2["word"])
        sentence="a "+word1["word"]+" is a "+ word2["word"]
    root=Tk("true or false?")
    
    a = Label(root, text="is the following sentence true or false?")
    a.pack()
    a = Label(root, text=sentence)
    a.pack()
    b=Button(root, text="True")
    b.pack()
    c=Button(root, text="Nuance")
    c.pack()
    d=Button(root, text="False")
    d.pack()
    root.mainloop()