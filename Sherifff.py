import pygame

class Sheriff:
    
    def __init__(self, x,y):
        self.x = x
        self.y = y
        self.vy = 0
        self.on_ground= True
        self.hp = 4
        self.hp_images = [pygame.image.load("images/sheriff_hp_0.png"),
                          pygame.image.load("images/sheriff_hp_25.png"),
                          pygame.image.load("images/sheriff_hp_50.png"),
                          pygame.image.load("images/sheriff_hp_75.png"),
                          pygame.image.load("images/sheriff_hp_bar_full.png"),]
        self.left_image = pygame.image.load("images/Sheriff_left.png")
        self.right_image = pygame.image.load("images/Sheriff_64x64.png")
        self.crouch_right_image= pygame.image.load("images/sheriff_crouch_right.png")
        self.crouch_left_image= pygame.image.load("images/sheriff_crouch_left.png")
        self.dead_image = pygame.image.load("images/sheriff_dead.png")
        self.image = self.left_image
        self.rect = self.image.get_rect()
        
    def draw(self,screen):
        self.rect.center = (self.x,self.y)
        screen.blit(self.image,self.rect)
        
