from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x,player_y,speed,width,height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width,height))
        self.player_x = player_x
        self.player_y = player_y
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        win.blit(self.image, (self.rect.x,self.rect.y))
    
class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys [K_UP] and self.rect.y >5:
            self.rect.y -= self.speed
        if keys [K_DOWN] and self.rect.y <win_height - 80:
            self.rect.y += self.speed
    def update_e(self):
        keys = key.get_pressed()
        if keys [K_w] and self.rect.y >5:
            self.rect.y -= self.speed
        if keys [K_s] and self.rect.y <win_height - 80:
            self.rect.y += self.speed



back = (200,255,255)
win_width = 600
win_height =500
win = display.set_mode((win_width,win_height))
win.fill(back)
game = True
finish = False
clock = time.Clock()
FPS = 60

racket1 = Player("racket.jpeg",30,200,4,50,150)
racket2 = Player("racket.jpeg",520,200,4,50,150)
tennis_ball = GameSprite("tennis_ball.jpeg",200,200,4,50,50)

font.init()
font = font.Font(None,35)
lose1 = font.render("PLAYER1 LOSE!",True,(180,0,0))
lose2 = font.render("PLAYER2 LOSE!",True,(180,0,0))

speed_x= 3
speed_y= 3


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        win.fill(back)
        racket1.update_r()
        racket2.update_e()
        tennis_ball.rect.x += speed_x
        tennis_ball.rect.y += speed_y

        if sprite.collide_rect(racket1,tennis_ball) or sprite.collide_rect(racket2,tennis_ball):
            speed_x *= -1
            speed_y *= 1
        if tennis_ball.rect.y > win_height -50 or tennis_ball.rect.y < 0:
            speed_y *= -1 
        if tennis_ball.rect.x <0:
            finish = True
            win.blit(lose1,(200,200))
            game_over = True
        if tennis_ball.rect.x >win_width:
            finish = True
            win.blit(lose2,(200,200))
            game_over = True

        racket1.reset()
        racket2.reset()
        tennis_ball.reset()


    display.update()
    clock.tick(FPS)



