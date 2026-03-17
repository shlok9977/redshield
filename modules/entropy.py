import math

def calculate_entropy(file):

    with open(file,"rb") as f:
        data=f.read()

    entropy=0
    length=len(data)

    for x in range(256):
        p=data.count(bytes([x]))/length
        if p>0:
            entropy-=p*math.log2(p)

    return entropy