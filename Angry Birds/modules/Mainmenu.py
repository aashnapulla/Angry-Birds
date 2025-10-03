import pygame 

class Button:
    def __init__(self,pos,img):
        self.pos = pos
        self.img = img
        self.rect = self.img.get_rect(center=self.pos)
    
    def is_Clicked(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()) and (pygame.mouse.get_pressed()[0] == 1):
            return True
        else:
            return False
    
class Sound():
    def __init__(self, pos, img, img2):
        self.pos = pos
        self.on_image = img
        self.off_image = img2
        self.current_img = self.on_image
        self.rect = self.current_img.get_rect(center=self.pos)
        self.status = "on"

    def is_Clicked(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()) and (pygame.mouse.get_pressed()[0] == 1):
            if self.status == "on":
                self.current_img = self.off_image
                self.rect = self.current_img.get_rect(center=self.pos)
                self.status = "off"
                return True
            elif self.status == "off":
                self.current_img = self.on_image
                self.rect = self.current_img.get_rect(center=self.pos)
                self.status = "on"
                return True
        else:
            return False
    
        

