import pygame

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 50)
        self.vel_y = 0                           # Vertikale Geschwindigkeit
        self.speed = 5                           # Laufgeschwindigkeit
        self.jump = -15                    # Sprung
        self.on_ground = False

      #Bewegungen
    def handle_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed            # Bewegung nach links
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed            # Bewegung nach rechts

        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = self.jump        # Sprung starten
            self.on_ground = False

    def apply_gravity(self):
        self.vel_y += 1                          # Gravitation nach unten
        self.rect.y += self.vel_y                # Auf die Position anwenden

   #Prüft die Kollision mit dem Boden
    def collide_with_ground(self, ground_y):
        if self.rect.bottom >= ground_y:
            self.rect.bottom = ground_y
            self.vel_y = 0
            self.on_ground = True

    def update(self, ground_y, platforms):
        self.handle_input()
        self.apply_gravity()

        self.collide_with_ground(ground_y)
        self.collide_with_platforms(platforms)

    # Prüft die Kollision mit den PLatformen
    def collide_with_platforms(self, platforms):
        for plat in platforms:
            if self.rect.colliderect(plat):

                # Spieler trifft Plattform VON OBEN
                if self.vel_y > 0 and self.rect.bottom <= plat.bottom:
                    self.rect.bottom = plat.top
                    self.vel_y = 0
                    self.on_ground = True

    def draw(self, surface):
        pygame.draw.rect(surface, (0, 0, 0), self.rect)   # Spieler als schwarzes Rechteck zeichnen
