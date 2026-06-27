import tkinter as tk
def re ():
    global entry
    entry.destroy()
    entry=tk.Entry(root,font=("Arial",13))
    entry.pack(side="top",pady=25)
def ng1 ():
    global mn
    try :
        mn=int(entry.get())    
        if mn in range (0,101):
            lable.config(text="correct number , now choose game mode ==> hard/medium/easy")
            button.config(command=ng2)
            re()
        else :
            lable.config(text="you must choose a number between 1 and 100")
            re()
    except ValueError :
        lable.config(text="please just enter a number")
        re()
def ng2 ():
    global s1 
    m=entry.get().lower()
    if m == "hard" :
        s1=int(6)
    elif m == "medium" :
        s1=int(10)
    elif m == "easy" :
        s1=int(14) 
    else :
        lable.config(text="uncorrect mode")
        re()
        return
    lable.config(text=(f"you have {s1} choice , please enter your guess"))
    button.config(command=ng3)
    re()
def ng3 ():
    global s1
    try :
        yn=int(entry.get())
        if mn>yn :
            lable.config(text="my number is bigger than")
            re()
        elif mn<yn :
            lable.config(text="my number is smaller than")
            re()
        elif mn==yn :
            lable.config(text=f"thats was correct 🎊❤️‍🔥🥳 ;) my number was {mn}")
            entry.destroy()
            button.destroy()
            return
        s1-=1
        if s1==0:
            lable.config(text=f"You couldn't guess correctly 😞 My number was {mn}")
            entry.destroy()
            button.destroy()
    except ValueError:
        lable.config(text="Please enter a valid number!")
root=tk.Tk()
sh=root.winfo_screenheight()
sw=root.winfo_screenwidth()
ph=(sh-300)//2
pw=(sw-600)//2
root.geometry(f"600x300+{pw}+{ph}")
root.title("number game")
root.configure(bg="lightyellow")
root.resizable(False,False)
lable=tk.Label(root,text="enter your number",font=("Arial",15),bg="lightyellow")
lable.pack(pady=20)
entry=tk.Entry(root,font=("Arial",15))
entry.pack(pady=25)
entry.config(show="*")
button=tk.Button(root,text="ENTER",command=ng1,font=("Arial",10),bg="yellow")
button.pack(pady=35)
root.mainloop()