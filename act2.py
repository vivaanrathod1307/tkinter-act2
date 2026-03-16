from tkinter import *
window=Tk()
window.title("Demo window")
window.geometry("400x300")
lbl = Label(text="hey there" , fg="white" , bg="blue" , height=1 , width=300)
name_lbl=Label(text="full name" , bg="light blue")
name_entry=Entry() 
def display():
    name = name_entry.get()
    global message
    message = "welcome to the application"
    greet = "hello"+name+"\n" 
    text_box.insert(END ,greet)
    text_box.insert(END,message)
text_box=Text(height=3)
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
window.mainloop()