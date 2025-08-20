import tkinter as tk
import configs as c
from datetime import datetime

def update_time():
    current_time = datetime.now().strftime('%H:%M:%S')
    time_label.config(text=current_time)

    root.after(1000, update_time)

root = tk.Tk()

root.title(c.PROGRAM_NAME)
root.geometry(c.SCREEN_PX)

time_label = tk.Label(root, font=c.CLOCK_STYLE, fg=c.FG)
time_label.pack(pady=c.CLOCK_PADDING)

update_time()

root.mainloop()
