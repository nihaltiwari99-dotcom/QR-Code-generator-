import tkinter
from tkinter import *


root = Tk()
root.maxsize(770,750) #Define windows size
root.minsize(770,750)
root.title("QRCODE SCANNER")
#****************************




#Frame
frame = Frame(root, bg="skyblue",width=700,height=40,bd=3) #(Set border around frame)
frame.grid(row=0,column=0,padx=10,pady=10)
#*****************************

#Label
lbl = Label(frame,bg="skyblue",text="URL",font=("Areal",15,"bold"))
lbl.grid(row=3,column=0,pady=10, padx=10)

#******************************


#Entry
entry = Entry(frame,width=55,bd=6)
entry.grid(row=3,column=1,pady=10, padx=10)

lab2 = Label(frame,text="             A Project By: Nihal  Tiwari",bg="skyblue",font=("Areal",15,"bold"))
lab2.grid(row=1,column=1,pady=10, padx=10)
#***********************************

# Exit button
def qt_func():
  root.destroy()

qt_but = Button(root, width=20, text="Exit", bd=6, font=("Areal", 10,"bold"), command=qt_func)
qt_but.grid(row=1, column=0, pady=10, padx=10)

#*******************************
#Generate button function/command

def gen_func():
  import qrcode as qr
  img = qr.make(entry.get())
  img.save("qrcode.png")

  from PIL import Image,ImageTk              #image tk coverts pil image to tkinter compatible img
  img = Image.open("qrcode.png")
  photo = ImageTk.PhotoImage(img)        # Image.PhotoImage converts pil image into tkinter compatible image


  label = Label(root,image=photo)
  label.image = photo #if not use this photo is local variable py will garbage it after func ends
  #so attached photo variable with label with label.image which will be stored in gui
  label.grid(row=2,column=0) #expand=True allow widget to stretch and occupy remaining space

  print("QRCODE Generated successfully")
  entry.delete(0, END)



#Generate Button
gen_but = Button(frame,width=30,text="Generate",bd=3,font=("Areal",15),command=gen_func)
gen_but.grid(row=1,column=0)



#*******************************

root.mainloop()