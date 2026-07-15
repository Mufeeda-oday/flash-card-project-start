
from tkinter import *
from tkinter import messagebox
import random

import pandas
from pandas import *

BACKGROUND_COLOR = "#B1DDC6"
FONT = "Arial"
current_card={}
to_learn={}
# -----action----
try:
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def next_card():
    global current_card,change_timer
    window.after_cancel(change_timer)
    current_card = random.choice(to_learn)

    canvas.itemconfig(card_title, text="French", fill= "black")
    canvas.itemconfig(card_word, text=current_card["French"],fill= "black")
    canvas.itemconfig(canvas_image, image=card_front_image)
    change_timer=window.after(3000, func=flip_card)

def flip_card():

    canvas.itemconfig(canvas_image,image=card_back_image)

    canvas.itemconfig(card_word, text=current_card["English"],fill="white")
    canvas.itemconfig(card_title, text="English", fill="white")

def known_words():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv",index=False)
    # set index to false to avoid the index number added to the list as the first column each time

    next_card()

# ---------------------------- UI SETUP ------------------------------- #
window =Tk()
window.title("Flash Card")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)
change_timer = window.after(3000, func=flip_card)

canvas = Canvas(width=800, height=526)


card_front_image = PhotoImage(file="images/card_front.png")
canvas_image=canvas.create_image(400,263,image=card_front_image)

canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)

card_back_image = PhotoImage(file="images/card_back.png")
# canvas_image = canvas.create_image(400, 263, image=card_back_image)
canvas.grid(column=0,row=0, columnspan=2)
card_title = canvas.create_text(400,150,text="",font=("arial",40,"italic"))

card_word = canvas.create_text(400,263,text="" ,font=("arial",60,"bold"))
# ----Buttons-----

right_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_image,highlightthickness=0,borderwidth=0, command=known_words)
right_button.grid(column=1, row=1)

wrong_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_image,highlightthickness=0,borderwidth=0,command=next_card)
wrong_button.grid(column=0, row=1)

next_card()


window.mainloop()