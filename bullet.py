import pygame

class Bullet:
    def __init__(self, x,y, direction):
        self.x = x
        self.y = y
        self.direction = direction # if direction = 10, bullet faces right, else = left
        if direction > 0:
            self.image = pygame.image.load("images/bullet_right.png")
        else:
            self.image = pygame.image.load("images/bullet_left.png")
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)
    
        
        
    