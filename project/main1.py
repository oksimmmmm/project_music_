import tkinter as tk
import pygame as pg
from tkinter import filedialog
from tkinter import messagebox

pg.mixer.init()
window = tk.Tk()


window.geometry("1350x900")
window.title("project_music_player")
window.config( background="#5D6B7C")
frame = tk.Frame(window, background="#5D6B7C")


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

    label.config(text= filepath)
    current_song = filepath
    print("ты выбрал:", filepath)
button = tk.Button(window, text= "ввыбрать файл",command= file_diolog)
button.config(border= 10,  background= "#abb6cc", font= ("Garamond", 10))
button.pack(side="top",padx= 10)


def vulem(v):
    if current_song == "":
        print('ошибка')
    else:
        pg.mixer.music.set_volume(float(v) / 100)
        pg.mixer.music.set_volume(skile.get() / 100)
skile = tk.Scale(window, orient="horizontal",from_=0, to=100, resolution=1 , command= vulem )
skile.set(50)
skile.config( background= "#abb6cc")
skile.pack(side="bottom", padx= 20,pady= 10)


label = tk.Label(frame, text="",  foreground="#BEA7C3", background="#5D6B7C")
label.config(font= ("Garamond", 20))
label.pack(padx= 10 , pady= 10)


image = tk.PhotoImage( file= "dbs-plak-şirketleri.png")
label_2 = tk.Label(window, image= image)
label_2.config(background= "#5D6B7C")
label_2.pack(padx= 5, pady= 5)


def play_music():
    if current_song != "":
        pg.mixer.music.load(current_song)
        pg.mixer.music.play()
        pg.mixer.music.set_volume(skile.get() / 100)
    else:
        messagebox.showerror("showerror", " не выбран файл ")
        print("что то не так")

button_play = tk.Button(frame, command= play_music, text= "включить") 
button_play.config(border= 30, font= ("Garamond", 20),  background= "#abb6cc")
button_play.pack(side= "left",padx= 20, anchor="center")

def pause_music():
    if current_song != "":
        # pg.mixer.music.load(current_song)
        pg.mixer.music.set_volume(skile.get() / 100)
        pg.mixer.music.pause()
        
    else:
        messagebox.showerror("showerror", " не выбран файл")
        print("что то не так")

button_pause = tk.Button(frame, command= pause_music, text= "выключить ") 
button_pause.config(border= 30, font= ("Garamond", 20), background= "#abb6cc")
button_pause.pack(side="left",padx= 10,anchor="center")


frame.pack(padx=10, pady=5)

window.mainloop()
