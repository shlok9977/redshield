import re

def extract_strings(file):

    with open(file,"rb") as f:
        data=f.read()

    strings=re.findall(rb"[ -~]{4,}",data)

    return [s.decode(errors="ignore") for s in strings[:100]]