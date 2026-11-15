import pygame

class Barrel:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = pygame.image.load("images/barrel.png")
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)
 
        