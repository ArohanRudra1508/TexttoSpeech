from tkinter import *
from gtts import gTTS

import os

root = Tk()
root.title("Text to Speech Converter")
root.geometry("500x500+300+200")

frame = Frame(root, height = 150, bg = "green")
frame.pack(fill = X)
lab = Label(frame, text = "Text to Speech", bg = "yellow")
lab.place(x = 200, y = 50)
frame2 = Frame(root, height = 700, bg = "red")
frame2.pack(fill = X)
inp = Entry(frame2, width = 50, font = 20)
inp.pack()
def play():
    language = "en"
    myobject = gTTS(text = inp.get(), lang = language, slow = False)
    myobject.save("en.wav")
    os.system("en.wave")
but = Button(frame2, width = 30, font = 20, command = play)
but.pack()

root.mainloop()