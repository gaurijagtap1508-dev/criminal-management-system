from tkinter import *
from tkinter import ttk
import tkinter as tk

root = Tk()
root.title("Criminal Management Software")
root.state("zoomed")
root.configure(bg='white')

# Dropdown values
most_wanted = ['Yes', 'No']
gender_options = ['Female', 'Male', 'Other']

# Title
Label(root, text='CRIMINAL MANAGEMENT SOFTWARE', font="Arial 20 bold", bg='white').place(x=0, y=0, height=60, width=1600)

# Image
img1 = PhotoImage(file='criminal 2.png')
Label(root, image=img1).place(x=0, y=60)

# Frame for form
frame1 = Frame(root, bd=5, bg='white')
frame1.place(x=20, y=320, height=300, width=1450)

Label(frame1, text="Criminal Information:", fg="red", font="Arial 15 bold", bg="white").place(x=10, y=10)

# Form fields
fields = {
    "Case ID": (10, 50),
    "Criminal Name": (10, 90),
    "Arrest Date": (10, 130),
    "Address": (10, 170),
    "Occupation": (10, 210),
    "Criminal No": (380, 50),
    "Nick Name": (380, 90),
    "Date of Crime": (380, 130),
    "Age": (380, 170),
    "Birth Mark": (380, 210),
    "Crime Type": (750, 50),
    "Father Name": (750, 90),
}

entries = {}
for label, (x, y) in fields.items():
    Label(frame1, text=label + ":", font="Arial 15 bold", bg="white").place(x=x, y=y)
    entries[label] = Entry(frame1, font="Arial 15 bold", bd=4)
    entries[label].place(x=x + 150, y=y, width=200, height=30)

# Gender Combobox
gender_var = StringVar()
Label(frame1, text="Gender:", font="Arial 15 bold", bg="white").place(x=750, y=130)
gender_combo = ttk.Combobox(frame1, values=gender_options, textvariable=gender_var, state="readonly", font="Arial 12")
gender_combo.place(x=900, y=130, width=200, height=30)

# Most Wanted Combobox
wanted_var = StringVar()
Label(frame1, text="Most Wanted:", font="Arial 15 bold", bg="white").place(x=750, y=170)
wanted_combo = ttk.Combobox(frame1, values=most_wanted, textvariable=wanted_var, state="readonly", font="Arial 12")
wanted_combo.place(x=900, y=170, width=200, height=30)

# Buttons
btn_labels = ["Record Save", "Update", "Delete", "Clear"]
for i, text in enumerate(btn_labels):
    Button(frame1, text=text, fg='black', bg='light blue', bd=3, font="Arial 15 bold", width=12).place(x=200 + i * 250, y=250)

# Table Frame
frame2 = LabelFrame(root, bg="white")
frame2.place(height=195, width=1500, x=20, y=630)
Label(frame2, text="Criminal Information Table", fg='red', font='Arial 12', bg='white').place(x=15, y=5)

# Treeview Frame
frame4 = LabelFrame(root, bg="white")
frame4.place(height=150, width=1470, x=30, y=660)

y_scroll = Scrollbar(frame4, orient=VERTICAL)
x_scroll = Scrollbar(frame4, orient=HORIZONTAL)

columns = ("case id", "criminal name", "arrest date", "address", "occupation", "criminal no", "nick name",
           "date of crime", "age", "birth mark", "crime type", "father name", "gender", "most wanted")

criminal_table = ttk.Treeview(frame4, columns=columns, yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
y_scroll.config(command=criminal_table.yview)
x_scroll.config(command=criminal_table.xview)
y_scroll.place(x=1450, y=0, height=150)
x_scroll.place(x=0, y=130, width=1450)

for col in columns:
    criminal_table.heading(col, text=col.title())
criminal_table['show'] = 'headings'
criminal_table.place(x=0, y=0, width=1450, height=130)

# Search Section
Label(root, text="Search Criminal Record", fg='red', font='Arial 12', bg='white').place(x=30, y=600)
Label(root, text="Search By:", fg='black', font='Arial 15 bold', bg='white').place(x=40, y=820)
search_by = ttk.Combobox(root, values=columns, font="Arial 10 bold")
search_by.place(x=240, y=820, width=200, height=30)

search_entry = Entry(root, font='Arial 15 bold', bd=4)
search_entry.place(x=490, y=820, width=200, height=30)

Button(root, text="SEARCH", fg='black', bg='sky blue', bd=3, font='Arial 15 bold', width=12).place(x=730, y=820)
Button(root, text="SEARCH ALL", fg='black', bg='sky blue', bd=3, font='Arial 15 bold', width=12).place(x=920, y=820)

root.mainloop()