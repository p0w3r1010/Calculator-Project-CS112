"""
import tkinter
from tkinter import END, DISABLED, NORMAL, RIGHT

#main window
root = tkinter.Tk()
root.title("CS112 Calculator")
root.geometry("340x400")
root.resizable(0, 0)

#colors
darkOrange = "#E07B39"
lightOrange = "#83391E"
whiteOrange = "#EDB879"

#fonts
fontButtons = ("Arial", 18)
fontDisplay = ("Arial", 30)

#frames
frameDisplay = tkinter.LabelFrame(root)
frameButton = tkinter.LabelFrame(root)

frameDisplay.pack(padx=2, pady=(35, 30))
frameButton.pack(padx=2, pady=5)

#display entry
display = tkinter.Entry(frameDisplay, width=50, font=fontDisplay, bg=whiteOrange, bd=5, justify=RIGHT)
display.pack(padx=2, pady=5)

#clear button (placeholder command for now)
btnClear = tkinter.Button(frameButton, text="Clear", font=fontButtons, bg=darkOrange, command=lambda: None
)
#you will place it with .grid() later

#function: submit number / decimal
def submitNumber(number):
    #Add a number or a decimal to the display.
    display.insert(END, number)

root.mainloop()
"""



months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

winterMonths = months[0:2]
springMonths = months[3:5]
summerMonths = months[6:9]
fallMonths = months[9:12]
print(springMonths)