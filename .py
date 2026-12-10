import pygame
pygame.mixer.pre_init
pygame.mixer.init
pygame.display.init
pygame.display.set_mode(size=(600,500))
bg = pygame.image.load('.Png')
while True:
    pygame.display
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play('Fah.mp3')
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)