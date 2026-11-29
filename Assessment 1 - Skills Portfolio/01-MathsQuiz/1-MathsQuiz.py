from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image #used for images
import random #importing random module to generate random questions in the quiz
# ======================== Using different fonts for display/notes ========================
Main_FONT = "Covered By Your Grace"
Secondary_FONT = "Shadows Into Light"
clean_FONT = "Segoe UI"
quiz = Tk()
quiz.iconbitmap("calulator.ico") #adding the icon
quiz.title("Math Quiz")
quiz.geometry("700x414")
quiz.resizable(False, False) #so the user cannot resize the window
#======================== variables names ========================
mode, question_num, score, tries, ans = 1, 0, 0, 1, 0
# ======================== Load backgrounding images ========================
bg_main = ImageTk.PhotoImage(Image.open("mathbg.jpg").resize((700, 414)))#main background and its resizing
bgs = {
    1: ImageTk.PhotoImage(Image.open("mathbg1.jpg").resize((700, 414))),
    2: ImageTk.PhotoImage(Image.open("mathbg2.jpg").resize((700, 414))),
    3: ImageTk.PhotoImage(Image.open("mathbg3.jpg").resize((700, 414))),
}
card_colors = {1: "#FFF8EB", 2: "#F0F7F4", 3: "#FDF2F8"}
def set_note(show): #function for instruction note, so user can understand the rules of the quiz
    if show:
        note_label.place(x=350, y=355, anchor="center")
        note_button.config(text="ⓘ Hide instructions")
    else:
        note_label.place_forget()
        note_button.config(text="ⓘ Click here for instructions")
def go_home():
    set_note(False)
    home_frame.tkraise() 
def start_mode(level):
    global mode, question_num, score
    mode, question_num, score = level, 0, 0
    quiz_bg.itemconfig(bg_item, image=bgs[level])
    box.config(bg=card_colors[level])
      # Adapted from:
    # Google (2026) Gemini [Large language model]. Available at: https://google.com (Generated: 23 November 2026).
    # Prompt used: "give me a label i can add in each frame card"
    mode_label.config(text={1: "Easy Mode", 2: "Medium Mode", 3: "Hard Mode"}[level], bg=card_colors[level])  #to update the text of the mode every question
    for w in (info_label, q_label, fb_label): w.config(bg=card_colors[level]) #labels by difficulty
    next_question()
#==================== fucntion to generate the next question and update the quiz ========================
def next_question():
    global question_num, tries, ans #made it global so it can be used in other functions
    if question_num >= 10: #calculation and giving a different message based on the score
        if score >= 90: msg = "Amazing job! You crushed it and earned an A+!"
        elif score >= 70: msg = "Great work! You did really well on this round!"
        elif score >= 50: msg = "Good effort! You passed and you're getting stronger!"
        else: msg = "Every practice round counts! Don't give up, try again!"
        end_score.config(text=f"Your Score: {score} / 100")
        end_msg.config(text=msg)
        end_frame.tkraise()
        return
    # Adapted from:
    # Google (2026) Gemini [Large language model]. Available at: https://google.com (Generated: 23 November 2026).
    # Prompt used: "how can I generate random math questions based on difficulty level?"

    #variables for the questions based on difficulty level
    question_num += 1
    tries = 1
    low, high = (0, 9) if mode == 1 else (10, 99) if mode == 2 else (1000, 9999) #number range by mode: 1-digit, 2-digit, or 4-digit
    a, b = random.randint(low, high), random.randint(low, high)
    op = random.choice(["+", "-"])
    ans = a + b if op == "+" else a - b
    #variables for the labels and entry box so the user input is entered and the question is diaplayed
    info_label.config(text=f"Question {question_num}/10  |  Score: {score}  |  Try {tries}/2")
    q_label.config(text=f"{a} {op} {b} =")
    fb_label.config(text="")
    entry.delete(0, END)
    entry.focus_set()
    quiz_frame.tkraise()
def check_ans(_event=None): #so enter button doesnt crash
    global score, tries
    try: guess = int(entry.get().strip())
    except ValueError:
        fb_label.config(text="Type a whole number please!", fg="#9e2a2b")
        return
    if guess == ans:
        pts = 10 if tries == 1 else 5
        score += pts
        messagebox.showinfo("Nice!", f"Correct! +{pts} points")
        next_question()
    elif tries == 1:
        tries = 2
        info_label.config(text=f"Question {question_num}/10  |  Score: {score}  |  Try {tries}/2") #calculating the score and tries
        fb_label.config(text="Not quite! You have 1 more try.", fg="#9e2a2b")
        entry.delete(0, END)
    else:
        messagebox.showinfo("Almost!", f"No worries! The answer was {ans}.")
        next_question()
#======================== Home Screen ========================
home_frame = Frame(quiz)
home_frame.place(x=0, y=0, width=700, height=414)
c_home = Canvas(home_frame, width=700, height=414, highlightthickness=0)
c_home.place(x=0, y=0)
c_home.create_image(0, 0, image=bg_main, anchor="nw")
c_home.create_text(350, 82, text="MATH QUIZ", font=(Main_FONT, 36, "bold"), fill="#2b2640")
c_home.create_text(350, 124, text="Pick a level to start", font=(Secondary_FONT, 18), fill="#4a4458")
#buttons for the different modes of the quiz, easy, medium and hard
Button(home_frame, text="Easy Mode", command=lambda: start_mode(1), bg="#FFD6E0", activebackground="#FFC2D1", fg="#2b2640", font=(clean_FONT, 12, "bold"), width=15, bd=1, cursor="hand2").place(x=350, y=170, anchor="center")
Button(home_frame, text="Medium Mode", command=lambda: start_mode(2), bg="#FFD6E0", activebackground="#FFC2D1", fg="#2b2640", font=(clean_FONT, 12, "bold"), width=15, bd=1, cursor="hand2").place(x=350, y=216, anchor="center")
Button(home_frame, text="Hard Mode", command=lambda: start_mode(3), bg="#FFD6E0", activebackground="#FFC2D1", fg="#2b2640", font=(clean_FONT, 12, "bold"), width=15, bd=1, cursor="hand2").place(x=350, y=262, anchor="center")
#instruction button
note_button = Label(home_frame, text="ⓘ Click here for instructions", bg="#FFFDF7", fg="#3b3561", font=(clean_FONT, 10, "underline"), cursor="hand2")
note_button.place(x=350, y=304, anchor="center")
# Adapted from:
# Google (2026) Gemini [Large language model]. Available at: https://google.com (Generated: 24 November 2026).
# Used to toggle the instruction note visibility with .winfo_ismapped()
note_button.bind("<Button-1>", lambda _e: set_note(not note_label.winfo_ismapped()))
note_label = Label(
    home_frame,
    text=(
        "1. Each question is worth 10 points on the 1st try and 5 points on the 2nd try.\n"
        "2. If you get a question wrong, you can try again.\n"
        "3. If the second attempt is wrong the question will be marked as wrong and you will not get any points for that question.\n"
        "4. You can quit the quiz any time in the middle of the quiz."
    ),bg="#EAF4F4",fg="#2b2640",font=(clean_FONT, 10),wraplength=400,justify="left",padx=10,pady=8,)

# ======================== Quiz Screen ========================
quiz_frame = Frame(quiz)
quiz_frame.place(x=0, y=0, width=700, height=414)
quiz_bg = Canvas(quiz_frame, width=700, height=414, highlightthickness=0)
quiz_bg.place(x=0, y=0)
bg_item = quiz_bg.create_image(0, 0, image=bgs[1], anchor="nw")

box = Frame(quiz_frame, bg="#FFF8EB", padx=24, pady=16, bd=1, relief="ridge")
box.place(x=350, y=205, anchor="center")
mode_label = Label(box, text="", fg="#4a4458", font=(Main_FONT, 18, "bold")) #to display the text of the mode selected by player
mode_label.pack(pady=(0, 2))
info_label = Label(box, text="", fg="#2b2640", font=(clean_FONT, 11, "bold"))
info_label.pack(pady=(0, 6))
q_label = Label(box, text="", fg="#2b2640", font=(clean_FONT, 24, "bold"))
q_label.pack(pady=(0, 8))
entry = Entry(box, font=(clean_FONT, 15), width=10, justify="center", bg="#FFFFFF", fg="#2b2640")
entry.pack(pady=(0, 6))
entry.bind("<Return>", check_ans)
fb_label = Label(box, text="", font=(Secondary_FONT, 19))
fb_label.pack(pady=(0, 6))
Button(box, text="Submit", command=check_ans, bg="#CDB4DB", activebackground="#BFA2DB", fg="#2b2640", font=(clean_FONT, 11, "bold"), width=13, cursor="hand2").pack(pady=(0, 6))
Button(box, text="Go Back", command=go_home, bg="#BDE0FE", activebackground="#A2D2FF", fg="#2b2640", font=(clean_FONT, 11, "bold"), width=13, cursor="hand2").pack()

# ======================== End Screen ========================
end_frame = Frame(quiz)
end_frame.place(x=0, y=0, width=700, height=414)
c_end = Canvas(end_frame, width=700, height=414, highlightthickness=0)
c_end.place(x=0, y=0)
c_end.create_image(0, 0, image=bg_main, anchor="nw")

end_box = Frame(end_frame, bg="#FFFDF7", padx=24, pady=18, bd=1, relief="ridge")
end_box.place(x=350, y=210, anchor="center")
Label(end_box, text="Quiz Finished!", bg="#FFFDF7", fg="#2b2640", font=(Main_FONT, 28, "bold")).pack(pady=(0, 4))
end_score = Label(end_box, text="", bg="#FFFDF7", fg="#2b2640", font=(clean_FONT, 14, "bold"))
end_score.pack(pady=(0, 6))
end_msg = Label(end_box, text="", bg="#FFFDF7", fg="#4a4458", font=(Secondary_FONT, 20), wraplength=340, justify="center")
end_msg.pack(pady=(0, 12))
Button(end_box, text="Play Again", command=go_home, bg="#FFD6E0", activebackground="#FFC2D1", fg="#2b2640", font=(clean_FONT, 11, "bold"), width=15, cursor="hand2").pack(pady=(0, 6))
Button(end_box, text="Go Back", command=go_home, bg="#BDE0FE", activebackground="#A2D2FF", fg="#2b2640", font=(clean_FONT, 11, "bold"), width=15, cursor="hand2").pack()
7
home_frame.tkraise()
quiz.mainloop()