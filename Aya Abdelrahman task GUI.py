from tkinter import*
from tkinter import ttk
from tkinter import messagebox
root=Tk()
root.geometry("500x400")
root.configure(bg="#FFFFFF")
#Title
root.title("LOGIN")
title=Label(root,text="LOGIN",fg="#0C0404",bg="#FFFFFF",font="calibre 15 bold")
title.grid(column=0,row=0,pady=5,columnspan=4)
#Email and password
Email=Label(root, text="Email :",bg="#0C0404",fg="#FFFFFF",font="calibre 10")
Email.grid(column=0,row=1,padx=5,sticky="w")
Email=Entry(root, width=20)
Email.grid(column=1,row=1)
Password=Label(root,text="Password :",bg="#0C0404",fg="#FFFFFF",font="calibre 10")
Password.grid(column=0,row=2,padx=10)
Password=Entry(root, width=20)
Password.grid(column=1, row=2,pady=5)
#Button Login
mybutton=Button(root,text="Login",bg="#ff3333",fg='#FFFFFF',font="calibre 10")
mybutton.grid(row=3,column=1,columnspan=2,pady=30)

root.mainloop()