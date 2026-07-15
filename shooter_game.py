from random import randint
from pygame import *
from time import time as timer

mixer.init()
font.init()
FPS = 60
clock = time.Clock()
window = display.set_mode((700, 500))
display.set_caption('Shooter')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
font1 = font.Font(None, 80)
win = font1.render('YOU WIN', True, (255, 255, 255))
lose = font1.render('YOU LOSE', True, (180, 0, 0))
font2 = font.Font(None, 36)
score = 0
goal = 20
lost = 0
max_lost = 10
life = 3
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, player_width=80, player_height=50):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_width, player_height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < 620:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 15, 20)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.x = randint(5, 620)
            self.rect.y = 0
            lost += 1
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
player = Player('rocket.png', 290, 400, 6, 80, 100)
enemys = sprite.Group()
for i in range(1, 6):
    enemy = Enemy('ufo.png', randint(5, 620), 0, randint(1, 3), 80, 50)
    enemys.add(enemy)
asteroids = sprite.Group()
for i in range(1, 3):
    asteroid = Enemy('asteroid.png', randint(5, 620), 0, randint(1, 3), 80, 50)
    asteroids.add(asteroid)
bullets = sprite.Group()
game = True
finish = False
reload_timer = False
num_fire = 0
last_time = 0
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and not reload_timer:
                    num_fire += 1
                    fire_sound.play()
                    player.fire()
                
                if num_fire >= 5 and not reload_timer:
                    last_time = timer()
                    reload_timer = True
    if not finish:
        window.blit(background, (0, 0))
        text = font2.render('Счёт: ' + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))
        text_lose = font2.render('Пропущено: ' + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 45))
        player.update()
        enemys.update()
        asteroids.update()
        bullets.update()
        player.reset()
        enemys.draw(window)
        bullets.draw(window)
        asteroids.draw(window)
        if reload_timer:
            now_time = timer()
            if now_time - last_time < 3:
                reloader = font2.render('WAIT RELOAD...', 1, (150, 0, 0))
                window.blit(reloader, (260, 460))
            else:
                num_fire = 0
                reload_timer = False
        collides = sprite.groupcollide(enemys, bullets, True, True)
        for c in collides:
            score += 1
            enemy = Enemy('ufo.png', randint(5, 620), 0, randint(1, 3), 80, 50)
            enemys.add(enemy)
        if sprite.spritecollide(player, enemys, False) or sprite.spritecollide(player, asteroids, False):
            sprite.spritecollide(player, enemys, True)
            sprite.spritecollide(player, asteroids, True)
            life -= 1
        if life == 0 or lost >= max_lost:
            finish = True
            window.blit(lose, (200, 200))
        if score >= goal:
            finish = True
            window.blit(win, (200, 200))
        if life >= 3:
            life_color = (0, 150, 0)
        elif life == 2:
            life_color = (150, 150, 0)
        else:
            life_color = (150, 0, 0)
        text_life = font1.render(str(life), 1, life_color)
        window.blit(text_life, (650, 10))
    else:
        finish = False
        score = 0
        lost = 0
        num_fire = 0
        life = 3
        for b in bullets:
            b.kill()
        for e in enemys:
            e.kill()
        for a in asteroids:
            a.kill()
        time.delay(3000)
        for i in range(1, 6):
            enemy = Enemy('ufo.png', randint(5, 620), 0, randint(1, 3), 80, 50)
            enemys.add(enemy)
        for i in range(1, 3):
            asteroid = Enemy('asteroid.png', randint(5, 620), 0, randint(1, 3), 80, 50)
            asteroids.add(asteroid)
    display.update()
    clock.tick(FPS)