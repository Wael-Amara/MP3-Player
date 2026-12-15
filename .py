import pygame
pygame.init
pygame.mixer.init()

while True:
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    

from PIL import Image
with Image.open("3.jpg") as im:
    im.show()
