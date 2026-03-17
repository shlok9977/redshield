import tkinter as tk
from tkinter import filedialog, scrolledtext
import os
import threading
from concurrent.futures import ThreadPoolExecutor

from analyzer import analyze_file
from sandbox import run_sample
from report_generator import generate_report


def analyze_single():

    path = filedialog.askopenfilename()

    if not path:
        return

    output.delete(1.0, tk.END)

    ext = os.path.splitext(path)[1].lower()

    output.insert(tk.END,f"Analyzing file: {path}\n\n")

    try:

        if ext in [".exe",".bat",".cmd",".com"]:

            output.insert(tk.END,"Running sandbox analysis...\n\n")

            processes,connections = run_sample(path)

            result={
                "processes":processes,
                "connections":connections
            }

        else:

            result=analyze_file(path)

        for k,v in result.items():

            output.insert(tk.END,f"{k}: {v}\n\n")

        generate_report(result)

    except Exception as e:

        output.insert(tk.END,f"Error: {e}")


# ------------------------------
# FAST MULTITHREADED FOLDER SCAN
# ------------------------------

def scan_folder():

    folder = filedialog.askdirectory()

    if not folder:
        return

    output.delete(1.0, tk.END)

    output.insert(tk.END,f"Scanning folder: {folder}\n\n")

    files=[]

    for root_dir,dirs,filenames in os.walk(folder):

        for f in filenames:

            files.append(os.path.join(root_dir,f))

    total=len(files)

    output.insert(tk.END,f"Total files found: {total}\n\n")

    progress["maximum"]=total
    progress["value"]=0


    def worker(file):

        try:

            result=analyze_file(file)

            risk=result["risk_level"]

            root.after(0,lambda:
                output.insert(tk.END,f"{os.path.basename(file)} → {risk}\n")
            )

        except:

            root.after(0,lambda:
                output.insert(tk.END,f"{os.path.basename(file)} → error\n")
            )

        root.after(0,update_progress)


    def update_progress():

        progress["value"]+=1


    def run_threads():

        with ThreadPoolExecutor(max_workers=8) as executor:

            executor.map(worker,files)


    threading.Thread(target=run_threads).start()


# ------------------------------
# GUI
# ------------------------------

root=tk.Tk()

root.title("SOC Malware Analysis Lab")
root.geometry("1050x720")
root.configure(bg="#0b1220")


title=tk.Label(
    root,
    text="SOC Malware Analysis Lab",
    font=("Consolas",18),
    fg="lime",
    bg="#0b1220"
)

title.pack(pady=10)


btn=tk.Button(
    root,
    text="Analyze File",
    command=analyze_single,
    bg="black",
    fg="lime",
    font=("Consolas",12)
)

btn.pack(pady=5)


btn2=tk.Button(
    root,
    text="Scan Folder",
    command=scan_folder,
    bg="black",
    fg="lime",
    font=("Consolas",12)
)

btn2.pack(pady=5)


from tkinter.ttk import Progressbar

progress=Progressbar(
    root,
    orient="horizontal",
    length=600,
    mode="determinate"
)

progress.pack(pady=10)


output=scrolledtext.ScrolledText(
    root,
    width=125,
    height=40,
    bg="black",
    fg="lime",
    font=("Consolas",10)
)

output.pack(pady=10)


root.mainloop()