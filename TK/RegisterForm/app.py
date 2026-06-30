from tkinter import *
from tkinter import ttk
FILE="data.csv"

def showTable():
    columns = ("Firstname", "Lastname", "Gender","Phone","Address","Age")
    tree = ttk.Treeview(root, columns=columns, show="headings")
    
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100)

    file2=open(FILE,"tr")
    tempdata=file2.read().splitlines()
    data=[]
    for item in tempdata:
        list1=item.split(",")
        data.append(list1)
    

    for item in data:
        tree.insert('', 'end', values=item)
    
    return tree



def f1():
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    t1.delete(1.0,END)
    s1.delete(0,END)
    
def toFile():
    fname=e1.get()
    lname=e2.get()
    gender=v.get()
    phone=e3.get()
    address=t1.get(1.0,"end-1c")
    age=s1.get()
    file1=open(FILE,"ta")
    file1.write(f"{fname},{lname},{gender},{phone},{address},{age}\n")
    file1.close()
    f1()
    tree.insert('', 'end', values=(fname, lname, gender, phone, address, age))

    

root = Tk()
root.title("Register Form")
root.iconbitmap('icon.ico')


l1=Label(root,text="Firstname",width=15)
l1.grid(row=0,column=0,sticky=W,pady=2)

l2=Label(root,text="Lastname",width=15)
l2.grid(row=1,column=0,sticky=W,pady=2)

e1=Entry(root,width=15)
e1.grid(row=0,column=1,sticky=W+E,pady=2)

e2=Entry(root,width=15)
e2.grid(row=1,column=1,sticky=W+E,pady=2)

l3=Label(root,text="Gender")
l3.grid(row=2,column=0,pady=2)


v=StringVar()
r1 = Radiobutton(root, text="Male", variable=v, value=0)
r1.grid(row=2,column=1,sticky="W",pady=2)
r2 = Radiobutton(root, text="Female", variable=v, value=1)
r2.grid(row=2,column=1,sticky="E",pady=2)

l5=Label(root,text="Address")
l5.grid(row=3,column=0,pady=2)

t1=Text(root,height=2,width=15)
t1.grid(row=3,column=1,sticky=E+W,pady=2)

l4=Label(root,text="Age")
l4.grid(row=4,column=0,pady=2)

s1=Spinbox(root)
s1.grid(row=4,column=1,pady=2)

l6=Label(root,text="Phone")
l6.grid(row=5,column=0,pady=2)

e3=Entry(root,width=15)
e3.grid(row=5,column=1,sticky=W+E,pady=2)



b3=Button(root,text="Browse Photo")
b3.grid(row=0,column=2,rowspan=2,sticky=W+E+N+S,padx=5,pady=2)



b1=Button(text="Insert",width=10,command=toFile)
b1.grid(row=6,column=0,pady=2)

b2=Button(text="Clear",width=10,command=f1)
b2.grid(row=6,column=1,pady=2)

b3=Button(text="Exit",width=10,command=root.destroy)
b3.grid(row=6,column=2,pady=2)

tree=showTable()
tree.grid(row=7,columnspan=3)

mainloop()