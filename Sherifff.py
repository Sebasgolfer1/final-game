import pygame

class Sheriff:
    
    def __init__(self, x,y):
        self.x = x
        self.y = y
        self.left_image = pygame.image.load("images/Sheriff_left.png")
        self.right_image = pygame.image.load("images/Sheriff_64x64.png")
        self.image = self.left_image
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)
        
