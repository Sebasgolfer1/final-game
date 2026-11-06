import pygame
from Sherifff import *
from outlaw import *

pygame.init()
screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("Wild West")
clock = pygame.time.Clock()

ts = 80
w = ts*8
h = ts*8
size = (w,h)

bg = pygame.image.load("images/background.png")


font = pygame.font.Font("images/Ghost Of The Wild West.ttf", size = 90)
small_font = pygame.font.Font("images/Ghost Of The Wild West.ttf", size = 50)

text_surface = font.render('Wild West!',1,(0,0,0))
text_rect = text_surface.get_rect()
text_rect.center = (w/2,h/2)

small_surface = small_font.render('Press Space to start!',1,(0,0,0))
small_rect = small_surface.get_rect()
small_rect.center = (w/2,h/2+50)

end_surface = font.render('Game Over!',1,(0,0,0))
end_rect = end_surface.get_rect()
end_rect.center = (w/2,h/2)

end_small_surface = small_font.render('Press Space to Exit!',1,(0,0,0))
end_small_rect = end_small_surface.get_rect()
end_small_rect.center = (w/2,h/2+50)

sheriff = Sheriff(500,500)
outlaw = Outlaw(150,500)

#=-=-=-=-=-=-==-=-
#intro loop

running = True
while running:
    events = pygame.event.get()
    for e in events:
        if e.type ==pygame.QUIT:
            running = False
        if e.type == pygame.KEYDOWN:
            running = False
    screen.blit(bg,(0,0))
    screen.blit(text_surface, text_rect)
    screen.blit(small_surface, small_rect)
    pygame.display.flip()
    

running = True
while running:
    events = pygame.event.get()
    for e in events:
        if e.type ==pygame.QUIT:
            running = False
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_DOWN:
                sheriff.y+= 10
            if e.key==pygame.K_RIGHT:
                sheriff.x+= 10
                sheriff.image = sheriff.right_image
            if e.key==pygame.K_LEFT:
                sheriff.x-= 10
                sheriff.image = sheriff.left_image
            if e.key==pygame.K_UP:
                sheriff.y-= 10
            if e.key==pygame.K_a:
                outlaw.x-=10
                outlaw.image = outlaw.left_image
            if e.key==pygame.K_d:
                outlaw.x+=10
                outlaw.image = outlaw.right_image
            if e.key==pygame.K_w:
                outlaw.y-=10
            if e.key==pygame.K_s:
                outlaw.y+=10
    screen.blit(bg,(0,0))
    sheriff.draw(screen)
    
    outlaw.draw(screen)
    
    if sheriff.rect.colliderect(outlaw.rect) == True:
        running = False
    pygame.display.flip()
    clock.tick(60)

running = True
while running:
    screen.blit(bg,(0,0))
    screen.blit(end_surface, end_rect)
    screen.blit(end_small_surface, end_small_rect)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type ==pygame.QUIT:
            running = False
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_SPACE:
                running = False
pygame.quit()
        
