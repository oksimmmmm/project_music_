import tkinter as tk
import pygame as pg
from tkinter import filedialog
from tkinter import messagebox
pg.mixer.init()
window = tk.Tk()
window.geometry("1350x900")
window.title("project_music_player")
window.config(background="#5D6B7C" )



lbel_1 = tk.Label(window, text="плеер", foreground="#BEA7C3", background="#5D6B7C")
lbel_1.config(font= ("Garamond", 20))
lbel_1.pack(padx= 10,pady=10)

current_song = ""
def file_diolog():

    global current_song
    filepath = filedialog.askopenfilename(
        title= " выберите файл",
        filetypes = [("MP3 файлы", "*.mp3")]
        
    )
    current_song = filepath
    print("ты выбрал:", filepath)
button = tk.Button(window, text= "ввыбрать файл",command= file_diolog)
button.config(border= 10,  background= "#abb6cc", font= ("Garamond", 10))
button.pack(side="top",padx= 10)



skile = tk.Scale(window, orient="horizontal")
skile.config( background= "#abb6cc")
skile.pack(side="top", padx= 5, pady= 40)


frame = tk.Frame(window, background="#5D6B7C")
frame.pack(padx=40, pady= 300)

def play_music():
    if current_song != "":
        pg.mixer.music.load(current_song)
        pg.mixer.music.play()
    else:
        messagebox.showerror("showerror", " не выбран файл ")
        print("что то не так")

button_play = tk.Button(frame, command= play_music, text= "включить") 
button_play.config(border= 30, font= ("Garamond", 20),  background= "#abb6cc")

button_play.pack(side= "left",padx= 20, anchor="center")

def pause_music():
    if current_song != "":
        pg.mixer.music.load(current_song)
        pg.mixer.music.unpause()
    else:
        messagebox.showerror("showerror", " не выбран файл")
        print("что то не так")

button_pause = tk.Button(frame, command= pause_music, text= "выключить ") 
button_pause.config(border= 30, font= ("Garamond", 20), background= "#abb6cc")


button_pause.pack(side="left",padx= 10,anchor="center")

window.mainloop()