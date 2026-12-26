import vocab
import random
import math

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

