for i in range(50):
    print("")
print("     blunt OR sharp    ")
print("    A STUPID* ANN    ")
print("BY CHERYL DARCY LAKES")
print("                               *as in, insignificant. i am not trying to insult the machine's intellect")
print("---------------------")
print("instructions:")
print(" - you will be shown random 4 letter CVCV words")
print(" - you will respond whether it is sharp (in which case, you will respond 0)")
print("   or blunt (in which case you will respond 1)")
print(" - if you are indecise, respond 2, which will be replaced with 0.5")
print(" - to export all your data, or see how all the neurons have evolved, answer -1")
print("  --- help me train this! send your data.json to cheryl (at) deadgirl (dot) moe ---")
print("")
input("press ENTER to start")

filedata={}
for i in range(50):
    print("")
import random
import math
import sys
import matplotlib.pyplot as plt
import json
from pathlib import Path
a = Path("data.json")
if a.exists():
    filedata=json.load(open("data.json","r"))

def sigmoid(x):   # i feel so sigma :sungle:
    return 1 / (1 + math.exp(-x))

vowels=["i","e","a","o","u"]
v_frontness=[1,1,0.5,0,0]
v_openness=[0,0.5,1,0.5,0]
consonants=["q","w","r","t","y","p","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]
c_frontal =[ 0 , 1,  0.5,0.5,0 , 1 , 0.5,0.5,1 , 0 , 0 , 0 , 0 , 0.5,0.5,0 , 0 , 1 , 1 , 0.5,1 ]   # how front a consonant is. for this purpose anything glottal is velar
c_voiced = [ 0 , 1 , 1 , 0 , 1 , 0 , 0 , 1 , 0 , 1 , 0 , 1 , 0 , 1 , 1 , 0 , 0 , 1 , 1 , 1 , 1 ]   # if consonant is voiced
c_type  =  [ 1 , 0 , 0 , 1 , 0 , 1 ,0.2, 1 ,0.2, 1 ,0.2,0.2, 1 , 0 ,0.2, 1 , 1 ,0.2, 1 , 0 , 0 ]   # 1 = plosive   .2 = fricatives/affricates   0 = approximant


neuronweights=[
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5),
    random.uniform(-0.5, 0.5)
]
bias = random.uniform(-1, 1)
#print(neuronweights)
neuronlux=[
    0.5,
    0.5,
    0.5,
    0.5,
    0.5,
    0.5,
    0.5,
    0.5,
    0.5,
    0.5
]
learning_rate = 0.4

neuronnames=[
    "1st letter frontalness",
    "1st letter voicedness",
    "1st letter type",
    "2nd letter frontalness",
    "2nd letter openness",
    "3rd letter frontalness",
    "3rd letter voicedness",
    "3rd letter type",
    "4th letter frontalness",
    "4th letter openness",
]
if a.exists():
    neuronweights=filedata["neurons"]
    bias=filedata["bias_data_meow"]

responses={}
pertime=[neuronweights.copy()]
if a.exists():
    pertime=filedata["neuron_history"]
    for dat in filedata.keys():
        if len(dat)<=5:
            responses[dat]=filedata[dat]
while True:
    input1=random.randrange(len(consonants))
    input2=random.randrange(len(vowels))
    input3=random.randrange(len(consonants))
    input4=random.randrange(len(vowels))
    neuronlux[0]=c_frontal[input1]
    neuronlux[1]=c_voiced[input1]
    neuronlux[2]=c_type[input1]
    
    neuronlux[3]=v_frontness[input2]*0.8+(1-c_frontal[input1])*0.2
    neuronlux[4]=v_openness[input2]*0.8+c_type[input1]*0.2

    neuronlux[5]=c_frontal[input3]
    neuronlux[6]=c_voiced[input3]
    neuronlux[7]=c_type[input3]
    
    neuronlux[8]=v_frontness[input4]*0.8+(1-c_frontal[input3])*0.2
    neuronlux[9]=v_openness[input4]*0.8+c_type[input3]*0.2
    #print(neuronlux)
    machine = bias
    macharray = []
    for weight in range(len(neuronweights)):
        machine += neuronweights[weight] * neuronlux[weight]
        macharray.append(neuronweights[weight] * neuronlux[weight])
    machine = sigmoid(machine)
    #print(macharray)
    test_maker=consonants[input1]+vowels[input2]+consonants[input3]+vowels[input4]
    print(">>>>     ",test_maker.upper())
    print("blunt or sharp?\n0 blunt\n1 sharp")
    if test_maker in responses.keys():
        should=responses[test_maker]
        print("AUTORESPONSE: ", responses[test_maker])
    else:
        try:
            should = int(input(" >"))
        except KeyboardInterrupt:
            sys.exit()
        except:
            should=0
        while should==-1:
            print(responses)
            bingus=responses.copy()
            bingus["neurons"]=neuronweights.copy()
            bingus["neuron_history"]=pertime.copy()
            bingus["bias_data_meow"]=bias
            json.dump(bingus, open("data.json","w"),separators=(",\n",":"))
            for i in range(len(neuronweights)):
                plt.plot([time[i] for time in pertime], label=neuronnames[i])
            plt.legend()
            plt.xlabel("Iterations")
            plt.ylabel("Weight")
            plt.title("Neuron weights over time")
            plt.show()
            try:
                should = int(input(" >"))
            except KeyboardInterrupt:
                sys.exit()
            except:
                should=0
        if should==2:should=0.5
        should=min(should,1)
        should=max(should,0)
    responses[test_maker]=should
    if machine<0.55 and machine > 0.45:
        print(">>>      machine answer: ???? (", machine,")")
    elif machine<0.5:
        print(">>>      machine answer: blunt (", machine,")")
    else:
        print(">>>      machine answer: sharp (", machine,")")
    errmargin = should - machine
    delta = errmargin * machine * (1 - machine)
    print("error margin = ", errmargin)
    for weight in range(len(neuronweights)):
        neuronweights[weight] += (
            learning_rate * delta * neuronlux[weight]
        )
    bias += learning_rate * delta
    #normalize()
    pertime.append(neuronweights.copy())