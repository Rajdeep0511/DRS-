import tkinter
import cv2
import PIL.Image,PIL.ImageTk
from functools import partial
import threading
import imutils
import time
stream=cv2.VideoCapture(" ")
flag=True
def play(speed):
    global flag
    print(f"You Clicked on Play.Speed is {speed}")
    frame1=stream.get(cv2.CAP_PROP_POS_FRAMES)
    stream.set(cv2.CAP_PROP_POS_FRAMES,frame1+speed)
    grabbed,frame=stream.read()
    if not grabbed:
        exit()
    frame=imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0,0, image=frame,anchor=tkinter.NW)
    if flag:
        canvas.create.text(120,25,fill="red",font="Times New Roman",text="Decision Pending")
    flag=not flag
def pending(decision):
    #display decision pending image
    frame=cv2.cvtColor(cv2.imread(""),cv2.COLOR_BGR2RGB)
    frame=imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0,0, image=frame,anchor=tkinter.NW)
    time.sleep(1)
    #diasplay sponsor image
    frame=cv2.cvtColor(cv2.imread(""),cv2.COLOR_BGR2RGB)
    frame=imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0,0, image=frame,anchor=tkinter.NW)
    time.sleep(1.5)
    #display ou/notout
    if(decision=="out"):
        decisionImg=""
    else :
        decisionImg=""
    frame=cv2.cvtColor(cv2.imread(decisionImg),cv2.COLOR_BGR2RGB)
    frame=imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0,0, image=frame,anchor=tkinter.NW)

def out():
    thread=threading.Thread(target=pending,args=("out",))
    thread.daemon=1
    thread.start()
    print("Player is out")
def not_out():
    thread=threading.Thread(target=pending,args=(" not out",))
    thread.daemon=1
    thread.start()
    print("Player is not out")
SET_WIDTH=690
SET_HEIGHT=400
window=tkinter.Tk()
cv_img=cv2.cvtColor(cv2.imread(" "),cv2.COLOR_BGR2RGB)
window.title("CRIC60 DRS REVIEW SYSTEM")
canvas=tkinter.Canvas(window,width=SET_WIDTH,height=SET_HEIGHT)
photo=PIL.ImageTk.PhotoImage(image=PIL.image.fromarray(cv_img))
image_on_canvas=canvas.create_image(0,0,ancho=tkinter.NW,image=photo)
canvas.pack()
btn=tkinter.Button(window,text="<<Previous (fast)",width=50,command=partial(play,-25))
btn.pack()
btn=tkinter.Button(window,text="<<Previous (slow)",width=50,command=partial(play,-2))
btn.pack()
btn=tkinter.Button(window,text="Next (slow)>>",width=50,command=partial(play,2))
btn.pack()
btn=tkinter.Button(window,text="Next (fast)>>",width=50,command=partial(play,25))
btn.pack()
btn=tkinter.Button(window,text="Give Out",width=50,command=out)
btn.pack()
btn=tkinter.Button(window,text="Give Not Out",width=50,command=not_out)
btn.pack()
window.mainloop()