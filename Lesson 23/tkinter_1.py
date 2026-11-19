import random
from tkinter import *

root = Tk()
root.title('THIS IS TITLE')
root.geometry("600x660")
#наші поля кнопочки і все таке

newLabel = Label(root, text="London and New York", font=("Arial, 20"))
newLabel.pack()

enterText = Entry(root)
enterText.pack()

def on_click():
    newLabel.config(text=enterText.get())
    enterText.delete(0, END)

btn = Button(root, text="Click ME", command=on_click)
btn.pack()

oracleText = Label(text="", font=("Arial, 32"))
oracleText.pack()
answers = ['Я не знаю','Так','Ні','Не хочу казати',
    'Фу таке питати','Ти і сам знаєш','Авжеж','100%']

def get_answer():
    oracleText.config(text=random.choice(answers))

oracleBtn = Button(root, text="Спитати", command=get_answer)
oracleBtn.pack()

newList = Listbox(root, width=70)
newList.pack()
db = []

newItem = Entry(root)
newItem.pack()

def add_to_list():
    db.append(newItem.get())
    newItem.delete(0, END)
    newList.delete(0, END)
    for i in range(len(db)):
        newList.insert(END, f"{i+1}. {db[i]}")

def clear_list():
    newList.delete(0, END)
    db.clear()

addBtn = Button(root, text="Додати", command=add_to_list)
addBtn.pack()
clearBtn = Button(root, text="Очистити", command=clear_list)
clearBtn.pack()

root.mainloop()