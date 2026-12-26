from PIL import Image
import os

rawlist=[]
for (root, dirs, file) in os.walk("dataset/"):
    for f in file:
        if '.png' in f:
            rawlist.append("dataset/"+f)

for dir in rawlist:
    img = Image.open(dir)
    img=img.convert("RGB")
    res = img.resize((64, 64))
    res.save(dir)