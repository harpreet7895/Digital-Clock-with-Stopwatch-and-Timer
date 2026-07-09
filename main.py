import tkinter as tk
from tkinter import ttk
from datetime import datetime

root = tk.Tk()

notebook=ttk.Notebook(root)
notebook.pack(fill="both",
              expand=True)

clock_tab =ttk.Frame(notebook)
stopwatch_tab = ttk.Frame(notebook)
timer_tab = ttk.Frame(notebook)

notebook.add(clock_tab, text="🕒 Clock")
notebook.add(stopwatch_tab, text="⏱ Stopwatch")
notebook.add(timer_tab, text="⏲ Timer")

root.title("Digital Clock with Stopwatch and Timer")
root.geometry("600x700")

root.configure(bg="#EAF4FC")
root.resizable(False,False)

title = tk.Label( 
    clock_tab,
    text="Digital Clock",
    font=("Arial", 24,"bold"),
    bg="#EAF4FC",
    fg="#003366"
)

title.pack(pady=20)

time_label = tk.Label(
    clock_tab,
    font=("Arial", 34, "bold"),
    fg="#1E3A8A",
    bg="white",
    padx=20,
    pady=10 
)

time_label.pack()

def update_time():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    time_label.config(text=current_time)
    root.after(1000, update_time)

#---------stopwatch--------
stopwatch_title = tk.Label(
    stopwatch_tab,
    text="Stopwatch",
    font=("Arial", 18)
)

stopwatch_title.pack(pady=10)

stopwatch_label = tk.Label(
    stopwatch_tab,
    text="00:00:00",
    font=("Arial", 25)
)

stopwatch_label.pack()

running = False
seconds = 0

def update_stopwatch():
    global seconds

    if running:
        seconds += 1

        hrs = seconds // 3600
        mins = (seconds % 3600) // 60
        secs = seconds % 60

        stopwatch_label.config(
            text=f"{hrs:02}:{mins:02}:{secs:02}"
        )

    root.after(1000, update_stopwatch)

def start_stopwatch():
    global running
    running = True

def stop_stopwatch():
    global running
    running = False

def reset_stopwatch():
    global running, seconds
    running = False
    seconds = 0
    stopwatch_label.config(text="00:00:00")

def start_timer():
    global timer_seconds, timer_running

    timer_seconds = int(timer_entry.get())
    timer_running = True

    update_timer() 

#buttons
start_btn = tk.Button(
    stopwatch_tab,
    text="▶ Start",
    bg="#28A745",
    fg="white",
    font=("Arial", 12, "bold"),
    width=10,
    command=start_stopwatch,

)
start_btn.pack()

stop_btn = tk.Button(
    stopwatch_tab,
    text="Stop",
     bg="#DC3545",
    fg="white",
    font=("Arial",12,"bold"),
    width=10,
    command=stop_stopwatch,
    
)
stop_btn.pack()

reset_btn = tk.Button(
    stopwatch_tab,
    text="Reset",
     bg="#FFC107",
    fg="white",
     width=10,
    command=reset_stopwatch,
    font=("Arial",12,"bold")
)
reset_btn.pack()

def update_timer():
    global timer_seconds, timer_running

    if timer_running:

        mins = timer_seconds // 60
        secs = timer_seconds % 60

        timer_label.config(text=f"{mins:02}:{secs:02}")

        if timer_seconds > 0:
            timer_seconds -= 1
            root.after(1000, update_timer)
        else:
            timer_running = False
            timer_label.config(text="Time's Up!")

#timer
timer_running = False
timer_seconds = 0

timer_title = tk.Label(
    timer_tab,
    font=("Arial", 18, "bold"),
    text="⏲ Timer",
    bg="#EAF4FC",
    fg="#003366"

)

timer_title.pack(pady=10)

timer_entry = tk.Entry(
    timer_tab ,
    width=10,
    font=("Arial", 16),
    bg="white",
    fg="black"
)

timer_entry.pack()

timer_entry.insert(0, "60")

timer_label = tk.Label(
    timer_tab,
    text="00:00",
    font=("Arial", 30,"bold"),
     bg="#EAF4FC",
    fg="#1E3A8A"
)

timer_label.pack()

start_timer_btn = tk.Button(
    timer_tab,
     text="▶ Start Timer",
    bg="#007BFF",
    fg="white",
    font=("Arial", 12, "bold"),
    command=start_timer
)

start_timer_btn.pack(pady=5)

update_time() 
update_stopwatch()

root.mainloop()
