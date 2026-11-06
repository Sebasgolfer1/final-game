import pygame

class Outlaw:
    
    def __init__(self, x,y):
        self.x = x
        self.y = y
        self.left_image =pygame.image.load("images/outlaw_64x64.png")
        self.right_image=pygame.image.load("images/outlaw_right.png")
        self.image = pygame.image.load("images/outlaw_right.png")
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)