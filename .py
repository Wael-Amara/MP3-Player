import pygame
pygame.init
pygame.mixer.init()
import tkinter as tk

def music_player1():
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
def music_player2():
    pygame.mixer.music.load('Allo.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
def music_player3():
    pygame.mixer.music.load('Christmas.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

'''while True:
    window = tk.Tk()
    window.title('MP3 Player')
    window.geometry('400x300')
    button = tk.Button(window, text= 'Fah sound', command= music_player1)
    button.pack()
    window.mainloop()
    break
while True:
    window = tk.Tk()
    window.title('MP3 Player')
    window.geometry('400x300')
    button = tk.Button(window, text= 'relaxing sound 1', command= music_player2)
    button.pack()
    window.mainloop()
    break
while True:
    window = tk.Tk()
    window.title('MP3 Player')
    window.geometry('400x300')
    button = tk.Button(window, text= 'relaxing sound 2', command= music_player3)

    button.pack()
    window.mainloop()
    break
'''
while True:
    window = tk.Tk()
    window.geometry('575x400')
    button1 = tk.Button(window, text='switch to Fah Sound', command= music_player1)
    button1.grid(row=0, column=0)
    button2 = tk.Button(window, text='switch to Arbic Music', command= music_player2)
    button2.grid(row=0, column=1)
    button3 = tk.Button(window, text='switch to Christmas Music', command= music_player3)
    button3.grid(row=0, column=2)
    button4 = tk.Button(window, text='Quit', command= quit)
    button4.grid(row=0, column=3)
    window.mainloop()
    break