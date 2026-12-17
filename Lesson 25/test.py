from tkinter import *

root = Tk()
root.title('Text')
root.geometry("200x200")

def settext():
    text = inputbox.get()
    tetxbox.config(text=text)
    inputbox.delete(0, END)

tetxbox = Label(root, text="Enter your text below")
tetxbox.pack()
inputbox = Entry(root)
inputbox.pack()
button = Button(root, text="Set text", command=settext)
button.pack()

root.mainloop()