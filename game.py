from os import write

import pygame
from pygame.examples.scroll import scroll_view

from player import Player
from platform import Platform
from random import randint
WIDTH = 400
HEIGHT = 600
FPS = 60
pygame.quit()
SCROLL_LINE = 200
class Game:
    def __init__ (self):
        pygame.init()
        pygame.display.set_caption('jumper')
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT))
        self.clock = pygame.time.Clock()
        self.words = pygame.font.SysFont('arial', 24)
        self.reset()





    def reset(self):
        self.player = Player(WIDTH // 2, HEIGHT - 60)
        self.platforms = pygame.sprite.Group()
        self.platforms.add(Platform(WIDTH // 2 - 50, HEIGHT - 20))
        self.score = 0
        self.game_over = False

        y = HEIGHT
        while y >= 0:
            y = y - randint(60,120)
            self.add_platform(y)


    def add_platform(self,y):
        x = randint(0,WIDTH - 70)
        self.platforms.add(Platform(x,y))

    def scroll(self):

        if  self.player.rect.top < SCROLL_LINE:
            coordinate = SCROLL_LINE - self.player.rect.top
            self.player.rect.y = SCROLL_LINE
            self.score += coordinate
            for platform in self.platforms:

                platform.rect.y += coordinate




    def spawn(self):
        for plafform in self.platforms:
            if plafform.rect.top > HEIGHT:
                plafform.kill()
        y = []

        for platform in self.platforms:
            y.append(platform.rect.y)

        min_y = min(y)

        while min_y >= -50:
            min_y = min_y - randint(60, 120)
            self.add_platform(min_y)


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False


        return True
    def check_collisions(self):
        '''if self.player.velocity_y > 0:

            block = pygame.sprite.spritecollide(self.player,self.platforms,False)
            if block:
                print(self.player.rect.bottom, block[0].rect.top)
            if block and self.player.rect.bottom >= block[0].rect.top :
                print(block)

                self.player.rect.bottom = block[0].rect.top
                self.player.jump()'''

        if self.player.velocity_y > 0:
            hits = pygame.sprite.spritecollide(self.player, self.platforms,False)
            for platform in hits:
                # в прошлом кадре ноги были выше платформы
                if self.player.rect.bottom - self.player.velocity_y <= platform.rect.top:
                    self.player.rect.bottom = platform.rect.top
                    self.player.jump()
                    break

    def draw_text(self,letters,font,location):
        writing = font.render(letters, True, (50, 50, 50))
        self.screen.blit(writing, location)


    def draw(self):
        self.screen.fill((135, 113, 179))
        self.screen.blit(self.player.image,self.player.rect)
        self.platforms.draw(self.screen)

        #pygame.draw.circle(self.screen, (33, 24, 135), radius=14, center=(200, self.x))
        self.draw_text(f'score:{self.score // 10}',self.words,location=(10,10))
        if self.game_over == True:
            self.screen.fill((135, 113, 179))
            self.draw_text(f'The game is over ',self.words,location=(10,100))
            self.draw_text(f'Score :{self.score} ',self.words,location=(10,200))
            self.draw_text(f'press the m to restart the game ',self.words,location=(10,300))
        pygame.display.flip()

    def update(self):
        if self.game_over == True:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_m]:
                self.reset()

            return

        self.player.update()
        self.check_collisions()

        self.scroll()
        self.spawn()
        if self.player.rect.top > HEIGHT:
            self.game_over = True


        '''self.x += -2
        if self.x <= -50 :
            self.x = HEIGHT'''

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()

a = Game()
a.run()


# перезапуск игры на м кнопку в update 


