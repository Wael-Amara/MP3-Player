import pygame
pygame.init
pygame.mixer.init()
pygame.display.init
pygame.display.set_mode(size=(600,500))
pygame.FULLSCREEN

bg = pygame.image.load('.Png')
while True:
    pygame.display
    pygame.mixer.music.load('Fah.mp3')
    pygame.mixer.music.play()
    if pygame.mixer.music.get_busy() == True:
        pygame.time.Clock().tick(10)
    if pygame.mixer.music.get_busy() == False:
        pygame.mixer.music.load('relaxing.mp3')
        pygame.mixer.music.play()
    if pygame.mixer.music.get_busy() == False:
        pygame.mixer.music.load('relaxing2.mp3')
        pygame.mixer.music.play()