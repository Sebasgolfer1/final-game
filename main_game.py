import pygame
import time
from Sherifff import *
from outlaw import *
from barrel import *
from bullet import *
pygame.init()
screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("Wild West")
clock = pygame.time.Clock()

ts = 80
w = ts*8
h = ts*8
size = (w,h)

pygame.mixer.init()
gunshot = pygame.mixer.Sound("images/gun.mp3")
bg = pygame.image.load("images/backgroundd.png")
pygame.mixer.music.load("images/music.mp3")
pygame.mixer.music.set_volume(0.5)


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
barrel.rect.center = (barrel.x,barrel.y)

bullets = []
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
        
    #barrel
    p.rect.center = (p.x,p.y)
    player_box= p.rect.inflate(-30,0)
    barrel_box = barrel.rect.inflate(-20,0)
    if player_box.colliderect(barrel_box):
        if p.vy>=0 and p.y < barrel.y -20:
            #stand on top of the barrel
            p.y = barrel.rect.top-27
            p.vy = 0
            p.on_ground = True
        else:
            #hits the side of the barrel
            p.x = old_x

#=-=-=-=-=-=-==-=-
#intro loop

running = True
pygame.mixer.music.play(-1)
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
    #remember where they were before they move
    sheriff_old_x = sheriff.x
    outlaw_old_x = outlaw.x
    
    events = pygame.event.get()
    for e in events:
        if e.type ==pygame.QUIT:
            running = False
#sheriff movements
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
                
            #stand up if crouching, otherwise jump   
            if e.key==pygame.K_UP:
                if sheriff.image==sheriff.crouch_right_image:  
                    sheriff.image = sheriff.right_image
                elif sheriff.image==sheriff.crouch_left_image:
                    sheriff.image = sheriff.left_image
                elif sheriff.on_ground == True:
                    sheriff.vy = -15
            #fire bullets
            if e.key == pygame.K_l:
                gunshot.play()
                #which way is he facing
                if sheriff.image ==sheriff.crouch_right_image or sheriff.image == sheriff.right_image:
                    direction = 10
                else:
                    direction = -10
                #if crouching, shoot lower
                if sheriff.image==sheriff.crouch_right_image or sheriff.image==sheriff.crouch_left_image:
                    gun_y = sheriff.y + 4
                else:
                    gun_y = sheriff.y - 8
                
                bullets.append(Bullet(sheriff.x +4*direction, gun_y, direction))#starts the bullet at the gun
            
        
##outlaw movements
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

            #w key- stand up if coruching, otherwise jump
            if e.key==pygame.K_w:
                if outlaw.image == outlaw.crouch_right_image:
                    outlaw.image = outlaw.right_image
                elif outlaw.image == outlaw.crouch_left_image:
                    outlaw.image = outlaw.left_image
                elif outlaw.on_ground == True:
                    outlaw.vy = -15
                    
            #fire bullets
            if e.key == pygame.K_f:
                gunshot.play()
                #which way is he facing
                if outlaw.image == outlaw.crouch_right_image or outlaw.image == outlaw.right_image:
                    direction = 10
                else:
                    direction = -10
                #if crouching, shoot lower
                if outlaw.image==outlaw.crouch_right_image or outlaw.image==outlaw.crouch_left_image:
                    gun_y = outlaw.y + 4
                else:
                    gun_y = outlaw.y - 8
                bullets.append(Bullet(outlaw.x +4*direction, gun_y, direction))#starts the bullet at the gun
                
                
                
    update(sheriff, sheriff_old_x)
    update(outlaw, outlaw_old_x)
    
    for b in bullets.copy():
        b.x += b.direction
        b.rect.center = (b.x, b.y)
        #remove if it goes off the screen
        if b.x<-40 or b.x>680:
            bullets.remove(b)
        #remove if it hits the barrel
        elif b.rect.colliderect(barrel.rect):
            bullets.remove(b)
        #if it hits the sheriff remove hp
        elif b.rect.colliderect(sheriff.rect):
            bullets.remove(b)
            if sheriff.hp>0:
                sheriff.hp-=1
        #if it hits the outlaw remove hp
        elif b.rect.colliderect(outlaw.rect):
            bullets.remove(b)
            if outlaw.hp>0:
                outlaw.hp-=1
    #dead images
    if sheriff.hp == 0:
        sheriff.image = sheriff.dead_image
    if outlaw.hp == 0:
        outlaw.image = outlaw.dead_image
    

    screen.blit(bg,(0,0))
    sheriff.draw(screen)
    barrel.draw(screen)
    outlaw.draw(screen)
    for b in bullets:
        b.draw(screen)
    screen.blit(sheriff.hp_images[sheriff.hp],(10,10))
    screen.blit(outlaw.hp_images[outlaw.hp],(490,10))
    

    pygame.display.flip()
    if sheriff.hp ==0 or outlaw.hp ==0:
        time.sleep(1.5)
        running = False
    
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
        
