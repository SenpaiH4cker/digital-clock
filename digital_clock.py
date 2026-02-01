import tkinter as tk , time
root = tk.Tk()
label = tk.Label(root, font=("Arial", 50))
label.pack()
def update():
    label.config(text=time.strftime("%H:%M:%S"))
    root.after(1000, update)
update()
root.mainloop()