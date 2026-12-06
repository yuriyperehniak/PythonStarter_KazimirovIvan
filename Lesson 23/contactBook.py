from tkinter import *

contacts = []

def addcontact():
    username = nameEntry.get()
    usernumber = phoneEntry.get()
    usermail = emailEntry.get()
    temp = {
        "name": username,
        "number": usernumber,
        "email": usermail
    }
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    emailEntry.delete(0, END)
    contacts.append(temp)
    refreshlist()

def refreshlist():
    mainlist.delete(0, END)
    for i in range(len(contacts)):
        mainlist.insert(END, f"{i+1}. {contacts[i]['name']}")

def getselectedindex():
    selection = mainlist.curselection()
    itemindex = int(selection[0])
    return itemindex

def removeitem():
    index = getselectedindex()
    contacts.pop(index)
    refreshlist()

root = Tk()
root.title('Contact Book')
root.geometry("350x600")

mainlist = Listbox(root)
mainlist.pack(fill=X)

delete = Button(root, text="Delete", command=removeitem)
delete.pack(fill=X)

read = Button(root, text="Read")
read.pack(fill=X)

nameLabel = Label(root, text="Name")
nameLabel.pack()
nameEntry = Entry(root)
nameEntry.pack(fill=X)

phoneLabel = Label(root, text="Phone")
phoneLabel.pack()
phoneEntry = Entry(root)
phoneEntry.pack(fill=X)

emailLabel = Label(root, text="E-mail")
emailLabel.pack()
emailEntry = Entry(root)
emailEntry.pack(fill=X)

addToContact = Button(root, text="Add To Contact", command=addcontact)
addToContact.pack(fill=X)

root.mainloop()

