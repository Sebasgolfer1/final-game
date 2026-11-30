Welcome to my game "Wild West!"
Here is a screenshot of my game!
<img width="500" height="500" alt="image" src="https://github.com/user-attachments/assets/3b2e35b3-01ce-4037-b869-d31ed0b9f94d" />


Wild West is a 2 person shooter game where the sheriff is put in a shootout with the notorious evil outlaw. Your job as the sheriff is to shoot him before he shoots you!

The outlaw can be moved using w,a,s,d for all movements and 'f' to shoot. 

The sheriff can be moved using the arrow keys and 'L' to shoot. 


Points Earned: 

Multiplayer - The sheriff is played using the arrow keys and the outlaw is played using the w,a,s,d. 4 pts

The Walls Are Hard- Bullets disappear when hitting the walls or the barrels. Players can't run through the barrels because of the colliderect function. 4 pts

Physical- p.vy +=1 and p.y += p.vy. This is gravity. Jumping uses sheriff.vy = -15. 4 pts

Looking Weak- Each players hp bar changes color when they get low hp and they lay dead when their hp = 0. 4 pts

Great Graphics- Each player has several sprites depending on the direction and if they are crouching or health. 3 pts

Keyboard King- keyboard events are used for the movements or shooting. 2 pts

Shooter- bullets are used and are shot in a straight line depending on where the player is when the fire key is pressed.  2 pts

Shifting Screens - Three loops: the intro loop ("Press Space to start!"), the game loop, and the end loop (end_surface, "Game Over!").  2 pts

Sound Blaster- gunshot.play() - plays a gunshot sound every time the gun is fired.  2 pts

Muzak - pygame.mixer.music.play(-1) plays the music over and over.  2 pts

Fancy Fonts - font = pygame.font.Font("images/Ghost Of The Wild West.ttf", size = 90)  1 pts

Additional : 

Same key, different result - The up keys for both players give a different output dependent on the state of the respective character. It either stands up or jumps. - 2 pts

Inflation - Useful for visual appeal so that the two sprites don't overlap. 
player_box= p.rect.inflate(-30,0),
barrel_box = barrel.rect.inflate(-20,0) - 2 pts

total - 34 points [please:)] 


sponsored by:
Maximus Stalker and
Zach Silao 
