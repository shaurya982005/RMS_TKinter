from tkinter import*
from tkinter import ttk,messagebox
from PIL import Image,ImageTk #pip install pillow
import sqlite3
import os
class Login_window:
    def __init__(self,root):
        self.root=root
        self.root.title("Login Window")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        #===Bg Image=====#

        self.bg=ImageTk.PhotoImage(file="images/b2.jpg")
        bg=Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        #====Left_image===#
        self.left=ImageTk.PhotoImage(file="images/side.png")
        left=Label(self.root,image=self.left).place(x=80,y=100,width=400,height=500)

        #====Login_window Frame===#

        frame1=Frame(self.root,bg="white")
        frame1.place(x=480,y=100,width=700,height=500)

        title=Label(frame1,text="LOGIN HERE",font=("times new roman",30,"bold"),bg="white",fg="#B77368").place(x=50,y=60)
        
        #Labels

        email=Label(frame1,text="EMAIL",font=("times new roman",20,"bold"),bg="white",fg="gray").place(x=50,y=150)
        self.txt_email=Entry(frame1,font=("times new roman",18),bg="lightgray")
        self.txt_email.place(x=50,y=190,width=350,height=35)


        password=Label(frame1,text="PASSWORD",font=("times new roman",20,"bold"),bg="white",fg="gray").place(x=50,y=250)
        self.txt_password=Entry(frame1,font=("times new roman",18),bg="lightgray")
        self.txt_password.place(x=50,y=290,width=350,height=35)


        btn_reg = Button(self.root, text="Register new Account?",font=("times new roman",12) ,bd=0, cursor="hand2",bg="white",fg="#B77368",command=self.register_window).place(x=525, y=435, width=150, height=38)


        #------Terms--------

        btn_login = Button(self.root, text="LOGIN",font=("times new roman",15) ,bd=0, cursor="hand2",bg="#B77368",fg="white",command=self.login).place(x=530, y=500, width=250, height=38)


    def register_window(self):
        self.root.destroy()
        import register
        


    def login(self): 
        if self.txt_email.get()=="" or self.txt_password.get()=="":
            messagebox.showerror("Error","All Fields Are Required",parent=self.root)       
        else:
            try:
                con=sqlite3.connect(database="rms.db")
                cur=con.cursor()
                cur.execute("SELECT * FROM employee WHERE email = ? and password= ?",(self.txt_email.get(),self.txt_password.get()))
                row=cur.fetchone()
                #print(row)
                if row == None:
                    messagebox.showerror("Error","Invalid Username & Password",parent=self.root)
                    
                else:
                    messagebox.showinfo("Success",f"Welcome:{self.txt_email.get()}",parent=self.root)
                    self.root.destroy()
                    #import dashboard
                    os.system("python dashboard.py")
                con.close()    
            except Exception as es:
                messagebox.showerror("Error",f"Error due to:{str(es)}",parent=self.root)

            
root=Tk()
obj=Login_window(root)
root.mainloop()    