from tkinter import *
from tkinter import filedialog
from tkinter import messagebox

def speech_to_text():
    messagebox.showinfo("Notepad", "Please speak into your microphone!")

def save_as():
    try:
        content = text_area.get("1.0", "end")
        dirr = filedialog.asksaveasfilename(title="Select a name and a directory",filetypes=(("Text Files", "*.txt"),))
        with open(dirr, "a+") as file:
            file.write(content)
            file.close()
    except FileNotFoundError:
        messagebox.showerror("Notepad", "No such file or directory!")

def open_from():
    try:
        dirr = filedialog.askopenfilename(title="Select a file to open")
        file = open(dirr, "r+")
        text_area.delete("1.0", "end")
        text_area.insert("1.0", file.read())
    except UnicodeDecodeError:
        messagebox.showerror("Notepad", "Invalid file type, please try again!")
    except FileNotFoundError:
        messagebox.showerror("Notepad", "File not found, please try again!")



def create_new():
    text_area.delete('1.0', 'end')


window = Tk()

window.title("Notepad")
window.geometry("560x560")
window.resizable(False, False)
window.config(bg='white')

frame = Frame(window, bg='white')
frame_l = Frame(window, bg='white')

text_area = Text(frame, width=72, height=30, font=("Helvetica", 10), bg='white', fg='black')
text_area.pack()

create_new_button = Button(frame_l, text="New", width=10, height=1, font=("Helvetica", 10), bg='white', fg='black', command=create_new)
create_new_button.pack()
save_as_button = Button(frame_l, text="Save as", width=10, height=1, font=("Helvetica", 10), bg='white', fg='black', command=save_as)
save_as_button.pack()
open_button = Button(frame_l, text="Open", width=10, height=1, font=("Helvetica", 10), bg='white', fg='black', command=open_from)
open_button.pack()
quit_button = Button(frame_l, text="Quit", width=10, height=1, font=("Helvetica", 10), bg='white', fg='black', command=quit)
quit_button.pack()

STT_button = Button(window, text="Speech to Text!", width=15, height=2, font=("Helvetica", 10), bg='white', fg='black', command=speech_to_text)
STT_button.pack(side='bottom')

frame.pack(side='right')
frame_l.pack(padx=0,pady=19,side='top')
window.mainloop()