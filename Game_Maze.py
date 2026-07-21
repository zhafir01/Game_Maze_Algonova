from pygame import *

# mengatur window
win_width = 700
win_height = 500
display.set_caption('Game Labirint!')
window = display.set_mode((win_width, win_height))
back = (121, 241, 243)

# class / blueprint
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
# class player
class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed, player_y_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)

    def update(self):
        # crash horizontal
        self.rect.x += self.x_speed
        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.x_speed > 0:
            for p in platforms_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
        elif self.x_speed < 0:
            for p in platforms_touched:
                self.rect.left = max(self.rect.left, p.rect.right)

        # crash vertical
        self.rect.y += self.y_speed
        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.y_speed > 0: # turun
            for p in platforms_touched:
                self.rect.bottom = min(self.rect.bottom, p.rect.top)
        elif self.y_speed < 0: # naik ke atas
            for p in platforms_touched:
                self.rect.top = max(self.rect.top, p.rect.bottom)

# kelas musuh
class Enemy(GameSprite):
    side = "left"
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
  
    def update(self):
        if self.rect.x <= 420:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"

        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

# class peluru
class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
  
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width + 10:
            self.kill()

# membuat objek
w1 = GameSprite('platform2.png', 180, 250, 240, 50)
w2 = GameSprite('platform2_v.png', 370, 100, 50, 400)
pacman = Player('hero.png', 5, win_height-80, 80, 80, 0, 0)
final_sprite = GameSprite('pac-1.png', 600, 400, 80, 80)

monster = Enemy('cyborg.png', 600, 150, 80, 80, 5)

# membuat grup tembok
barriers = sprite.Group()
barriers.add(w1)
barriers.add(w2)

# membuat grup monster
monsters = sprite.Group()
monsters.add(monster)

# group peluru
bullets = sprite.Group()

# program utama
run = True
finish = False

while run:
    time.delay(50)

    if not finish:
        window.fill(back)

        # menampilkan objek
        barriers.draw(window)

        pacman.draw()
        pacman.update()

        final_sprite.draw()

        # peluru
        bullets.draw(window)
        bullets.update()

        # menampilkan monster
        monsters.draw(window)
        monsters.update()

        # event ketika menang
        if sprite.collide_rect(pacman, final_sprite):
            finish = True
            img = image.load('thumb.jpg')
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))

        # kondisi ketika kalah
        if sprite.collide_rect(pacman, monster):
            finish = True
            img = image.load('game-over_1.png')
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))

        # event peluru
        sprite.groupcollide(bullets, barriers, True, False)
        sprite.groupcollide(bullets, monsters, True, True)
      
    for e in event.get():
        if e.type == QUIT:
            run = False

        # menekan tombol keyboard
        elif e.type == KEYDOWN:
            if e.key == K_UP:
                pacman.y_speed -= 5
            if e.key == K_DOWN:
                pacman.y_speed += 5
            if e.key == K_RIGHT:
                pacman.x_speed += 5
            if e.key == K_LEFT:
                pacman.x_speed -= 5

            # event menembak
            if e.key == K_SPACE:
                pacman.fire()

        # melepas tombol keyboard
        elif e.type == KEYUP:
            if e.key == K_UP:
                pacman.y_speed = 0
            if e.key == K_DOWN:
                pacman.y_speed = 0
            if e.key == K_RIGHT:
                pacman.x_speed = 0
            if e.key == K_LEFT:
                pacman.x_speed = 0
          
    display.update()