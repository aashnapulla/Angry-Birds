import pygame 
import sys
import os
import modules.Mainmenu as mainmenu
import modules.game as Game



# Initialize pygame
pygame.init()
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Angry Birds ")
clock = pygame.time.Clock()
BROWN = (101, 67, 33)
pygame.mixer.init()
pygame.mixer.music.load("media/sfx/main.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(loops=-1)
font = pygame.font.Font(f"media/fonts/angrybirds-regular.ttf", 64)
input_font = pygame.font.Font(f"media/fonts/angrybirds-regular.ttf", 36)
floating_texts= []


def resize_bird(path):
    img = pygame.image.load(path)
    img = pygame.transform.smoothscale(img, (27,27))
    return img

def sling(bird, player):
        if bird.drag and not bird.launched:
            left_anchor = (player.pos[0] - 10, player.pos[1])
            right_anchor = (player.pos[0] + 10, player.pos[1])
            pygame.draw.line(screen, BROWN, left_anchor, bird.pos, 5)
            pygame.draw.line(screen, BROWN, right_anchor, bird.pos, 5)
            

def projectile(screen, bird, player):
    if bird.launched or not bird.drag or bird.pos == player.pos:
        return

    dx = player.pos[0] - bird.pos[0]
    dy = player.pos[1] - bird.pos[1]
    velocity = [dx * 0.2, dy * 0.2]

    pos = list(bird.pos)
    g = 0.5
    for i in range(1, 50):  
        t = i  
        x = pos[0] + velocity[0] * t
        y = pos[1] + velocity[1] * t + 0.5 * g * (t ** 2)

        pygame.draw.circle(screen, (255, 255, 255, 0), (int(x), int(y)), 2)
    

def handle_collisions(bird, fort_blocks, player):
    for block in fort_blocks:
        if not block.alive:
            continue
            
  
        block_rect = block.rect.inflate(-4, -4)
        
        if bird.rect.colliderect(block_rect):
            dx = min(bird.rect.right - block_rect.left, 
                    block_rect.right - bird.rect.left)
            dy = min(bird.rect.bottom - block_rect.top,
                    block_rect.bottom - bird.rect.top)   
            
            if dx < dy:
                if bird.velocity[0] > 0:  
                    bird.pos[0] = block_rect.left - bird.rect.width/2
                    sound = block.damage(40 *(abs(bird.velocity[0])) / 10, bird, player)
                    
                else:  
                    bird.pos[0] = block_rect.right + bird.rect.width/2
                    sound = block.damage(40 *(abs(bird.velocity[0])) / 10, bird, player)
                bird.velocity[0] *= -0.4
            else:
                if bird.velocity[1] > 0:  
                    bird.pos[1] = block_rect.top - bird.rect.height/2
                    sound = block.damage(10 *(abs(bird.velocity[1])) / 10, bird, player)
                else:  
                    bird.pos[1] = block_rect.bottom + bird.rect.height/2
                    sound = block.damage(10 *(abs(bird.velocity[1])) / 10, bird, player)

                bird.velocity[1] *= -0.4
            
            # Damage
            block.update()
            if not block.alive:
                pygame.mixer.Channel(0).play(pygame.mixer.Sound("media/sfx/destroy.mp3"), maxtime=2000)
                pygame.mixer.Channel(0).set_volume(0.5) 
            else :
                pygame.mixer.Channel(0).play(pygame.mixer.Sound(sound), maxtime=2000)
                pygame.mixer.Channel(0).set_volume(0.5)
            bird.rect.center = [round(bird.pos[0]), round(bird.pos[1])]
            return True  
        
    return False  




initial_pos = [368,418]
initial_pos2 = [628,418]
Logo = pygame.image.load(f"media/images/backgrounds/logo.png")
Logo = pygame.transform.smoothscale(Logo, (400,120))
start = mainmenu.Button((500,400),pygame.image.load(f"media/images/buttons/start.png"))
sound = mainmenu.Sound((575,305),pygame.image.load(f"media/images/buttons/sound.png"), pygame.image.load(f"media/images/buttons/soundoff.png"))
restart = mainmenu.Button((500,300),pygame.image.load(f"media/images/buttons/restart1.png"))
play = mainmenu.Button((425,300),pygame.image.load(f"media/images/buttons/play.png"))
menu = mainmenu.Button((50,50),pygame.image.load(f"media/images/buttons/menu.png"))
Background = pygame.image.load(f"media/images/backgrounds/background3.jpg")
lvl1 = mainmenu.Button((420,300),pygame.image.load(f"media/images/buttons/level1.png"))
lvl2 = mainmenu.Button((580,300),pygame.image.load(f"media/images/buttons/level2.png"))


wind_img = pygame.image.load(f"media/images/backgrounds/wind.png")

     
catapult1 = pygame.image.load(f"media/images/catapult/catapult left.png").convert_alpha()
catapult2 = pygame.image.load(f"media/images/catapult/catapult right.PNG").convert_alpha()
catapult1 = pygame.transform.smoothscale(catapult1, (40,116))
catapult2 = pygame.transform.smoothscale(catapult2, (40,116))


woodblocks=[
    pygame.image.load(f"media/images/blocks/wood1.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/wood2.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/wood3.png").convert_alpha(),
]

stoneblocks=[
    pygame.image.load(f"media/images/blocks/stone1.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/stone2.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/stone3.png").convert_alpha(),
]

iceblocks=[
    pygame.image.load(f"media/images/blocks/ice1.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/ice2.png").convert_alpha(),
    pygame.image.load(f"media/images/blocks/ice3.png").convert_alpha(),
]


wood1 = Game.Blocks("wood",(100,485), woodblocks)
wood2 = Game.Blocks("wood",(164,421), woodblocks)
stone1 = Game.Blocks("stone",(100,421), stoneblocks)
stone2 = Game.Blocks("stone",(164,357), stoneblocks)
ice1 = Game.Blocks("ice", (164,485), iceblocks)
ice2 = Game.Blocks("ice", (100,357), iceblocks)
wood3 = Game.Blocks("wood",(100,229), woodblocks)
stone3 = Game.Blocks("stone",(100,293), stoneblocks)
ice3 = Game.Blocks("ice", (164,293), iceblocks)
stone4 = Game.Blocks("stone",(164,229), stoneblocks)
Player1_fort = [wood1,wood2,stone1,stone2,ice1, ice2, wood3, stone3, ice3, stone4]


wood5 = Game.Blocks("wood",(882,485), woodblocks)
wood6 = Game.Blocks("wood",(818,421), woodblocks)
stone5 = Game.Blocks("stone",(882,421), stoneblocks)
stone6 = Game.Blocks("stone",(818,357), stoneblocks)
ice4 = Game.Blocks("ice", (818,485), iceblocks)
ice5 = Game.Blocks("ice", (882,357), iceblocks)
wood7 = Game.Blocks("wood",(882,229), woodblocks)
stone7 = Game.Blocks("stone",(882,293), stoneblocks)
ice6 = Game.Blocks("ice", (818,293), iceblocks)
stone8 = Game.Blocks("stone",(818,229), stoneblocks)
Player2_fort = [wood5, wood6, wood7, stone5, stone6, stone7, stone8,ice5, ice4, ice6]