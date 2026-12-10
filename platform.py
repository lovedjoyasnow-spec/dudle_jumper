import pygame

class Platform(pygame.sprite.Sprite):
    def __init__(self,x,y,width=70):
        super().__init__()
        self.image = pygame.Surface((width,12))
        self.image.fill((50,50,50))
        self.rect = self.image.get_rect(topleft =(x,y))
