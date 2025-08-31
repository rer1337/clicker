from customtkinter import *
window = CTk()
score_text = CTkLabel(window, text=0)
score = 0
def click():
    global score
    score +=1
    score_text.configure(text=f'{score}')
def click1():
    global score
    score -=1
    score_text.configure(text=f'{score}')
butt = CTkButton(window, text="+", command=click, width=150, height = 200)
butt1 = CTkButton(window, text="-", command=click1, width=150, height = 200)
window.title("Clicker")
window.geometry("400x400")
score_text.pack(pady=25)
butt.place(x=45, y=80)
butt1.place(x=205, y=80)
window.mainloop()