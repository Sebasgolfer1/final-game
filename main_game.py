import pygame
from Sherifff import *
from outlaw import *
from barrel import *
pygame.init()
screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("Wild West")
clock = pygame.time.Clock()

ts = 80
w = ts*8
h = ts*8
size = (w,h)

bg = pygame.image.load("images/backgroundd.png")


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

sheriff = Sheriff(500,550)
outlaw = Outlaw(150,550)
barrel = Barrel(300,550)
barrel.rect.cetner = (barrel.x,barrel.y)
#-=-=--==--=-=-==-
#jumping
def update(p, old_x):
    p.on_ground = False
    
    #gravity
    p.vy +=1
    p.y += p.vy
    
    #creats a floor
    if p.y >= 550:
        p.y=550
        p.vy=0
        p.on_ground = True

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
            if e.key==pygame.K_DOWN and sheriff.image== sheriff.left_image:
                sheriff.image = sheriff.crouch_left_image
            
            if e.key==pygame.K_DOWN and sheriff.image== sheriff.right_image:
                sheriff.image = sheriff.crouch_right_image
                
            if e.key==pygame.K_RIGHT:
                sheriff.x+= 10
                sheriff.image = sheriff.right_image
            if e.key==pygame.K_LEFT:
                sheriff.x-= 10
                sheriff.image = sheriff.left_image
                
            if e.key==pygame.K_UP and sheriff.image==sheriff.crouch_right_image:
                sheriff.image = sheriff.right_image
                #sheriff.y-= 10
            if e.key==pygame.K_UP and sheriff.image==sheriff.crouch_left_image:
                sheriff.image = sheriff.left_image
                #sheriff.y-= 10
          #  if outlaw.image == outlaw.crouch_left_image and e.key==pygame.K_w and e.key==pygame.K_a:
               # outlaw.image = outlaw.left_image
                #outlaw.x-=10
            if e.key==pygame.K_a:
                outlaw.x-=10
                outlaw.image = outlaw.left_image
          
            if e.key==pygame.K_d:
                outlaw.x+=10
                outlaw.image = outlaw.right_image
 
            ## makes sure that the sprite faces the same way it was facing and crouches. 
            if e.key==pygame.K_s and outlaw.image== outlaw.right_image:
                outlaw.image = outlaw.crouch_right_image
                
            if e.key==pygame.K_s and outlaw.image == outlaw.left_image:
                outlaw.image = outlaw.crouch_left_image
            ##resets to facing up and facing the right way 
            if outlaw.image == outlaw.crouch_right_image and e.key==pygame.K_w:
                outlaw.image = outlaw.right_image
                
                
            if outlaw.image == outlaw.crouch_left_image and e.key==pygame.K_w:
                outlaw.image = outlaw.left_image
            

    screen.blit(bg,(0,0))
    sheriff.draw(screen)
    barrel.draw(screen)
    outlaw.draw(screen)
    
    if sheriff.rect.colliderect(barrel.rect) == True:
        sheriff = 0
    if outlaw.rect.colliderect(barrel.rect) == True:
        outlaw= 0 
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
        
