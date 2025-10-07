import pygame
from configuraciones import *


try: 
    pygame.mixer.music.load(r"./src\resources\sounds\sonido_menus.mp3")
    
    sonidos_niveles = pygame.mixer.Sound(r"./src\resources\sounds\sonido_niveles.mp3")
    
    sonido_jefe_final = pygame.mixer.Sound(r"./src\resources\sounds\sonido_pelea_final.mp3")
except:
    print("Error al cargar los recursos (sonidos)")