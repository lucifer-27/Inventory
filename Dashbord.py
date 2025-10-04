from tkinter import *

from PIL import Image,ImageTk
Window = Tk()#Creating TK object
Window.title('Dashboard')
Window.geometry('1270x668+0+0')
Window.resizable(0,0)
Window.config(bg = "White")
#==Logo==
title_logo = PhotoImage(file='images/logo1.png')
#==Title==
titleLable = Label(Window,image= title_logo,compound=LEFT,text="    Inventory management System",font=("Times new roman",40,'bold'),bg = '#010c48',fg = "#ffffff",anchor='w')
titleLable.place(x = 0,y = 0,relwidth=1)
#==Logout button==
logout_button = Button(Window,text='Logout',font=("Times new roman",20,'bold'),cursor="hand2")
logout_button.place(x=1100,y=10)
#==Time and Date==
time_lable = Label(Window,text="Made by Ansh and Niraj \t\t Date: DD-MM-YYYY \t\t Time: HH:MM:SS",font=('times new roman',15),fg='white',bg='#4d636d')
time_lable.place(x=0,y=70,relwidth=1)
#==Left Frame==
left_frame = Frame(Window)
left_frame.place(x=0,y=102,width=200,height=555)

Frame_Image = Image.open('images/menu_im.png')
Frame_Image = Frame_Image.resize((200,200),Image.Resampling.LANCZOS)
Frame_Image = ImageTk.PhotoImage(Frame_Image)
Frame_Image_lable = Label(left_frame,image=Frame_Image)
Frame_Image_lable.pack()

Frame_Menu_lable = Label(left_frame,text='Menu',font=('times new roman',20,'bold'),bg='#009688')
Frame_Menu_lable.pack(fill=X)

side_Logo = PhotoImage(file = 'images/side.png')

employee_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Employee',font=("Times new roman",20,'bold'),cursor="hand2")
employee_button.pack(fill=X)

Supplier_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Supplier',font=("Times new roman",20,'bold'),cursor="hand2")
Supplier_button.pack(fill=X)

Category_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Category',font=("Times new roman",20,'bold'),cursor="hand2")
Category_button.pack(fill=X)

Product_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Product',font=("Times new roman",20,'bold'),cursor="hand2")
Product_button.pack(fill=X)

Sales_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Sales',font=("Times new roman",20,'bold'),cursor="hand2")
Sales_button.pack(fill=X)

Exit_button = Button(left_frame,image=side_Logo,compound=LEFT,padx=20,text='Exit',font=("Times new roman",20,'bold'),cursor="hand2")
Exit_button.pack(fill=X)
#==Total frames===Employee
emp_frame_image = Image.open('images/Emplayee.png')
emp_frame_image = emp_frame_image.resize((80,80),Image.Resampling.LANCZOS)
emp_frame_image = ImageTk.PhotoImage(emp_frame_image)
emp_frame = Frame(Window,bg='#2c3e50',bd=3,relief=RIDGE)
emp_frame.place(x=400,y=125,height=170,width=280)
emp_frame_Image_Lable = Label(emp_frame,image = emp_frame_image,bg='#2c3e50')
emp_frame_Image_Lable.pack()

emp_frame_Lable = Label(emp_frame,text='Total Employees',font=('times new roman',18,'bold'),bg='#2c3e50',fg="#ffffff")
emp_frame_Lable.pack(fill=X)

emp_frame_Count_Lable = Label(emp_frame,text='0',font=('times new roman',30,'bold'),bg='#2c3e50',fg="#ffffff")
emp_frame_Count_Lable.pack(fill=X)
#==Total frame==Supplier
Supplier_frame_image = Image.open('images/supplier.png')
Supplier_frame_image = Supplier_frame_image.resize((80,80),Image.Resampling.LANCZOS)
Supplier_frame_image = ImageTk.PhotoImage(Supplier_frame_image)
Supplier_frame = Frame(Window,bg='#8E44AD',bd=3,relief=RIDGE)
Supplier_frame.place(x=800,y=125,height=170,width=280)
Supplier_frame_Image_Lable = Label(Supplier_frame,image = Supplier_frame_image,bg='#8E44AD')
Supplier_frame_Image_Lable.pack()

Supplier_frame_Lable = Label(Supplier_frame,text='Total Suppliers',font=('times new roman',18,'bold'),bg='#8E44AD',fg="#ffffff")
Supplier_frame_Lable.pack(fill=X)

Supplier_frame_Count_Lable = Label(Supplier_frame,text='0',font=('times new roman',30,'bold'),bg='#8E44AD',fg="#ffffff")
Supplier_frame_Count_Lable.pack(fill=X)
#==Total frames===Category
Cat_frame_image = Image.open('images/category.png')
Cat_frame_image = Cat_frame_image.resize((80,80),Image.Resampling.LANCZOS)
Cat_frame_image = ImageTk.PhotoImage(Cat_frame_image)
Cat_frame = Frame(Window,bg="#03cb00",bd=3,relief=RIDGE)
Cat_frame.place(x=400,y=310,height=170,width=280)
Cat_frame_Image_Lable = Label(Cat_frame,image = Cat_frame_image,bg="#03cb00")
Cat_frame_Image_Lable.pack()

Cat_frame_Lable = Label(Cat_frame,text='Total Categorys',font=('times new roman',18,'bold'),bg='#03cb00',fg="#ffffff")
Cat_frame_Lable.pack(fill=X)

Cat_frame_Count_Lable = Label(Cat_frame,text='0',font=('times new roman',30,'bold'),bg='#03cb00',fg="#ffffff")
Cat_frame_Count_Lable.pack(fill=X)
#==Total frames===Product
Pro_frame_image = Image.open('images/product.png')
Pro_frame_image = Pro_frame_image.resize((80,80),Image.Resampling.LANCZOS)
Pro_frame_image = ImageTk.PhotoImage(Pro_frame_image)
Pro_frame = Frame(Window,bg="#6b0466",bd=3,relief=RIDGE)
Pro_frame.place(x=800,y=310,height=170,width=280)
Pro_frame_image_Lable = Label(Pro_frame,image = Pro_frame_image,bg="#6b0466")
Pro_frame_image_Lable.pack()

Pro_frame_Lable = Label(Pro_frame,text='Total Product',font=('times new roman',18,'bold'),bg='#6b0466',fg="#ffffff")
Pro_frame_Lable.pack(fill=X)

Pro_frame_Count_Lable = Label(Pro_frame,text='0',font=('times new roman',30,'bold'),bg='#6b0466',fg="#ffffff")
Pro_frame_Count_Lable.pack(fill=X)

#==Total frames===Sales
Sales_frame_image = Image.open('images/sales.png')
Sales_frame_image = Sales_frame_image.resize((80,80),Image.Resampling.LANCZOS)
Sales_frame_image = ImageTk.PhotoImage(Sales_frame_image)
Sales_frame = Frame(Window,bg="#ab0000",bd=3,relief=RIDGE)
Sales_frame.place(x=600,y=490,height=170,width=280)
Sales_frame_image_Lable = Label(Sales_frame,image = Sales_frame_image,bg="#ab0000")
Sales_frame_image_Lable.pack()

Sales_frame_Lable = Label(Sales_frame,text='Total Product',font=('times new roman',18,'bold'),bg='#ab0000',fg="#ffffff")
Sales_frame_Lable.pack(fill=X)

Sales_frame_Count_Lable = Label(Sales_frame,text='0',font=('times new roman',30,'bold'),bg='#ab0000',fg="#ffffff")
Sales_frame_Count_Lable.pack(fill=X)
 #from here niraj will continue.
 #functionality part
 
def employee_form():
  #global left-arrow
  employee_frame= Frame(Window,width=1070,height=567)
  employee_frame.place(x=200,y=100)
  heading_label=Label(employee_frame,text='Manage Employee Details', font=('times new roman',16,'bold'),bg='#0f4d7d',fg='white')
  heading_label.place(x=0,y=0,relwidth=1)
  back_image=PhotoImage(file='images/left-arrow.png')
  back_button=Button(employee_frame,image='image/left-arrow.png')
  back_button.place(x=10,y=30)
 
 
 #GUI part
 

Window.mainloop()#End of the code
