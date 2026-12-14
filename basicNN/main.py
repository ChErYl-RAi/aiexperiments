# BOUBA OR KIKI
# A STUPID ANN
# BY CHERYL DARCY LAKES

for i in range(500):
    print("")
import random
import math
import sys
import matplotlib.pyplot as plt
import pandas as pd


def sigmoid(x):   # i feel so sigma :sungle:
    return 1 / (1 + math.exp(-x))

vowels=["i","e","a","o","u"]
v_frontness=[1,1,0.5,0,0]
v_openness=[0,0.5,1,0.5,0]
consonants=["q","w","r","t","y","p","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]
c_frontal =[ 0 , 1,  0.5,0.5,0 , 1 , 0.5,0.5,1 , 0 , 0 , 0 , 0 , 0.5,0.5,0 , 0 , 1 , 1 , 0.5,1 ]   # how front a consonant is. for this purpose anything glottal is velar
c_voiced = [ 0 , 1 , 1 , 0 , 1 , 0 , 0 , 1 , 0 , 1 , 0 , 1 , 0 , 1 , 1 , 0 , 0 , 1 , 1 , 1 , 1 ]   # if consonant is voiced
c_type  =  [ 1 , 0 , 0 , 1 , 0 , 1 ,0.5, 1 ,0.5, 1 ,0.5,0.5, 1 , 0 ,0.5, 1 , 1 ,0.5, 1 , 0 , 0 ]   # 1 = plosive   .5 = fricatives/affricates   0 = approximant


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

responses=["bouba","ambiguous","kiki"]
pertime=[neuronweights.copy()]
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
    
    neuronlux[8]=v_frontness[input4]*0.8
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
    print("bouba or kiki?\n0 bouba\n1 kiki")
    try:
        should = int(input(" >"))
    except KeyboardInterrupt:
        sys.exit()
    except:
        should=0
    while should==-1:
        bingus=pd.DataFrame(pertime)
        bingus.to_csv("neuronsovertime.csv")
        for i in range(len(neuronweights)):
            plt.plot([time[i] for time in pertime], label=f"neuron nº {i}")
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
            
    if machine<0.5:
        print(">>>      machine answer: BOUBA (", machine,")")
    else:
        print(">>>      machine answer: KIKI (", machine,")")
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