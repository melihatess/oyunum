import pygame
import random #tanımlamam gereken 2 ve 3müş.
from random import randint

pygame.init()


BLACK = (0, 0, 0)
BEYAZ = (255, 255, 255)
SIZE = (700, 500)

class Paddle(pygame.sprite.Sprite):
    
    def __init__(self, color, width, height):
        super().__init__()
        
        self.image = pygame.Surface([width, height])
        self.image.fill(BLACK)
        self.image.set_colorkey(BLACK)
        
        pygame.draw.rect(self.image, color, [0, 0, width, height])
        
        self.rect = self.image.get_rect()
        
    def moveUp(self, pixels):
        self.rect.y -= pixels
        if self.rect.y < 0:
            self.rect.y = 0
            
    def moveDown(self, pixels):
        self.rect.y += pixels
        if self.rect.y > SIZE[1] - self.rect.height:
            self.rect.y = SIZE[1] - self.rect.height


class Ball(pygame.sprite.Sprite):
    
    def __init__(self, color, width, height):
        super().__init__()
        
        self.image = pygame.Surface([width, height])
        self.image.fill(BLACK)
        self.image.set_colorkey(BLACK)
        
        pygame.draw.rect(self.image, color, [0, 0, width, height])
        
        self.velocity = [randint(4, 8) * random.choice([1, -1]), randint(-8, 8)]
        
        self.rect = self.image.get_rect()
        
    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]
            
    def bounce(self):
        self.velocity[0] = -self.velocity[0]
        self.velocity[1] = randint(-8, 8)


pencere = pygame.display.set_mode(SIZE)
pygame.display.set_caption("PONG")

paddleA = Paddle(BEYAZ, 10, 100)
paddleA.rect.x = 20
paddleA.rect.y = 200

paddleB = Paddle(BEYAZ, 10, 100)
paddleB.rect.x = 670
paddleB.rect.y = 200

ball = Ball(BEYAZ, 10, 10) 
ball.rect.x = 345
ball.rect.y = 245

# Sprite grubu oyundaki nesneleri tanımlar. Pedal, top gibi nesneleri tanımlamamız için kullanıyoruz.
all_sprites_list = pygame.sprite.Group()
all_sprites_list.add(paddleA)
all_sprites_list.add(paddleB)
all_sprites_list.add(ball)

carryOn = True
clock = pygame.time.Clock()

scoreA = 0
scoreB = 0
font = pygame.font.Font(None, 74)


while carryOn:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            carryOn = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_x:
                carryOn = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        paddleA.moveUp(7)
    if keys[pygame.K_s]:
        paddleA.moveDown(7)
    if keys[pygame.K_UP]:
        paddleB.moveUp(7)
    if keys[pygame.K_DOWN]:
        paddleB.moveDown(7) 

    all_sprites_list.update()

    if ball.rect.y >= 490 or ball.rect.y <= 0:
        ball.velocity[1] = -ball.velocity[1]
        
    if pygame.sprite.collide_mask(ball, paddleA) or pygame.sprite.collide_mask(ball, paddleB):
        ball.bounce()

    if ball.rect.x >= 690:
        scoreA += 1
        ball.rect.x = 345 
        ball.rect.y = 245
        ball.velocity = [randint(4, 8) * random.choice([1, -1]), randint(-8, 8)] 
        
    if ball.rect.x <= 0:
        scoreB += 1
        ball.rect.x = 345 
        ball.rect.y = 245
        ball.velocity = [randint(4, 8) * random.choice([1, -1]), randint(-8, 8)] 

    pencere.fill(BLACK)
    pygame.draw.line(pencere, BEYAZ, (349, 0), (349, 500), 5) 

    all_sprites_list.draw(pencere) 

    text = font.render(str(scoreA), 1, BEYAZ)
    pencere.blit(text, (250, 10))
    text = font.render(str(scoreB), 1, BEYAZ)
    pencere.blit(text, (420, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()