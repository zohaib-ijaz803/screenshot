from tkinter import *
import pyautogui


def take_ss():
    add_data =entry.get()
    path = add_data+"\\test31.png"
    print(path)
    ss = pyautogui.screenshot()
    ss.save(path)

  

win = Tk()
win.title("screen_shot")
win.geometry("700x400")
win.config(bg = "yellow")
win.resizable(False,False)

entry = Entry(win,font=('time new Roman',30))
entry.place(x=20,height=70,width=660,y=50)

button = Button(win,text="Done",font=('time new Roman',50),command=take_ss)
button.place(x=250,y=140,height=100,width=250)




win.mainloop()
