import pygame

class Sheriff:
    
    def __init__(self, x,y):
        self.x = x
        self.y = y
        self.image = pygame.Surface((80,80),pygame.SRCALPHA)
        self.sprite = pygame.image.load("images/Sheriff_left.png")
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)
        
        snsd.,sdsmd