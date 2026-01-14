#import everything from tkinter module
from tkinter import *

#create a tkinter window
root = Tk()

# Open Window having dimensions 100 * 100
root.geometry("100x100")

# Create a button
btn = Button(root, text="Click me", bd='5', background="cyan", command=root.destroy)
btn1 = Button(root, text="Click me", bd='5', background="green", command=root.destroy)

# Set the position of button on the top of window
#try side = Bottom, Left, Right

btn.pack(side='right')
btn1.pack(side='top')

root.mainloop()