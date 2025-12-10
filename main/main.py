import pygame
import sys
from Player import Player

pygame.init()

# Fenster Einstellungen
WIDTH, HEIGHT = 960, 540
GROUND_Y = HEIGHT - 140     # Bodenhöhe

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jumper")
clock = pygame.time.Clock()
FPS = 60

# Bilder laden
cloud1 = pygame.image.load("assets/background/cloud1.png").convert_alpha()
cloud2 = pygame.image.load("assets/background/cloud2.png").convert_alpha()

hill_large = pygame.image.load("assets/background/hill_large.png").convert_alpha()
hill_largeAlt = pygame.image.load("assets/background/hill_largeAlt.png").convert_alpha()
hill_small = pygame.image.load("assets/background/hill_small.png").convert_alpha()
hill_smallAlt = pygame.image.load("assets/background/hill_smallAlt.png").convert_alpha()

grass_top = pygame.image.load("assets/tiles/grass.png").convert_alpha()
grass_center = pygame.image.load("assets/tiles/grassCenter.png").convert_alpha()
grass_mid = pygame.image.load("assets/tiles/grassMid.png").convert_alpha()

# Bilder skalieren
cloud1 = pygame.transform.scale(cloud1, (200, 120))
cloud2 = pygame.transform.scale(cloud2, (260, 140))

hill_large = pygame.transform.scale(hill_large, (150, 150))
hill_largeAlt = pygame.transform.scale(hill_largeAlt, (150, 200))
hill_small = pygame.transform.scale(hill_small, (150, 150))
hill_smallAlt = pygame.transform.scale(hill_smallAlt, (200, 150))

grass_top = pygame.transform.scale(grass_top, (150, 40))
grass_center = pygame.transform.scale(grass_center, (150, 80))
grass_mid = pygame.transform.scale(grass_mid, (150, 80))

# Plattformen für Kollision
platforms = [
    pygame.Rect(150, HEIGHT - 290, 150, 80),
    pygame.Rect(380, HEIGHT - 360, 150, 80),
    pygame.Rect(650, HEIGHT - 300, 150, 80),
]

def draw_environment():
    screen.fill((0, 180, 255))                       # Himmel

    screen.blit(cloud1, (50, 40))                    # Wolken
    screen.blit(cloud2, (650, 60))

    screen.blit(hill_large, (100, HEIGHT - 230))     # Hügel
    screen.blit(hill_smallAlt, (350, HEIGHT - 200))
    screen.blit(hill_largeAlt, (580, HEIGHT - 230))

    for i in range(0, WIDTH, 150):                   # Boden
        screen.blit(grass_mid, (i, HEIGHT - 140))
        screen.blit(grass_center, (i, HEIGHT - 80))

    screen.blit(grass_center, (150, HEIGHT - 250))   # Plattformen
    screen.blit(grass_top, (150, HEIGHT - 290))

    screen.blit(grass_center, (380, HEIGHT - 320))
    screen.blit(grass_top, (380, HEIGHT - 360))

    screen.blit(grass_center, (650, HEIGHT - 260))
    screen.blit(grass_top, (650, HEIGHT - 300))

def main():
    player = Player(100, 100)                        # Spieler

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_environment()
        player.update(GROUND_Y, platforms)
        player.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
