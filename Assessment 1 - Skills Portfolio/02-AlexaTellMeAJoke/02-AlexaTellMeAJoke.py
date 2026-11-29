from tkinter import *
from PIL import ImageTk, Image
import pygame #imported this to play audio file
import random, os #using random so that the jokes are not repeated in the same order every time

pygame.mixer.init() # Reference:
# ProgrammingKnowledge (2022) PyGame Tutorial For Beginners - Mixer and Music module. 
# 12 August. Available at: https://youtu.be/zKG89idOYZ0?si=f7KLH1_BngM69OjD (Accessed: 23 November 2026).

joke = Tk()
joke.iconbitmap("humor.ico") #adding the icon
joke.title("Alexa The Joke Assistant")
joke.geometry("700x420")
joke.resizable(False, False)

# LoadING jokes from the randomJokes.txt file 
file_path = "randomJokes.txt" if os.path.exists("randomJokes.txt") else os.path.join("resources", "randomJokes.txt")
with open(file_path, "r", encoding="utf-8") as file:
    jokes = [line.strip().split("?", 1) for line in file if "?" in line]

# resizeing the 3 background images
bg1 = ImageTk.PhotoImage(Image.open("bg1.jpg").resize((700, 420)))
bg2 = ImageTk.PhotoImage(Image.open("bg2.jpg").resize((700, 420)))
bg3 = ImageTk.PhotoImage(Image.open("bg3.jpg").resize((700, 420)))

# audio file 
audio_file = "Laughing.mp3" if os.path.exists("Laughing.mp3") else os.path.join("resources", "Laughing.mp3")
current_punchline = ""

button_FONT = ("Segoe UI", 10, "bold") 
button_W = 14

def play_punchline_sound(): # Reference:
# ProgrammingKnowledge (2022) PyGame Tutorial For Beginners - Mixer and Music module. 12 August. Available at: https://youtu.be/zKG89idOYZ0?si=f7KLH1_BngM69OjD (Accessed: 23 November 2026).
    if os.path.exists(audio_file):
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()

def load_joke(): #button function to load a new joke and display the setup
    global current_punchline
    setup, punchline = random.choice(jokes)
    current_punchline = punchline.strip()

    # Screen 2 
    canvas.itemconfig(bg_item, image=bg2)
    joke_box.config(text=setup.strip() + "?", bg="#FFF7EC", fg="#3B281E")
    
    #screen buttons
    punchline_button.config(bg="#B8EAE6", activebackground="#97DCD6", fg="#0F2C30")
    next_button.config(bg="#D6F1F5", activebackground="#B8E4EB", fg="#0F2C30")
    quit_button2.config(bg="#FC7B74", activebackground="#E12C1F", fg="#1F3A3D")

    punchline_button.place(x=170, y=382, anchor="center")
    next_button.place(x=350, y=382, anchor="center")
    quit_button2.place(x=530, y=382, anchor="center")
    joke_frame.tkraise()

def show_punchline():
    # Screen 3 
    canvas.itemconfig(bg_item, image=bg3)
    joke_box.config(text=current_punchline, bg="#FFF5F2", fg="#3A2420")

    punchline_button.place_forget()
    next_button.config(bg="#D6F1F5", activebackground="#B8E4EB", fg="#0F2C30")
    quit_button2.config(bg="#FC7B74", activebackground="#E12C1F", fg="#1F3A3D")

    next_button.place(x=250, y=382, anchor="center")
    quit_button2.place(x=450, y=382, anchor="center")
    play_punchline_sound()

def quit_app():
    pygame.mixer.music.stop()
    joke.destroy() #so music stops playing

# Start screen
start_frame = Frame(joke)
start_frame.place(x=0, y=0, width=700, height=420)
start_canvas = Canvas(start_frame, width=700, height=420, highlightthickness=0)
start_canvas.place(x=0, y=0)
start_canvas.create_image(0, 0, image=bg1, anchor="nw")

start_card = Frame(start_frame, bg="#FFFDF7", padx=24, pady=18, bd=1, relief="ridge")
start_card.place(x=190, y=210, anchor="center")
Label(start_card, text="Alexa Joke Assistant", bg="#FFFDF7", fg="#263238", font=("Segoe UI", 17, "bold")).pack(pady=(0, 4))
Label(start_card, text="Ready for a quick laugh?", bg="#FFFDF7", fg="#4F6D7A", font=("Segoe UI", 10)).pack(pady=(0, 12))
Button(start_card, text="Make me LAUGH!", command=load_joke, bg="#CBE8F7", activebackground="#B2DCF2", fg="#263238", font=button_FONT, width=button_W, pady=5, bd=1, relief="flat", cursor="hand2").pack(pady=(0, 8))
Button(start_card, text="Quit", command=quit_app, bg="#FC7B74", activebackground="#E12C1F", fg="#263238", font=button_FONT, width=button_W, pady=5, bd=1, relief="flat", cursor="hand2").pack()

# Screen 2 & 3
joke_frame = Frame(joke)
joke_frame.place(x=0, y=0, width=700, height=420)
canvas = Canvas(joke_frame, width=700, height=420, highlightthickness=0)
canvas.place(x=0, y=0)
bg_item = canvas.create_image(0, 0, image=bg2, anchor="nw")

joke_box = Label(joke_frame, text="", bg="#FFF7EC", fg="#3B281E", font=("Segoe UI", 12, "bold"), bd=1, relief="ridge", wraplength=540, justify="center", padx=16, pady=9)
joke_box.place(x=350, y=42, anchor="center")

# Reference:
# Google (2026) Gemini. Response to prompt: "Can you help me make the buttons one consistent size?" (Accessed: 23 November 2026)
punchline_button = Button(joke_frame, text="Show Punchline", command=show_punchline, font=button_FONT, width=button_W, pady=5, bd=1, relief="flat", cursor="hand2")
next_button = Button(joke_frame, text="Next Joke", command=load_joke, font=button_FONT, width=button_W, pady=5, bd=1, relief="flat", cursor="hand2")
quit_button2 = Button(joke_frame, text="Quit", command=quit_app, font=button_FONT, width=button_W, pady=5, bd=1, relief="flat", cursor="hand2")

start_frame.tkraise()
joke.mainloop()