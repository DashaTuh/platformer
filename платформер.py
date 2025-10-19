import pygame
import sys 

pygame.init()

screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width,screen_height))
bg = pygame.transform.scale(pygame.image.load('534.jpg'),(1100,900))

pygame.display.set_caption('платформер')
bg_width,bg_height = bg.get_size()


pygame.mixer.music.load('Горизонт без границ.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(1)



#x = 100
#y = 150
y_speed = 0
gravity = 0.5
jump = -10
#ground_level = 730

on_ground = True

platforms = [(0,bg_height,bg_width,10),
            (600,500,100,10),
            (700,800,150,10),
            (500,300,100,10),
            (250,200,150,10),
            (300,450,70,10),
            (700,550,100,10),
            (200,500,100,10)]



player = pygame.transform.scale(pygame.image.load('123.png'),(50,50))
player_rect = player.get_rect()
player_rect.x = 100
player_rect.y = 150

pizza = pygame.transform.scale(pygame.image.load('234.jpg'),(70,70))
pizza_rect = player.get_rect()
pizza_rect.x = 500
pizza_rect.y = 30

win = pygame.font.SysFont('Arial',40).render("Ура", True,(0,255,0))
#bg = pygame.transform.scale(pygame.image.load('534.jpg'),(1100,900))

camera = pygame.Rect(0,0,screen_width,screen_height)


running = True
finish = False 


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not finish:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_rect.x -= 3

        if keys[pygame.K_RIGHT]:
            player_rect.x += 3

        if keys[pygame.K_SPACE] and on_ground:
            y_speed = jump

        
        y_speed  += gravity
        player_rect.y += y_speed

        if y_speed != 0:
            on_ground = False


        camera.x = player_rect.x - screen_width//2
        camera.y = player_rect.y - screen_height//2

        camera.x = max(0, min(camera.x, bg_width - screen_width))
        camera.y = max(0, min(camera.y, bg_height - screen_height))

        screen.blit(bg,(-camera.x, -camera.y))
        screen.blit(player,(player_rect.x - camera.x, player_rect.y - camera.y))
        screen.blit(pizza,(pizza_rect.x - camera.x, pizza_rect.y - camera.y))

        #screen.blit(bg,(0,0))
        #pygame.draw.rect(screen,(0,255,0),player)
        #screen.blit(player,player_rect)
        #screen.blit(pizza,pizza_rect)


        




        for platform in platforms:
            platform_rect = pygame.Rect(platform)
            if player_rect.colliderect(platform_rect) and y_speed>0:
                player_rect.y = platform_rect.top - player_rect.height
                y_speed = 0
                on_ground = True

        if player_rect.colliderect(pizza_rect):
            screen.blit(win,(300,300))
            finish = True 

        for platfoorm in platforms:
            pygame.draw.rect(screen,(0,100,200),(platfoorm[0]-camera.x, platform[1]-camera.y,platform[2],platform[3]))

    pygame.display.flip()
    pygame.time.delay(20)
pygame.quit()
sys.exit()       