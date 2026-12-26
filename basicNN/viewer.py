# made by copying shit from the other thingy :yay:

import tkinter as tk
from tkinter import ttk
import sys
import json
import random
import math
from pathlib import Path
from tkinter import messagebox
a = Path("data.json")
if a.exists():
    filedata=json.load(open("data.json","r"))
else:
    messagebox.showerror("Critical Error!","Critical Error!\nThere is no \"file.json\" in the current working directory! please create one using main.py, download one, or make sure you're in the correct working directory.",icon="error")
    sys.exit()


def sigmoid(x):   # i feel so sigma :sungle:
    return 1 / (1 + math.exp(-x))

bias = filedata["bias_data_meow"]

neuronweights=filedata["neurons"].copy()

vowels=["i","e","a","o","u"]
v_frontness=[1,1,0.5,0,0]
v_openness=[0,0.5,1,0.5,0]
consonants=["q","w","r","t","y","p","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]
c_frontal =[ 0 , 1,  0.5,0.5,0 , 1 , 0.5,0.5,1 , 0 , 0 , 0 , 0 , 0.5,0.5,0 , 0 , 1 , 1 , 0.5,1 ]   # how front a consonant is. for this purpose anything glottal is velar
c_voiced = [ 0 , 1 , 1 , 0 , 1 , 0 , 0 , 1 , 0 , 1 , 0 , 1 , 0 , 1 , 1 , 0 , 0 , 1 , 1 , 1 , 1 ]   # if consonant is voiced
c_type  =  [ 1 , 0 , 0 , 1 , 0 , 1 ,0.2, 1 ,0.2, 1 ,0.2,0.2, 1 , 0 ,0.2, 1 , 1 ,0.2, 1 , 0 , 0 ]   # 1 = plosive   .2 = fricatives/affricates   0 = approximant

curr_word="mewo"

def random_word():
    input1=random.randrange(len(consonants))
    input2=random.randrange(len(vowels))
    input3=random.randrange(len(consonants))
    input4=random.randrange(len(vowels))
    return consonants[input1]+vowels[input2]+consonants[input3]+vowels[input4]

curr_word=random_word()

def random_word_arr():
    input1=random.randrange(len(consonants))
    input2=random.randrange(len(vowels))
    input3=random.randrange(len(consonants))
    input4=random.randrange(len(vowels))
    return (input1,input2,input3,input4)

def word_to_array(word):
    input1=consonants.index(word[0])
    input2=vowels.index(word[1])
    input3=consonants.index(word[2])
    input4=vowels.index(word[3])
    return (input1,input2,input3,input4)

cw_as_array=word_to_array(curr_word)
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

def loadneurons(bip):
    input1=bip[0]
    input2=bip[1]
    input3=bip[2]
    input4=bip[3]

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


def calculate():
    machine = bias
    for weight in range(len(neuronweights)):
        machine += neuronweights[weight] * neuronlux[weight]
    machine = sigmoid(machine)
    return machine


# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually

class Application:
    def __init__(self, root):
        self.root = root
        root.title("neural net demonstration")
        root.geometry("520x315")

        self.label1 = tk.Label(root, text=curr_word, font=("Helvetica", 35))
        self.label1.place(x=0, y=0, width=520, height=70)

        self.random = tk.Button(root, text="random", command=self.on_random)
        self.random.place(x=10, y=85, width=90, height=30)

        self.submit = tk.Button(root, text="submit", command=self.on_submit)
        self.submit.place(x=420, y=85, width=90, height=30)

        self.entry1 = tk.Entry(root, font=("Helvetica", 10))
        self.entry1.place(x=110, y=85, width=300, height=30)

        self.calculate = tk.Button(root, text="calculate", command=self.on_calculate)
        self.calculate.place(x=220, y=150, width=80, height=30)

        self.result = tk.Label(root, text="result")
        self.result.place(x=0, y=220, width=520, height=30)

        self.result_2 = tk.Label(root, text="result_2", font=("Helvetica", 7))
        self.result_2.place(x=0, y=250, width=520, height=30)

    def on_random(self):
        global curr_word
        curr_word=random_word()
        global cw_as_array
        cw_as_array=word_to_array(curr_word)
        self.label1.config(text=curr_word)
        pass

    def on_submit(self):
        global consonants
        global vowels
        global curr_word
        global cw_as_array
        message=self.entry1.get()
        if len(message)==4:
            if message[0] in consonants and message[2] in consonants and message[1] in vowels and  message[3] in vowels:
                curr_word=message
                cw_as_array=word_to_array(message)
            else:
                messagebox.showerror("Oops!","Words must be CVCV.",icon="warning")
        else:
            messagebox.showerror("Oops!","Words must be 4 letters long.",icon="warning")
        self.label1.config(text=curr_word)
        
        pass

    def on_calculate(self):
        global neuronlux
        global neuronweights
        global bias
        global cw_as_array
        loadneurons(cw_as_array)
        finale=calculate()
        if finale<0.55 and finale>0.45:
            self.result.config(text="The machine is unsure")
            if finale<0.5:
                self.result_2.config(text="slightly blunt leaning: " +str(finale))
            else:
                self.result_2.config(text="slightly sharp leaning: " +str(finale) )
        elif finale<0.5:
            self.result.config(text="This word is BLUNT")
            self.result_2.config(text=str(math.floor((1-finale*2)*100))+"% sure")
        else:
            self.result.config(text="This word is SHARP")
            self.result_2.config(text=str(math.floor((finale*2-1)*100))+"% sure")
        pass


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
