import pygame
pygame.init()
pygame.font.init()

font = pygame.font.SysFont("Tahoma", 48)
letters="1234567890"
screen = pygame.display.set_mode((64, 64))
for letter in letters:
    screen.fill((255,255,255))
    screen.blit(font.render(letter,False,(0,0,0)),(12,0))
    pygame.display.flip()
    pygame.image.save(screen, "dataset/th"+letter+".png")

font = pygame.font.SysFont("Comic Sans MS", 48)
for letter in letters:
    screen.fill((255,255,255))
    screen.blit(font.render(letter,False,(0,0,0)),(12,0))
    pygame.display.flip()
    pygame.image.save(screen, "dataset/cs"+letter+".png")

font = pygame.font.SysFont("Times New Roman", 64)
for letter in letters:
    screen.fill((255,255,255))
    screen.blit(font.render(letter,False,(0,0,0)),(12,0))
    pygame.display.flip()
    pygame.image.save(screen, "dataset/tnr"+letter+".png")

font = pygame.font.SysFont("IPA Mincho", 64)
for letter in letters:
    screen.fill((255,255,255))
    screen.blit(font.render(letter,False,(0,0,0)),(12,0))
    pygame.display.flip()
    pygame.image.save(screen, "dataset/ipam"+letter+".png")