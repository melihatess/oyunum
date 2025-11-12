import pygame
import random

pygame.init()

genislik = 600
yukseklik = 400
ekran = pygame.display.set_mode((genislik, yukseklik))
pygame.display.set_caption("Basit Yılan Oyunu")

BEYAZ = (255, 255, 255)
SIYAH = (0, 0, 0)
YESIL = (0, 255, 0) 
KIRMIZI = (255, 0, 0) 

yilan_blok = 10 
saat = pygame.time.Clock()
yilan_hizi = 12

def yilan_ciz(yilan_listesi):
    for x_y in yilan_listesi:
        pygame.draw.rect(ekran, YESIL, [x_y[0], x_y[1], yilan_blok, yilan_blok])

def skor_goster(skor):
    font = pygame.font.SysFont(None, 25)
    yazi = font.render("Skor: " + str(skor), True, BEYAZ)
    ekran.blit(yazi, [0, 0])

def oyun_dongusu():
    oyun_bitti = False
    oyun_sonu = False

    yilan_x = genislik / 2
    yilan_y = yukseklik / 2

    delta_x = 0
    delta_y = 0

    yilan_listesi = []
    yilan_uzunlugu = 1

    yemek_x = round(random.randrange(0, genislik - yilan_blok) / 10.0) * 10.0
    yemek_y = round(random.randrange(0, yukseklik - yilan_blok) / 10.0) * 10.0

    while not oyun_bitti:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                oyun_bitti = True
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    delta_x = -yilan_blok
                    delta_y = 0
                elif event.key == pygame.K_RIGHT:
                    delta_x = yilan_blok
                    delta_y = 0
                elif event.key == pygame.K_UP:
                    delta_y = -yilan_blok
                    delta_x = 0
                elif event.key == pygame.K_DOWN:
                    delta_y = yilan_blok
                    delta_x = 0

        yilan_x += delta_x
        yilan_y += delta_y

        ekran.fill(SIYAH) 
        
        pygame.draw.rect(ekran, KIRMIZI, [yemek_x, yemek_y, yilan_blok, yilan_blok])

        yilan_kafa = [yilan_x, yilan_y]
        yilan_listesi.append(yilan_kafa)

        if len(yilan_listesi) > yilan_uzunlugu:
            del yilan_listesi[0]

        yilan_ciz(yilan_listesi)
        
        skor_goster(yilan_uzunlugu - 1)

        pygame.display.update() 

        if yilan_x == yemek_x and yilan_y == yemek_y:
            yemek_x = round(random.randrange(0, genislik - yilan_blok) / 10.0) * 10.0
            yemek_y = round(random.randrange(0, yukseklik - yilan_blok) / 10.0) * 10.0
            yilan_uzunlugu += 1 

        saat.tick(yilan_hizi)

    pygame.quit()
    quit()

oyun_dongusu()