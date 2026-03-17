import subprocess
import time

from modules.process_monitor import monitor_processes
from modules.network_monitor import monitor_connections


def run_sample(file):

    before_p=monitor_processes()
    before_c=monitor_connections()

    subprocess.Popen(file,shell=True)

    time.sleep(10)

    after_p=monitor_processes()
    after_c=monitor_connections()

    new_p=[p for p in after_p if p not in before_p]
    new_c=[c for c in after_c if c not in before_c]

    return new_p,new_c