from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("Calculator")
root.geometry("400x400")
root.configure(bg="light green")
Label1=Label(root,text="Welcome to Denomination calculator",bg="light green",font=("Arial",25))
Label1.place(relx=0.2,rely=0.4,anchor=CENTER)

def msg():
    mb=messagebox.showinfo("Alert","Click on Ok")
    if mb=="ok":
     topwin()

b1=Button(root,text="Click to start",command=msg)
b1.place(relx=0.3,rely=0.5,anchor=CENTER)

def topwin():
   top=Toplevel()
   top.geometry("500x500")
   top.configure(bg="lightgreen")
   Label2=Label(top,text="Enter the amount",bg="lightgreen",font=("Arial",25))
   e1=Entry(top)
   Label3=Label(top,text="Number of notes are",bg="lightgreen")
   l1=Label(top,text="2000",bg="lightgreen")
   l2=Label(top,text="500",bg="lightgreen")
   t1=Entry(top)
   t2=Entry(top)

   def cal():
      global amount
      amount=int(e1.get())
      note2000=amount//2000
      amount=amount%2000
      note500=amount//500
      amount=amount%200
      t1.delete(0,END)
      t2.delete(0,END)
      t1.insert(END,str(note2000))
      t2.insert(END,str(note500))
   btn=Button(top,text="Calculate",command=cal)
   Label2.pack()
   e1.pack()
   btn.pack()
   Label3.pack()
   l1.pack()
   t1.pack()
   l2.pack()
   top.mainloop()
root.mainloop()
   
   