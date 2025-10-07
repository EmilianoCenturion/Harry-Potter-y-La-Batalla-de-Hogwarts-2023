import pygame
import random
from configuraciones import *
class HechizosAvanzados(pygame.sprite.Sprite):
    def __init__(self, grupos, color, posicion_inicial, radio, duracion, velocidad, ancho):
        super().__init__(grupos)
        self.radio = radio
        self.image = pygame.Surface((2 * radio, 2 * radio), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (radio, radio), radio, ancho)
        self.rect = self.image.get_rect(center=posicion_inicial)
        self.duracion = duracion
        self.colision = 0
        self.velocidad = velocidad
        self.ancho = ancho
        
    def update(self):
        # Lógica de actualización del hechizo de protección avanzado
        self.duracion -= 1
        if self.duracion <= 0:
            self.kill()
    
        self.rect.y += self.velocidad
        
    def verificar_colision_entre_hechizos_avanzados(self, hechizos):
        colision = pygame.sprite.spritecollide(self, hechizos, False)
        for hechizo in colision:
            self.colision += 1
            hechizo.kill()
            if self.colision == 2:
                hechizo.kill()
                self.rect.x = -1000
                self.rect.y = -1000
                
    def generar_hechizo_aleatorio(grupos, velocidad, ancho):
        x = random.randint(70, 1490)
        y = random.randint(20, 50)
        velocidad = velocidad
        ancho = ancho
        color = color_verde_oscuro
        radio = 70
        duracion = 500
        return HechizosAvanzados(grupos, color, (x, y), radio, duracion, velocidad, ancho)

