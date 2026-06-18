import pygame
pygame.init()

width = 600
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("PLANET DEFENDERS!!(SUPER TUFF!!!!!)")
class defender():
    def __init__(self):
        self.speed = 8
        self.xcord = width // 2
        self.ycord = 575
        self.width = 60
        self.height = 25

    def draw(self):
        pygame.draw.rect(screen,(255, 255, 255),(self.xcord, self.ycord, self.width, self.height))

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player.xcord -= player.speed
        if keys[pygame.K_d]:
            player.xcord += player.speed
class wepon():
    def __init__(self, x):
        self.speed = 5
        self.xcord = x+27
        self.ycord = 570
        self.width = 5
        self.height = 30
    def draw(self):
        pygame.draw.rect(screen,(255, 255, 255),(self.xcord, self.ycord, self.width, self.height))
clock = pygame.time.Clock()
run = True
player = defender()
fun = False

bullets = []

while run == True:
    screen.fill((0, 0, 0))
    player.draw()
    for event in pygame.event.get():
        
        
        if event.type == pygame.QUIT:
            run = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            bullet = wepon(player.xcord)
            fun = True
            bullets.append(bullet)
        player.move()
    if fun == True:
        for i in range(len(bullets)):
            bullets[i].ycord -= 5
            bullets[i].draw()    
    
    clock.tick(60)
    pygame.display.update()

