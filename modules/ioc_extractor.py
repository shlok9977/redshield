import re

def extract_iocs(strings):

    urls=[]
    ips=[]

    url_pattern=r"https?://[^\s]+"
    ip_pattern=r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"

    for s in strings:

        urls+=re.findall(url_pattern,s)
        ips+=re.findall(ip_pattern,s)

    return{"urls":list(set(urls)),"ips":list(set(ips))}