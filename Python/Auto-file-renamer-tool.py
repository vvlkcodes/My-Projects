from tkinter import *
import os
from PIL import Image, ImageTk

# Opening the window 
root = Tk()
root.geometry("500x500")
root.title("AUTO FILE RENAMER TOOL")

# Tkinter Variables
userpath = StringVar()
userpre = StringVar()
usersuf = StringVar()
usernum = IntVar(value=0)

def On_click():
    path = userpath.get()
    pre = userpre.get()
    suf = usersuf.get()
    num = usernum.get()

    try:
        os.chdir(path)
        for f in os.listdir():
            name, ext = os.path.splitext(f)
            new = f"{num}-{pre}-{name}-{suf}{ext}"
            os.rename(f, new)
            num += 1
        success_label.config(text="Files successfully renamed!", fg="white", bg="green")
    except Exception as e:
        success_label.config(text=f"Error", fg="white", bg="red")

def On_clear():
    userpath.set("")
    userpre.set("")
    usersuf.set("")
    usernum.set(0)
    success_label.config(text="")

# Frame
frame = Frame(root, bg="lightblue", padx=20, pady=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Image
img = Image.open("C:/Users/DELL/Desktop/PythonProject/images.jpg")
img = img.resize((100, 100))
photo = ImageTk.PhotoImage(img)
image_label = Label(frame, image=photo, bg="lightblue")
image_label.grid(row=0, column=0, columnspan=2, pady=10)

# Heading
l0 = Label(frame, text="-- Please Enter the Details Below --", bg="lightblue", font=("Arial", 12, "bold"))
l0.grid(row=1, column=0, columnspan=2, pady=10)

# Labels and Entry widgets
Label(frame, text="Path:", bg="lightblue").grid(row=2, column=0, sticky="e", pady=5)
Entry(frame, textvariable=userpath, width=30).grid(row=2, column=1, pady=5)

Label(frame, text="Prefix:", bg="lightblue").grid(row=3, column=0, sticky="e", pady=5)
Entry(frame, textvariable=userpre, width=30).grid(row=3, column=1, pady=5)

Label(frame, text="Suffix:", bg="lightblue").grid(row=4, column=0, sticky="e", pady=5)
Entry(frame, textvariable=usersuf, width=30).grid(row=4, column=1, pady=5)

Label(frame, text="Start Number:", bg="lightblue").grid(row=5, column=0, sticky="e", pady=5)
Entry(frame, textvariable=usernum, width=30).grid(row=5, column=1, pady=5)

# Buttons
Button(frame, text="Submit", bg="green", fg="white", command=On_click).grid(row=6, column=0, pady=10)
Button(frame, text="Clear", bg="red", fg="white", command=On_clear).grid(row=6, column=1, pady=10)

# Success/Error Label
success_label = Label(frame, text="", bg="lightblue", font=("Arial", 10, "bold"))
success_label.grid(row=7, column=0, columnspan=2, pady=10)

root.mainloop()
