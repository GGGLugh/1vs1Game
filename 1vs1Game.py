# -*- coding: utf-8 -*-
import sys
import pygame
from pygame.locals import *
import time

def title():
    選択=0
    BACKGROUND_IMG_PATH = "2DGame OP.png"
    pygame.init()

    pygame.mixer.music.load("town24.mp3")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.8)
    
    screen = pygame.display.set_mode((1920, 1080), FULLSCREEN)
    screen_width, screen_height = screen.get_size()

    bg = pygame.image.load(BACKGROUND_IMG_PATH).convert_alpha()

    bg = pygame.transform.scale(bg, (screen_width, screen_height))
    
    


    while True:
        
        screen.fill((0, 0, 0))  
        screen.blit(bg, (0, 0))
        
        #PONG選択
        if 選択==0:
            font = pygame.font.Font(None, 70) 
            text = font.render("-->", True, (0,0,0))
            screen.blit(text, [80,270])
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_SPACE: 
                        main1()
                    if event.key == K_s: 
                        sound_effect = pygame.mixer.Sound("決定ボタンを押す2.mp3")
                        sound_effect.play()
                        選択=1
                    
        #シューティング選択
        if 選択==1:
            font = pygame.font.Font(None, 70) 
            text = font.render("-->", True, (0,0,0))
            screen.blit(text, [38, 405])
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_SPACE: 
                        main2()
                    if event.key == K_s: 
                        sound_effect = pygame.mixer.Sound("決定ボタンを押す2.mp3")
                        sound_effect.play()
                        選択=2
                    if event.key == K_w: 
                        sound_effect = pygame.mixer.Sound("決定ボタンを押す2.mp3")
                        sound_effect.play()
                        選択=0
                        
        #「終わる」選択
        if 選択==2:
            font = pygame.font.Font(None, 70) 
            text = font.render("-->", True, (0,0,0))
            screen.blit(text, [58, 524])
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_SPACE:  
                        pygame.quit()
                        sys.exit()
                    if event.key == K_w: 
                        sound_effect = pygame.mixer.Sound("決定ボタンを押す2.mp3")
                        sound_effect.play()
                        選択=1

        pygame.display.update()

        pygame.time.wait(1)





class Bar1(pygame.sprite.Sprite):
    def __init__(self, x, y, alpha=0):
        super().__init__()
        self.image = pygame.Surface((10, 70 + 50*alpha))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def update(self, dy):
        self.rect.y += dy
        if self.rect.y < 10:
            self.rect.y = 10
        elif self.rect.y > 420:
            self.rect.y = 420
            

class Bar2(pygame.sprite.Sprite):
    def __init__(self, x, y, alpha=0):
        super().__init__()
        self.image = pygame.Surface((10, 70 + 50*alpha))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def update(self, dy):
        self.rect.y += dy
        if self.rect.y < 10:
            self.rect.y = 10
        elif self.rect.y > 420:
            self.rect.y = 420


class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y, vx, vy):
        super().__init__()
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 255, 255), (10, 10), 10)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.vx = vx
        self.vy = vy

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.y <= 10 or self.rect.y >= 457.5:
            self.vy = -self.vy

def main1():
    pygame.mixer.music.load("PONGBGM.mp3")   
    pygame.mixer.music.play(-1)
    pygame.init()
    screen = pygame.display.set_mode((640, 480), 0, 32)
    pygame.display.set_caption("PONG")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 40)

    score1, score2 = 0, 0

    
    game_level = 2
    ball_speed = 8

  
    bar1 = Bar1(10, 215)
    bar2 = Bar2(620, 215)
    ball = Ball(320, 240, ball_speed + game_level, ball_speed + game_level)
    
    all_sprites = pygame.sprite.Group()
    all_sprites.add(bar1, bar2, ball)

    bar1_dy = 0
    bar2_dy = 0
    
    first=0

    running = True  

    while running:
      
        for event in pygame.event.get():
  
            if event.type == QUIT:
                running = False


            #1Pバー
            if event.type == KEYDOWN:
                if event.key == K_w:
                    bar1_dy = -10
                elif event.key == K_s:
                    bar1_dy = 10
            if event.type == KEYUP:
                if event.key in (K_w, K_s):
                    bar1_dy = 0
            
            #2Pバー
            if event.type == KEYDOWN:
                if event.key == K_UP:
                    bar2_dy = -10
                elif event.key == K_DOWN:
                    bar2_dy = 10
            if event.type == KEYUP:
                if event.key in (K_UP, K_DOWN):
                    bar2_dy = 0
                    

        bar1.update(bar1_dy)
        bar2.update(bar2_dy)
        ball.update()
        
        # バーとボールの衝突判定と跳ね返り処理
        if pygame.sprite.collide_rect(ball, bar1) or pygame.sprite.collide_rect(ball, bar2):
            ball.vx = - ball.vx

        # スコアの加点とボールの位置をリセット
        if ball.rect.x < 5:
            score2 += 1
            ball.rect.center = (320, 240)
        elif ball.rect.x > 620:
            score1 += 1
            ball.rect.center = (320, 240)
        

        screen.fill((0, 50, 0))
        pygame.draw.aaline(screen, (255, 255, 255), (330, 5), (330, 475))
        all_sprites.draw(screen)
        screen.blit(font.render(str(score1), True, (255, 255, 255)), (250, 10))
        screen.blit(font.render(str(score2), True, (255, 255, 255)), (400, 10))
        pygame.display.update()
        if first==0:
            time.sleep(2)
            first=1
        clock.tick(30)

    
    pygame.quit()
    sys.exit()

    





pygame.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 40, 0)

PLAYER_IMG_PATH = "player.png"
PLAYER_IMG_PATH2 = "player2.png"
BACKGROUND_IMG_PATH = "宇宙.png" 

SHOOT_SOUND_PATH = "8bitショット3.mp3"
HIT_SOUND_PATH = "8bit爆発3.mp3"
CLEAR_SOUND_PATH = "8bit勝利3.mp3"
GAMEPLAY_SOUND_PATH = "PerituneMaterial_Rapid_loop.mp3"


class Player1(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(PLAYER_IMG_PATH).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (200, 550)  
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < 800:
            self.rect.x += self.speed

class Player2(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(PLAYER_IMG_PATH2).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (600, 150)  
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.right < 800:
            self.rect.x += self.speed


class Bullet1(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = -10

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()

class Bullet2(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 10

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom > 600:
            self.kill()


def main2():
    pygame.mixer.music.load(GAMEPLAY_SOUND_PATH)     
    pygame.mixer.music.play(-1)
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Space Invaders")
    font = pygame.font.SysFont(None, 45)
    BACKGROUND_IMG_PATH = "宇宙.png" 
    background = pygame.image.load(BACKGROUND_IMG_PATH).convert()
    

    all_sprites = pygame.sprite.Group()
    bullets1 = pygame.sprite.Group()
    bullets2 = pygame.sprite.Group()
    player1 = Player1()
    player2 = Player2()
    all_sprites.add(player1, player2)

    # ライフの量
    score1 = 20
    score2 = 20

   
    running = True
    game_over = False
    game_clear = False
    game_started = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and not game_over and not game_clear:
                    bullet1 = Bullet1(player1.rect.centerx, player1.rect.top)
                    all_sprites.add(bullet1)
                    bullets1.add(bullet1)

                if event.key == pygame.K_SPACE and not game_over and not game_clear:
                    bullet2 = Bullet2(player2.rect.centerx, player2.rect.bottom)
                    all_sprites.add(bullet2)
                    bullets2.add(bullet2)


        all_sprites.update()

        # 衝突判定
        for bullet in bullets1: 
            if pygame.sprite.collide_rect(bullet, player2):
                score2 -= 1
                bullet.kill()

        for bullet in bullets2:
            if pygame.sprite.collide_rect(bullet, player1):
                score1 -= 1
                bullet.kill()

        # 勝利判定
        if score2 == 0:
            game_clear = True
            winner_text = "Player 1 Downside Wins!"
        elif score1 == 0:
            game_clear = True
            winner_text = "Player 2 UPside Wins!"

        
        screen.blit(background, (0, 0))
        all_sprites.draw(screen)

        #UI
        score_text = font.render(f"Player 1 DOWNside Life: {score1}  Player 2  UPside Life: {score2}", True, WHITE)
        screen.blit(score_text, (10, 10))

      
        if game_clear:
            game_clear_text = font.render(winner_text, True, WHITE)
            screen.blit(game_clear_text, (230, 250))

        pygame.display.flip()

        # フレームレート
        pygame.time.Clock().tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    title()