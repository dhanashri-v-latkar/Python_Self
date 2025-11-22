
from tkinter import *
import pymysql
from tkinter import messagebox

def validate_phone_number(phn):
    return phn.isdigit() and len(phn) <= 10 or phn==""

def insert():
    name = str(t1.get())
    id = int(t2.get())
    phn = int(t3.get())
    addr = str(t4.get())
    
    db = pymysql.connect(host='localhost', user="root", password="", db="info")
    cursor = db.cursor()
    stmt = ("INSERT INTO personal(name, id, phone, address) VALUES ('" + name + "', " + str(id) + ", " + str(phn) + ", '" + addr + "')")
    cursor.execute(stmt)
    cursor.close()
    db.commit()
    messagebox.showinfo("Insert box", "Record inserted successfully")

def search():
    sid = int(t5.get())
    db = pymysql.connect(host="localhost", user="root", password="", db="info")
    cursor = db.cursor()
    stmt = ("SELECT * FROM personal WHERE id = " + str(sid))
    a = cursor.execute(stmt)
    
    if a == 1:
        row = cursor.fetchone()
        t1.delete(0, "end")
        t2.delete(0, "end")
        t3.delete(0, "end")
        t4.delete(0, "end")
        t1.insert(0, row[0])  
        t2.insert(0, row[1]) 
        t3.insert(0, row[2]) 
        t4.insert(0, row[3]) 
        messagebox.showinfo("Search box", "Record found successfully")
        
    else:
        t1.delete(0, "end")
        t2.delete(0, "end")
        t3.delete(0, "end")
        t4.delete(0, "end")
        messagebox.showinfo("Search box", "Record not found")
    
    cursor.close()
    db.commit()

def update():
    name = str(t1.get())
    id = int(t2.get())
    phn = int(t3.get())
    addr = str(t4.get())
    
    db = pymysql.connect(host='localhost', user="root", password="", db="info")
    cursor = db.cursor()
    stmt = ("UPDATE personal SET name = '" + name + "', phone = " + str(phn) +
            ", address = '" + addr + "' WHERE id = " + str(id)+ "")
    cursor.execute(stmt)
    cursor.close()
    db.commit()
    messagebox.showinfo("Update box", "Record updated successfully")

def deldata():
    sid = int(t6.get())
    db = pymysql.connect(host="localhost", user="root", password="", db="info")
    cursor = db.cursor()
    stmt = ("delete FROM personal WHERE id = " + str(sid))
    cursor.execute(stmt)
    messagebox.showinfo("delete", "Record deleted")
    
    cursor.close()
    db.commit()

def clear():
        t1.delete(0, "end")
        t2.delete(0, "end")
        t3.delete(0, "end")
        t4.delete(0, "end")
        t5.delete(0, "end")
        t6.delete(0, "end")
        


root = Tk()
vcmd = root.register(validate_phone_number)
root.title("PERSONAL INFORMATION")
root.resizable(False, False)
root.geometry("900x400+200+100")
root.configure(bg='light blue')
w=Label(root,text='PERSONAL INFORMATION',fg="green",font=('verdana',10,'bold'))
w.pack()


Label(root, text="Enter Name",bg='white',fg='blue').place(x=240, y=40)
t1 = Entry(root, width=40)
t1.place(x=320, y=40)

Label(root, text="Enter ID",bg='white',fg='blue').place(x=240, y=90)
t2 = Entry(root, width=40)
t2.place(x=320, y=90)

Label(root, text="Enter Phone",bg='white',fg='blue').place(x=240, y=140)
t3 = Entry(root, width=40, validate="key", validatecommand=(vcmd, '%P'))
t3.place(x=320, y=140)

Label(root, text="Enter Address",bg='white',fg='blue').place(x=240, y=190)
t4 = Entry(root, width=40)
t4.place(x=320, y=190)



Button(root, text="Insert", width=10, command=insert,bg='yellow',fg='red').place(x=240, y=250)
Button(root, text="Update", width=10, command=update,bg='yellow',fg='red').place(x=360, y=250)
Button(root, text="Search", width=10, command=search,bg='yellow',fg='red').place(x=480, y=250)
Button(root, text="Delete", width=10, command=deldata,bg='yellow',fg='red').place(x=600, y=250)
Button(root, text="Clear", width=10, command=clear,bg='yellow',fg='red').place(x=720, y=250)

Label(root, text="Search ID",bg='pink',fg='blue').place(x=640, y=110)
t5= Entry(root, width=10)
t5.place(x=640, y=140)

Label(root, text="Delete ID ",bg='pink',fg='blue').place(x=740, y=110)
t6= Entry(root, width=10)
t6.place(x=740, y=140)

root.mainloop()
