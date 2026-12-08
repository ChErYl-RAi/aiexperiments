import pygame
pygame.init()
pygame.font.init()

font = pygame.font.SysFont("Tahoma", 48)
letters="qwertyuiopasdfghjklñzxcvbnm"
screen = pygame.display.set_mode((64, 64))
for letter in letters:
    screen.fill((0,0,0))
    screen.blit(font.render(letter,False,(255,255,255)),(12,0))
    pygame.display.flip()
    pygame.image.save(screen, "dataset/"+letter+".png")