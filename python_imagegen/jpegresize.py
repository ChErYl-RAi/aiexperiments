from PIL import Image, ImageEnhance
import os

rawlist=[]
for (root, dirs, file) in os.walk("dataset/"):
    for f in file:
        if '.jpg' in f:
            rawlist.append("dataset/"+f)

for dir in rawlist:
    img = Image.open(dir)
    res = img.resize((64, 64))
    res.save(dir+".png")
    