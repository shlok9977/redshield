import yara

def scan_with_yara(file):

    try:

        rules=yara.compile(filepath="rules/malware_rules.yar")

        matches=rules.match(file)

        return [str(m) for m in matches]

    except:

        return []