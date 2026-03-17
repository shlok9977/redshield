import hashlib

def calculate_hash(file,algo="sha256"):

    h=hashlib.new(algo)

    with open(file,"rb") as f:

        while chunk:=f.read(4096):
            h.update(chunk)

    return h.hexdigest()