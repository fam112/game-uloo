import pygame
import random

# Inisialisasi pygame
pygame.init()
pygame.font.init()

# Ukuran layar
lebar = 600
tinggi = 400
layar = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
lebar, tinggi = layar.get_size()
pygame.display.set_caption("GAME ULOO Gondrong")

# Warna
putih = (255, 255, 255)
hitam = (0, 0, 0)
hijau = (0, 255, 0)
merah = (255, 0, 0)

# Pengaturan snake
ukuran_sneke = 10
kecepatan_sneke = 15

# Font
font = pygame.font.SysFont(None, 35)
clock = pygame.time.Clock()

def pesan(msg, warna, x, y):
    text = font.render(msg, True, warna)
    layar.blit(text, [x, y])

def gameloop():
    game_over = False
    game_close = False

    x1 = lebar / 2
    y1 = tinggi / 2
    x1_change = 0
    y1_change = 0
    sneke_list = []
    panjang_sneke = 1

    makanax = round(random.randrange(0, lebar - ukuran_sneke) / 10.0) * 10.0
    makanay = round(random.randrange(0, tinggi - ukuran_sneke) / 10.0) * 10.0

    while not game_over:
        # Kondisi game over
        while game_close:
            layar.fill(putih)
            pesan("GAME OVER! TekanQ=Keluar | TekanC=Main lagi", merah, 50, tinggi / 2)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameloop()

        # Event handler
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -ukuran_sneke
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = ukuran_sneke
                    y1_change = 0
                elif event.key == pygame.K_DOWN:
                    x1_change = 0
                    y1_change = ukuran_sneke
                elif event.key == pygame.K_UP:
                    x1_change = 0
                    y1_change = -ukuran_sneke

        # Update posisi snake
        x1 += x1_change
        y1 += y1_change

        # Jika kena tembok -> game over
        if x1 >= lebar or x1 < 0 or y1 >= tinggi or y1 < 0:
            game_close = True

        # Tampilan
        layar.fill(putih)
        pygame.draw.rect(layar, merah, [makanax, makanay, ukuran_sneke, ukuran_sneke])

        sneke_hand = []
        sneke_hand.append(x1)
        sneke_hand.append(y1)
        sneke_list.append(sneke_hand)

        if len(sneke_list) > panjang_sneke:
            del sneke_list[0]

        # Jika badan menabrak diri sendiri
        for x in sneke_list[:-1]:
            if x == sneke_hand:
                game_close = True

        # Gambar ular
        for bagian in sneke_list:
            pygame.draw.rect(layar, hijau, [bagian[0], bagian[1], ukuran_sneke, ukuran_sneke])

        pygame.display.update()

        # Jika ular makan makanan
        if x1 == makanax and y1 == makanay:
            makanax = round(random.randrange(0, lebar - ukuran_sneke) / 10.0) * 10.0
            makanay = round(random.randrange(0, tinggi - ukuran_sneke) / 10.0) * 10.0
            panjang_sneke += 1

        clock.tick(kecepatan_sneke)

    pygame.quit()
    quit()

gameloop()
