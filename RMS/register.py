from tkinter import*
from tkinter import ttk,messagebox
from PIL import Image,ImageTk #pip install pillow
#import pymysql
import sqlite3 
import os
import re
class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Registration Window")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        #===Bg Image=====#

        self.bg=ImageTk.PhotoImage(file="images/b2.jpg")
        bg=Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        #====Left_image===#
        self.left=ImageTk.PhotoImage(file="images/side.png")
        left=Label(self.root,image=self.left).place(x=80,y=100,width=400,height=500)

        #====Register Frame===#

        frame1=Frame(self.root,bg="white")
        frame1.place(x=480,y=100,width=700,height=500)

        title=Label(frame1,text="REGISTER HERE",font=("times new roman",20,"bold"),bg="white",fg="#B26600").place(x=50,y=30)
        
        #self.var_fname=StringVar()


        f_name=Label(frame1,text="First Name",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=50,y=100)
        self.txt_fname=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_fname.place(x=50,y=130,width=250)

        l_name=Label(frame1,text="Last Name",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=370,y=100)
        self.txt_lname=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_lname.place(x=370,y=130,width=250)

        contact=Label(frame1,text="Contact No.",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=50,y=170)
        self.txt_contact=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_contact.place(x=50,y=200,width=250)

        email=Label(frame1,text="Email",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=370,y=170)
        self.txt_email=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_email.place(x=370,y=200,width=250)

        self.txt_question=Label(frame1,text="Security Question",font=("times new roman",15,"bold"),bg="white",fg="gray")
        self.txt_question.place(x=50,y=240)
        self.cmb = ttk.Combobox(frame1, textvariable=self.txt_question,values=("Select","Your Best Friend Name","Your Birth Place","Your Pet Name"),
                    font=("times new roman", 15),state='readonly',justify=CENTER)
        self.cmb.place(x=50, y=270, width=250)
        self.cmb.current(0)

        answer=Label(frame1,text="Answer",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=370,y=240)
        self.txt_answer=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_answer.place(x=370,y=270,width=250)

        password=Label(frame1,text="Password",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=50,y=310)
        self.txt_password=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_password.place(x=50,y=340,width=250)

        cpassword=Label(frame1,text="Confirm Password",font=("times new roman",15,"bold"),bg="white",fg="gray").place(x=370,y=310)
        self.txt_cpassword=Entry(frame1,font=("times new roman",15),bg="lightgray")
        self.txt_cpassword.place(x=370,y=340,width=250)

        #------Terms--------
        self.var_chk=IntVar()
        chk=Checkbutton(frame1,text="I Agree The Terms & Conditions",variable=self.var_chk,onvalue=1,offvalue=0,bg="white",font=("times new roman",12)).place(x=50,y=380)

        btn_reg = Button(self.root, text="REGISTER NOW",font=("times new roman",15) ,bd=0, cursor="hand2",bg="#B28A5B",fg="white",command=self.register_data).place(x=530, y=540, width=250, height=38)
        btn_login = Button(self.root, text="Sign In",font=("times new roman",20) ,bd=0, cursor="hand2",bg="#B77368",fg="white",command=self.login_window).place(x=200, y=540, width=180, height=40)

    def clear(self):
        self.txt_fname.delete(0,END)
        self.txt_lname.delete(0,END)
        self.txt_contact.delete(0,END)
        self.txt_email.delete(0,END)
        self.txt_password.delete(0,END)
        self.cmb.current(0)
        self.txt_cpassword.delete(0,END)

    def login_window(self):
        self.root.destroy()
        os.system("python login.py")
        

    def register_data(self): 
    
        password_pattern = r"^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{9,}$"
    
        if self.txt_fname.get()=="" or self.txt_contact.get()=="" or self.txt_email.get()=="" or self.cmb.get()=="Select" or self.txt_answer.get()=="" or self.txt_password.get()=="":
            messagebox.showerror("Error","All Fields Are Required",parent=self.root)
        elif len(self.txt_contact.get()) != 10 or not self.txt_contact.get().isdigit():
            messagebox.showerror("Error","Contact Number must be exactly 10 digits",parent=self.root)
        elif not self.txt_email.get().endswith("@gmail.com"):
            messagebox.showerror("Error","Email must end with @gmail.com",parent=self.root)
        elif not re.match(password_pattern, self.txt_password.get()):
            messagebox.showerror("Error","Password must have:\n- At least one uppercase letter\n- At least one digit\n- At least one special character (@$!%*?&)\n- Minimum length of 9 characters",parent=self.root)
        elif self.txt_password.get()!=self.txt_cpassword.get():
            messagebox.showerror("Error","Password and Confirm Password should be same",parent=self.root)
        elif self.var_chk.get()==0:
            messagebox.showerror("Error","Please Agree to our Terms & Conditions",parent=self.root)        
        else:
            try:
                con=sqlite3.connect(database="rms.db")
                cur=con.cursor()
                cur.execute("Select * from employee where email = ?",(self.txt_email.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","User Already Exists,Please try with another email",parent=self.root)
                else:
                    cur.execute("insert into employee(f_name,l_name,contact,email,question,answer,password) values(?,?,?,?,?,?,?)",
                                (self.txt_fname.get(),
                                self.txt_lname.get(),
                                self.txt_contact.get(),
                                self.txt_email.get(),
                                self.cmb.get(),
                                self.txt_answer.get(),
                                self.txt_password.get()
                                ))
                    con.commit()
                    con.close()
                    messagebox.showinfo("Success","Register Successfully",parent=self.root)
                    self.clear()
                    self.login_window()
            except Exception as es:
                messagebox.showerror("Error",f"Error due to:{str(es)}",parent=self.root)




            
root=Tk()
obj=Register(root)
root.mainloop()    