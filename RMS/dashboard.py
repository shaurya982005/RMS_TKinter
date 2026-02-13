from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import studentClass
from result import resultClass
from report import reportClass
from tkinter import messagebox
import os
import sqlite3
class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        # Load and resize the logo image
        logo_image = Image.open("images/logo_p.png")
        resized_logo = logo_image.resize((40, 40), Image.LANCZOS)  # Adjust size as needed
        self.logo_dash = ImageTk.PhotoImage(resized_logo)

        # Use the resized image in the Label widget
        title = Label(self.root, text="Student Result Management System",
                      padx=10, compound=LEFT, image=self.logo_dash,
                      font=("goudy old style", 20, "bold"),
                      bg="#033054", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # Menu
        M_Frame=LabelFrame(self.root,text="Menus",font=("times new roman",15),bg="white")
        M_Frame.place(x=10,y=70,width=1350,height=80)

        btn_course=Button(M_Frame,text="Course",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.add_course).place(x=20, y=5, width=200, height=40)       #1

        btn_Student=Button(M_Frame,text="Student",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.add_student).place(x=240, y=5, width=200, height=40)       #2

        btn_Result=Button(M_Frame,text="Result",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.add_result).place(x=460, y=5, width=200, height=40)       #3

        btn_View=Button(M_Frame,text="View Student Result",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.add_report).place(x=680, y=5, width=200, height=40)       #4

        btn_Logout=Button(M_Frame,text="Logout",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.logout).place(x=900, y=5, width=200, height=40)       #5

        btn_Exit=Button(M_Frame,text="Exit",
                      font=("goudy old style", 15, "bold"),
                      bg="#0b5377", fg="white",cursor="hand2",command=self.exit_).place(x=1120, y=5, width=200, height=40)       #6                                  
        # == content window==
        self.bg_img=Image.open("images/bg.png")
        self.bg_img=self.bg_img.resize((720,350),Image.LANCZOS)
        self.bg_img=ImageTk.PhotoImage(self.bg_img)
        self.lbl_bg=Label(self.root,image=self.bg_img).place(x=480,y=170,width=720,height=350)

        # ==update_detail==

        self.lbl_course=Label(self.root,text="Total Courses\n [ 0 ]", font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#e43b06",fg="white")
        self.lbl_course.place(x=400,y=530,width=300,height=100)

        self.lbl_student=Label(self.root,text="Total Students\n [ 0 ]", font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#0676ad",fg="white")
        self.lbl_student.place(x=710,y=530,width=300,height=100)

        self.lbl_result=Label(self.root,text="Total Results\n [ 0 ]", font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#038074",fg="white")
        self.lbl_result.place(x=1020,y=530,width=300,height=100)
        #== footer==
        self.update_details()

        footer = Label(self.root, text="Student Result Management System\ncontact us for any Technical Issue:9415xxxxxx ",
                      font=("goudy old style", 12),
                      bg="#262626", fg="white").pack(side=BOTTOM,fill=X)

    def add_course(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=CourseClass(self.new_win)


    def add_student(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=studentClass(self.new_win)

    def add_result(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=resultClass(self.new_win)

    def add_report(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=reportClass(self.new_win)

    def logout(self):
        op=messagebox.askyesno("Confirm","Do you really want to logout ?",parent =self.root)
        if op==True:
            self.root.destroy()
            os.system("python login.py")

    def exit_(self):
        op=messagebox.askyesno("Confirm","Do you really want to exit ?",parent =self.root)
        if op==True:
            self.root.destroy()

        

    def update_details(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute("select * from course")
            cr = cur.fetchall()
            self.lbl_course.config(text=f"Total Courses\n[{str(len(cr))}]")
            
            cur.execute("select * from student")
            cr = cur.fetchall()
            self.lbl_student.config(text=f"Total Students\n[{str(len(cr))}]")
            
            cur.execute("select * from result")
            cr = cur.fetchall()
            self.lbl_result.config(text=f"Total Results\n[{str(len(cr))}]")
            
            
            
            
            self.lbl_course.after(200,self.update_details)    
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")


            




if __name__=="__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()
