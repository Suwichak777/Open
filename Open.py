import tkinter as tk
import webbrowser

def open1():
    webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

def open2():
    webbrowser.open("https://www.youtube.com/watch?v=As9XMZoelDA")

def open3():
    webbrowser.open("https://www.youtube.com/watch?v=_P5vR9pz5Hc")

def open4():
    webbrowser.open("https://www.youtube.com/watch?v=mTPZAflsxDI")

def open5():
    webbrowser.open("https://www.youtube.com/watch?v=qthxa7m_B4E")

def open6():
    webbrowser.open("https://www.youtube.com/watch?v=IxX_QHay02M&list=RDIxX_QHay02M&start_radio=1")

root = tk.Tk()
root.title("Open")
root.geometry("500x350")

OneOpen = tk.Label(root, text="Choose one to open", font=("Arial", 35, "bold"), relief="ridge", bd=10)
OneOpen.pack(pady=10)

frame1 = tk.Frame(root)
frame1.pack(pady=20)
frame2 = tk.Frame(root)
frame2.pack(pady=20)

but1 = tk.Button(frame1, text="Open 1", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open1)
but2 = tk.Button(frame1, text="Open 2", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open2)
but3 = tk.Button(frame1, text="Open 3", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open3)
but1.pack(side=tk.LEFT, padx=20)
but2.pack(side=tk.LEFT, padx=20)
but3.pack(side=tk.LEFT, padx=20)
but4 = tk.Button(frame2, text="Open 4", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open4)
but5 = tk.Button(frame2, text="Open 5", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open5)
but6 = tk.Button(frame2, text="Open 6", font=("Arial", 15), relief="raised", bd=3, cursor="hand2", command=open6)
but4.pack(side=tk.LEFT, padx=20)
but5.pack(side=tk.LEFT, padx=20)
but6.pack(side=tk.LEFT, padx=20)

root.mainloop()