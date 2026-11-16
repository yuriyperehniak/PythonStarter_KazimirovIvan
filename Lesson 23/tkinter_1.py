from tkinter import *

root = Tk()
root.title('THIS IS TITLE')
root.geometry("300x360")
#наші поля кнопочки і все таке

newLabel = Label(root, text="London and New York")
newLabel.pack()

enterText = Entry(root)
enterText.pack()

btn = Button(root, text="Click ME")
btn.pack()

root.mainloop()