import pefile

def analyze_pe(file):

    try:

        pe=pefile.PE(file)

        imports=[]

        for entry in pe.DIRECTORY_ENTRY_IMPORT:

            for imp in entry.imports:

                if imp.name:
                    imports.append(imp.name.decode())

        return imports[:20]

    except:
        return None