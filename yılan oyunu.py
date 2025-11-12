import pygame
import random
import time

pygame.init()

genislik = 600
yukseklik = 400
ekran = pygame.display.set_mode((genislik, yukseklik))
pygame.display.set_caption("Yılan Oyunu")

BEYAZ = (255, 255, 255)
SIYAH = (0, 0, 0)
YESIL = (0, 255, 0)   
KIRMIZI = (255, 0, 0) 
MAVI = (0, 0, 255) 
SARI=(255,255,0)   

yilan_blok = 10      
saat = pygame.time.Clock()
yilan_hizi = 12         

font_stil = pygame.font.SysFont(None, 25)
buyuk_font_stil = pygame.font.SysFont(None, 40)

def mesaj_goster(msg, renk):
    yazi = buyuk_font_stil.render(msg, True, renk)
    ekran.blit(yazi, (genislik / 6, yukseklik / 3))

def yilan_ciz(yilan_listesi):
    for x_y in yilan_listesi:
        pygame.draw.rect(ekran, YESIL, [x_y[0], x_y[1], yilan_blok, yilan_blok])

def skor_goster(skor):
    yazi = font_stil.render("Skor: " + str(skor), True, BEYAZ)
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
        
        while oyun_sonu == True:
            ekran.fill(SARI) 
            
            mesaj_goster("Çıkış(C) / Yeniden(Y)", KIRMIZI)
            skor_goster(yilan_uzunlugu - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    oyun_bitti = True
                    oyun_sonu = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_c:
                        oyun_bitti = True
                        oyun_sonu = False
                    if event.key == pygame.K_y:
                        oyun_dongusu() 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                oyun_bitti = True
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and delta_x != yilan_blok:
                    delta_x = -yilan_blok
                    delta_y = 0
                elif event.key == pygame.K_RIGHT and delta_x != -yilan_blok:
                    delta_x = yilan_blok
                    delta_y = 0
                elif event.key == pygame.K_UP and delta_y != yilan_blok:
                    delta_y = -yilan_blok
                    delta_x = 0
                elif event.key == pygame.K_DOWN and delta_y != -yilan_blok:
                    delta_y = yilan_blok
                    delta_x = 0

        if yilan_x >= genislik or yilan_x < 0 or yilan_y >= yukseklik or yilan_y < 0:
            oyun_sonu = True

        yilan_x += delta_x
        yilan_y += delta_y

        ekran.fill(MAVI)
        
        pygame.draw.rect(ekran, KIRMIZI, [yemek_x, yemek_y, yilan_blok, yilan_blok])

        yilan_kafa = [yilan_x, yilan_y]
        yilan_listesi.append(yilan_kafa)

        if len(yilan_listesi) > yilan_uzunlugu:
            del yilan_listesi[0]

        for parca in yilan_listesi[:-1]:
            if parca == yilan_kafa:
                oyun_sonu = True
                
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