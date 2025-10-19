import tkinter as tk

window = tk.Tk()
window.title("Python Tkinter App")
window.geometry("300x200")

label = tk.Label(window, text="Привет из Docker-контейнера!", font=("Arial", 14))
label.pack(pady=50) 

window.mainloop()