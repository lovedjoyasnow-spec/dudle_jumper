import pygame
WIDTH = 400
PLAYER_SPEED = 3
GRAVITY = 0.2
JUMP_FORCE = -8

class Player(pygame.sprite.Sprite):
    def __init__(self, x , y):
        super().__init__()
        player_image = pygame.image.load('sticker.webp').convert_alpha()
        player_image = pygame.transform.scale(player_image,(60,60))
        self.image = pygame.Surface((60,60))
        self.image.fill((135,113,179))
        self.image.blit(player_image,(0,0))
        self.rect = self.image.get_rect(midbottom = (x,y))
        self.velocity_y = 0

    def jump(self):
        self.velocity_y = JUMP_FORCE




    def update(self):
        key = pygame.key.get_pressed()

        #print(key[pygame.K_LEFT],key[pygame.K_RIGHT])
        if key[pygame.K_LEFT] == True:
            self.rect.x -= PLAYER_SPEED
        if key[pygame.K_RIGHT] == True:
            self.rect.x += PLAYER_SPEED
        if key[pygame.K_UP] == True:
            self.jump()
        #print(self.rect.left,self.rect.right)

        if self.rect.right < 0:
            self.rect.left = WIDTH
        if self.rect.left > WIDTH:
            self.rect.right = 0
        self.velocity_y = self.velocity_y + GRAVITY
        self.rect.y += self.velocity_y


'''правка прыжка
генерация платформы
цвета платформы
виды платформы'''








