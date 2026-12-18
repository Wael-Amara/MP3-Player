import pygame
pygame.init
pygame.mixer.init()
import tkinter as tk


def music_player1():
    from PIL import Image
    im = Image.open("3.jpg")
    im.show()

    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break
def music_player2():
    from PIL import Image
    im = Image.open("2.jpg")
    im.show()
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.music.load('Allo.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break
def music_player3():
    from PIL import Image
    im = Image.open("1.jpg")
    im.show()
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.music.load('Christmas.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break
music = [music_player1, music_player2, music_player3]
count = 0
def adding_everything_together():
    while True:
        def add_one():
            global count
            count += 1
        window = tk.Tk()
        window.geometry('575x400')
        button1 = tk.Button(window, text='switch to Fah Sound', command= music_player1)
        button1.grid(row=0, column=0)
        button2 = tk.Button(window, text='switch to Arbic Music', command= music_player2)
        button2.grid(row=0, column=1)
        button3 = tk.Button(window, text='switch to Christmas Music', command= music_player3)
        button3.grid(row=0, column=2)
        button4 = tk.Button(window, text='Quit', command= quit)
        button4.grid(row=1, column=2)
        window.mainloop()
        break
adding_everything_together()