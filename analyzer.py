import os

from modules.hashing import calculate_hash
from modules.entropy import calculate_entropy
from modules.strings_extractor import extract_strings
from modules.ioc_extractor import extract_iocs
from modules.yara_scanner import scan_with_yara
from modules.pe_analyzer import analyze_pe
from virustotal import check_virustotal


def analyze_file(file_path):

    ext=os.path.splitext(file_path)[1].lower()

    sha256=calculate_hash(file_path)
    md5=calculate_hash(file_path,"md5")

    entropy=calculate_entropy(file_path)

    strings=extract_strings(file_path)

    iocs=extract_iocs(strings)

    yara_hits=scan_with_yara(file_path)

    vt=check_virustotal(sha256)

    pe_data=None

    if ext==".exe":
        pe_data=analyze_pe(file_path)

    threat_score=0

    if entropy>7.5:
        threat_score+=3

    if yara_hits:
        threat_score+=4

    if iocs["urls"] or iocs["ips"]:
        threat_score+=2

    if threat_score>=7:
        risk="HIGH RISK"
    elif threat_score>=4:
        risk="SUSPICIOUS"
    else:
        risk="LOW RISK"

    return{
        "file_type":ext,
        "sha256":sha256,
        "md5":md5,
        "entropy":entropy,
        "iocs":iocs,
        "yara_hits":yara_hits,
        "virustotal":vt,
        "pe_analysis":pe_data,
        "threat_score":threat_score,
        "risk_level":risk
    }