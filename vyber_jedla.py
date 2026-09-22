import tkinter as tk, random

open("vyber_jedla.txt", "w").close()

win = tk.Tk()
win.title("Výber jedla")
canvas = tk.Canvas(width=800, height=600, bg='white')
canvas.pack()
canvas.create_text(450, 50, text="Vyber jedlo", font="Arial 30", fill="magenta")
canvas.create_text(450, 400, text="Kód študenta:", font="Arial 20", fill="black")
choices = []

for i in range(4):
    choices.append(canvas.create_rectangle(i*200, 150, (i+1)*200, 350, fill=["green", "red", "blue", "orange"][i]))

entry = tk.Entry(win, font="Arial 20")
entry.place(x=300, y=450)


def checker(event):
     objects = canvas.find_overlapping(event.x, event.y, event.x+1, event.y+1)
     if entry.get() == "":
       upozornenie = canvas.create_text(450, 500, text="Chýba kód študenta!", font="Arial 20", fill="red")
     else:
               if choices[0] in objects:
                     open("vyber_jedla.txt", "a").write(entry.get()  + " " + "Z" + "\n")
               elif choices[1] in objects:
                     open("vyber_jedla.txt", "a").write(entry.get() + " " + "C" + "\n")
               elif choices[2] in objects:
                     open("vyber_jedla.txt", "a").write(entry.get() + " " + "M" + "\n")
               elif choices[3] in objects:
                     open("vyber_jedla.txt", "a").write(entry.get() + " " + "O" + "\n")

canvas.bind("<Button-1>", checker)

win.mainloop()
