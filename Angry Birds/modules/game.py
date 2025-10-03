import pygame 
gravity = 0.5

class GameState:
    current_state = "intro"
    winner = None
    level = "1"

class Bird:
    def __init__(self, pos, img):
        self.spawnpos = pos
        self.pos = pos
        self.img = img
        self.rect = self.img.get_rect(center = self.spawnpos)
        self.move_to_sling = False
        self.drag = False
        self.launched = False
        self.velocity = [0,0]
        self.bounce_height = 0
        self.bounce_direction = -1
        self.bounce_speed = 0.5
        self.max_bounce = 4
        self.has_bounced = False

    def launch(self, wind):
        if self.launched:
            self.velocity[1] += gravity
            self.velocity[0] += wind
            self.pos[0] += self.velocity[0]
            self.pos[1] += self.velocity[1]

            
            floor_pos = 535  

            if self.pos[1] + self.img.get_height() >= floor_pos:
                self.pos[1] = floor_pos - self.img.get_height()  
                self.velocity[1] *= -0.6  

                if abs(self.velocity[1]) < 1:
                    self.velocity[1] = 0
                    self.velocity[0] *= 0.95  
            self.rect.center = self.pos
    
    def stopped(self):
        if self.launched:
            vx, vy = self.velocity
            if abs(vx) < 1 and abs(vy) < 1:
                return True
        else:
            return False
    
    def is_Clicked(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()) and (pygame.mouse.get_pressed()[0] == 1):
            return True
        else:
            return False

            

        
class Red(Bird):
    def effects(self):
        if self.launched:
            self.img = pygame.image.load("media/images/birds/redbig.png")
            self.rect = self.img.get_rect()
            self.rect.center = self.pos

class Blue(Bird):
    def __init__(self, pos, img):
        super().__init__(pos, img)
        self.split = False  

    def effects(self):
        if not self.launched or self.split:
            return
        self.split = True
        split_birds = []
        offsets = [-5, 0, 5]
        for dy in offsets:
            if dy == 0:
                continue  # Skip original
            new_bird = Blue(self.pos[:], self.img)
            new_bird.velocity = [self.velocity[0], self.velocity[1] + dy]
            new_bird.launched = True
            split_birds.append(new_bird)
        return split_birds


class Yellow(Bird):
    def effects(self):
        if self.velocity[0] > 0:
            self.velocity[0]+=15
        else:
            self.velocity[0]-=15

        if self.velocity[1] > 0:
            self.velocity[1]+=15
        else:
            self.velocity[1]-=15

class Black(Bird):
    def __init__(self, pos, img):
        super().__init__(pos, img)
        self.exploded = False  

    def effects(self, target_fort):
        self.exploded = True
        explosion_radius = 100
        explosion_power = 50
        for block in target_fort:
            if block.alive:
                distance = ((self.pos[0] - block.rect.centerx) ** 2 + 
                            (self.pos[1] - block.rect.centery) ** 2) ** 0.5
                if distance < explosion_radius:
                    block.health -= explosion_power
                    if block.health <= 0:
                        block.alive = False
                    block.update()
        sound = "media/sfx/explosion.mp3"
        self.velocity = [0,0]
        return sound

        
class Player:
    def __init__(self, number, pos, name=""):
        self.name = name
        self.pos = pos
        self.number = number
        self.birds = [] 
        self.original_birds = []  
        self.score = 0

class Blocks():
    def __init__(self, type,  pos, images):
        self.type = type
        self.pos = pos
        self.images = images
        self.img = images[0]
        self.health = 100
        self.alive = True
        self.rect = self.img.get_rect(center = self.pos)

    def damage(self, damage, bird, player):
        multiplier = 1
        sound = "media/sfx/normal hit.mp3"
        if isinstance(bird, Blue) and self.type=="ice":
            multiplier = 2
            sound = "media/sfx/damage.mp3"
        elif isinstance(bird, Yellow) and self.type == "wood" :
            multiplier = 2
            sound = "media/sfx/damage.mp3"
        elif isinstance(bird, Black) and self.type == "stone":
            multiplier = 2
            sound = "media/sfx/damage.mp3"

        self.health -= damage*multiplier
        player.score += int(damage*multiplier)
        if self.health <= 0:
            self.alive = False
        return sound
        

    def update(self):
        if self.health > 80:
            self.img = self.images[0]
        elif self.health > 60:
            self.img = self.images[1]
        elif self.health > 40:
            self.img = self.images[2]
        else:
            self.alive= False 
        self.rect = self.img.get_rect(center = self.pos)



