import psutil

def monitor_processes():

    processes=[]

    for p in psutil.process_iter(['pid','name']):

        try:
            processes.append(p.info)
        except:
            pass

    return processes