import pygame
pygame.init
pygame.mixer.init()

def music_player1():
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
def music_player2():
    pygame.mixer.music.load('relaxing.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
def music_player3():
    pygame.mixer.music.load('relaxing2.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

while True:
    import tkinter as tk
    window = tk.Tk()
    window.title('MP3 Player')
    window.geometry('400x300')
    count = 0
    music = [music_player1, music_player2, music_player3]
    button = tk.Button(window, text= 'click to change to next song', command= music[count])
    count +=1
    if count == 4:
        count == 1
    button.pack()
    print('knkjflebnfeogn')
    window.mainloop()

    break
