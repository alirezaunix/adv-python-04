from tkinter import *
from tkinter import messagebox

def showSecond():
    if not e1.get().replace(" ","").isalpha():
        messagebox.showerror("showerror", f"Not Valid Entry: {e1.get()}")
    elif not e2.get().isdigit():
        messagebox.showerror("showerror", f"Not Valid Entry: {e2.get()}")
    elif v.get()=="Select A Time":
        messagebox.showerror("showerror", f"Select Valid Time: {v.get()}")
    else:
        Wb1=10
        Wb2=10
        window2=Tk()
        window2.geometry("400x150")

        Label(window2,text="Fullname",width=Wb1).grid(row=0,column=0)
        Label(window2,text="Numbers",width=Wb1).grid(row=1,column=0)
        Label(window2,text="Phone Number",width=Wb1).grid(row=2,column=0)
        Label(window2,text="Time",width=Wb1).grid(row=3,column=0)
        Label(window2,text="Total Price",width=Wb1).grid(row=4,column=0)

        Label(window2,text=e1.get(),width=Wb1).grid(row=0,column=1)
        Label(window2,text=s1.get(),width=Wb1).grid(row=1,column=1)
        Label(window2,text=e2.get(),width=Wb1).grid(row=2,column=1)
        Label(window2,text=v.get(),width=Wb1).grid(row=3,column=1)
        text1=str(int(s1.get())*10)
        Label(window2,text=text1,width=Wb1).grid(row=4,column=1)
        
        Button(window2,text="Print",command=window2.destroy).grid(row=0,column=2,rowspan=2,sticky=W+E+N+S)

        Button(window2,text="Exit",command=window2.destroy).grid(row=3,column=2,rowspan=2,sticky=W+E+N+S)

    
    
mainwindow=Tk()
mainwindow.geometry("500x150")
W1=15
W2=30
W3=10

Label(mainwindow,text="Fullname",width=W1).grid(row=0,column=0)
e1=Entry(mainwindow,width=W2)
e1.grid(row=0,column=1,sticky=W+E)
Label(mainwindow,text="Numbers",width=W1).grid(row=1,column=0)
s1=Spinbox(mainwindow,width=W2)
s1.grid(row=1,column=1,sticky=W+E)
Label(mainwindow,text="Phone Number",width=W1).grid(row=2,column=0)
e2=Entry(mainwindow,width=W2)
e2.grid(row=2,column=1,sticky=W+E)
Label(mainwindow,text="Time",width=W1).grid(row=3,column=0)

times=["4","6","8","10"]
v=StringVar(value="Select A Time")
o1=OptionMenu(mainwindow,v,*times)
o1.grid(row=3,column=1,sticky=W+E)

Button(mainwindow,text="Buy",command=showSecond).grid(row=0,column=2,rowspan=2,sticky=W+E+N+S)
Button(mainwindow,text="Exit",command=mainwindow.destroy).grid(row=2,column=2,rowspan=2,sticky=W+E+N+S)




mainloop()