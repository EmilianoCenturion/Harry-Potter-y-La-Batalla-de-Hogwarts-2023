import pygame
import sqlite3
from funciones_principales import *
import csv
import sys
from configuraciones import *
from imagenes_y_sonidos import *
from jugador import Jugador
from enemigo import Enemigo
from hoja_de_sprite import HojaDeSprites
from plataformas import Plataforma
from hechizos import Hechizos
from hechizos_avanzados import HechizosAvanzados
from pociones import PocionesMagicas
from diadema import Diadema
from vacio import Vacio
from trampas import Trampas
from base_datos import * 
from jefe_final import JefeFinal

class Juego:
    def __init__(self):
        pygame.init()
        pygame.font.init()
        pygame.mixer.init()

        self.ancho, self.largo = 1400,800
        self.ventana = pygame.display.set_mode((self.ancho, self.largo))
        pygame.display.set_caption("Harry Potter y La Batalla de Hogwarts")
        self.superficie  = pygame.Surface((self.ancho, self.largo), pygame.SRCALPHA)

        # Cargar el mapa desde el archivo CSV
        self.mapa_1 = self.cargar_mapa(r"src\resources\niveles\nivel_1.csv")  # Ajusta la ruta y el nombre del archivo
        self.mapa_2 = self.cargar_mapa(r"src\resources\niveles\nivel_2.csv")  # Ajusta la ruta y el nombre del archivo
        self.mapa_3 = self.cargar_mapa(r"src\resources\niveles\nivel_3.csv")  # Ajusta la ruta y el nombre del archivo  
        
        # Ajusta el tamaño de las celdas en función de las dimensiones de la ventana
        self.ancho_celda = self.ancho // 60  # Ajusta según sea necesario
        self.largo_celda = self.largo // 32  # Ajusta según sea necesario

        self.reloj = pygame.time.Clock()
        self.en_menu_principal = True
        self.en_menu_opciones = False
        self.seleccion_de_niveles = False
        self.perdiste = False
        self.cargar_nombre = False
        self.jugando = False
        self.controles_menu = False
        self.musica_pausa = False
        self.tecla_izq_presionada = False
        self.ganaste = False
        self.ranking = False
        self.tecla_der_presionada = False
        self.volumen = 0
        self.nivel_elegido = ""
        
        self.fondo_menus = pygame.image.load(r"./src\resources\img\fondo_menu_principal.jpg")
        self.fondo_menus = pygame.transform.scale(self.fondo_menus, resolucion_de_pantalla)
    
        self.fondo_menu_perdiste = pygame.image.load(r"./src\resources\img\imagen_fondo_perdiste.jpg")
        self.fondo_menu_perdiste = pygame.transform.scale(self.fondo_menu_perdiste, resolucion_de_pantalla)
    
        self.ravenclaw = pygame.image.load(r"./src\resources\img\Ravenclaw.jpg").convert_alpha()
        self.ravenclaw = pygame.transform.scale(self.ravenclaw, (250,250))
    
        self.gryffindor = pygame.image.load(r"./src\resources\img\Gryffindor.png").convert_alpha()
        self.gryffindor = pygame.transform.scale(self.gryffindor, (260,250))
    
        self.hufflepuff = pygame.image.load(r"./src\resources\img\Hufflepuff.jpg").convert_alpha()
        self.hufflepuff = pygame.transform.scale(self.hufflepuff, (250,250))
    
        self.slytherin = pygame.image.load(r"./src\resources\img\Slytherin.jpg").convert_alpha()
        self.slytherin = pygame.transform.scale(self.slytherin, (250,250))        
           
        self.fondo_niveles = pygame.image.load(r"src\resources\img\fondo_niveles.png")
        self.fondo_niveles = pygame.transform.scale(self.fondo_niveles, resolucion_de_pantalla)
        
        self.fondo_niveles_2 = pygame.image.load(r"src\resources\img\fonfo_niveles_2.png")
        self.fondo_niveles_2 = pygame.transform.scale(self.fondo_niveles_2, resolucion_de_pantalla)
    
        self.fondo_niveles_3 = pygame.image.load(r"src\resources\img\fondo_nivel_3.jpg")
        self.fondo_niveles_3 = pygame.transform.scale(self.fondo_niveles_3, resolucion_de_pantalla)
        
        self.fondo_ganaste = pygame.image.load(r"src\resources\img\fondo_ganaste.jpg")
        self.fondo_ganaste = pygame.transform.scale(self.fondo_ganaste, resolucion_de_pantalla)
        
        self.imagen_plataforma = pygame.image.load(r"src\resources\img\imagen_plataforma.png").convert()
        self.imagen_plataforma = pygame.transform.scale(self.imagen_plataforma, (self.ancho_celda, self.largo_celda))
        
        self.imagen_plataforma_2 = pygame.image.load(r"src\resources\img\imagen_plataforma_2.png").convert()
        self.imagen_plataforma_2 = pygame.transform.scale(self.imagen_plataforma_2, (self.ancho_celda, self.largo_celda))

        self.imagen_pocion_magia = pygame.image.load(r"src\resources\img\imagen_pocion_magia.png").convert_alpha()
        self.imagen_pocion_magia = pygame.transform.scale(self.imagen_pocion_magia, (self.ancho_celda,self.largo_celda))

        self.imagen_pocion_vida = pygame.image.load(r"src\resources\img\imagen_pocion_vida.png").convert_alpha()
        self.imagen_pocion_vida = pygame.transform.scale(self.imagen_pocion_vida, (self.ancho_celda,self.largo_celda))
        
        self.ravenclaw_horrocrux = pygame.image.load(r"src\resources\img\Ravenclaw.jpg").convert_alpha()
        self.ravenclaw_horrocrux = pygame.transform.scale(self.ravenclaw_horrocrux, (self.ancho_celda, self.largo_celda))

        self.gryffindor_horrocrux = pygame.image.load(r"src\resources\img\Gryffindor.png").convert_alpha()
        self.gryffindor_horrocrux = pygame.transform.scale(self.gryffindor_horrocrux, (self.ancho_celda, self.largo_celda))
        
        self.fondo_niveles_muerte = pygame.image.load(r"src\resources\img\fonfo_niveles_muerte.png").convert()
        self.fondo_niveles_muerte = pygame.transform.scale(self.fondo_niveles_muerte, (self.ancho_celda, self.largo_celda))
        
        self.imagen_trampas = pygame.image.load(r"src\resources\img\trampas.png").convert_alpha()
        self.imagen_trampas = pygame.transform.scale(self.imagen_trampas, (self.ancho_celda, self.largo_celda))
        
        self.hechizos = pygame.sprite.Group()
        self.hechizos_enemigos = pygame.sprite.Group()
        self.hechizos_enemigos_2 = pygame.sprite.Group()
        self.enemigos = pygame.sprite.Group()
        self.plataformas = pygame.sprite.Group()
        self.sprite_jugador = pygame.sprite.Group()
        self.pociones_vida = pygame.sprite.Group()
        self.pociones_magia = pygame.sprite.Group()
        self.diadema_r = pygame.sprite.GroupSingle()
        self.horrocrux_g = pygame.sprite.GroupSingle()
        self.hechizos_jefe = pygame.sprite.Group()
        self.puntaje_nivel_1 = 0
        self.puntaje_nivel_2 = 0
        self.puntaje_nivel_3 = 0
        self.puntaje_final = 0 
        self.fuente_puntaje_vidas_magia = pygame.font.SysFont("Harry P", 50)
        self.nombre_jugador = ""
        self.disparo_enemigo = 0
        self.juega_nivel_2 = True
        self.juega_nivel_3 = True
        self.mostrar_pv = True
        self.mostrar_pv1 = True
        self.mostrar_pv2 = True
        self.pausa_juego = False
        self.jefe_final = pygame.sprite.GroupSingle()
        self.nombre_nivel_1 = ""
        self.nombre_nivel_2 = ""
        self.nombre_nivel_3 = ""
        self.enemigos_2 = pygame.sprite.Group()
        self.mostrar_pm = True
        self.mostrar_pm2 = True
        self.mostrar_pm1 = True
        self.contador_nivel_1 = 0
        self.contador_nivel_2 = 0
        self.contador_nivel_3 = 0
        self.mostrar_ddm = True
        self.mostrar_hg = True
        self.hoja_sprite_jugador = HojaDeSprites(pygame.image.load(r"src\resources\sprites\harry_gf_sprite.png").convert_alpha(), 2, 4, ANCHO_JUGADOR, LARGO_JUGADOR, ["izquierda", "derecha"])
        self.hoja_sprite_enemigo = HojaDeSprites(pygame.image.load(r"src\resources\sprites\mortifagos_sprite.png").convert_alpha(), 2, 4, ANCHO_JUGADOR, LARGO_JUGADOR, ["izquierda", "derecha"])
        self.hoja_sprite_jefe = HojaDeSprites(pygame.image.load(r"src\resources\sprites\voldemort_sprite.png").convert_alpha(), 2, 4,ANCHO_JUGADOR, LARGO_JUGADOR,["izquierda", "derecha"])
        self.jugador = Jugador([self.sprite_jugador], self.hoja_sprite_jugador)
        self.mortifago_1 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 600, 290, 60, 120) 
        self.mortifago_2 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 900, 650, 60, 120)
        self.mortifago_3 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 1100,650, 60, 120)
        self.mortifago_4 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 700, 999, 60, 120)
        self.mortifago_5 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 900, 290, 60, 120)
        self.mortifago_6 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 600, 500, 60, 120) 
        self.mortifago_7 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 1200, 700, 60, 120)
        self.mortifago_8 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 750, 900, 60, 120)
        self.mortifago_9 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 500, 650, 60, 120)
        self.mortifago_10 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo,1400, 900, 60, 120)
        self.voldemort = JefeFinal([self.jefe_final], self.hoja_sprite_jefe, 1300,600)
        self.hechizo_avanzado = HechizosAvanzados([self.hechizos], color_dorado, self.jugador.rect.center, 35,0, 0, 5)

    def cargar_mapa(self, ruta):
        #newline='' se utiliza para manejar correctamente las nuevas líneas en el archivo CSV.#
        with open(ruta, newline='') as archivo_csv:
            lector_csv = csv.reader(archivo_csv)
            mapa = []

            for fila in lector_csv:
                fila_enteros = []
                for valor in fila:
                    fila_enteros.append(int(valor))
                mapa.append(fila_enteros)

        return mapa
    
    def menu_principal(self):
        self.ventana.blit(self.fondo_menus, (0,0))
        entrada_texto = self.fuente_puntaje_vidas_magia.render(self.nombre_jugador, True, color_dorado)
        rect_entrada_texto = entrada_texto.get_rect()
        rect_entrada_texto.center = (750,320)
        
        pygame.draw.rect(self.ventana, color_negro, (400,270,700,80), 50)
        pygame.draw.rect(self.ventana, color_blanco, (400,270,700,80), 5)
        self.ventana.blit(entrada_texto, rect_entrada_texto)
        mostrar_texto(self.ventana, "Harry Potter y La Batalla de Hogwarts", 119, ((self.ancho // 2) - 6, 150), color_negro)
        mostrar_texto(self.ventana, "Harry Potter y La Batalla de Hogwarts", 119, (self.ancho //2, 150), color_dorado)
        self.boton_iniciar_juego = dibujar_boton(self.ventana, 550, 450, 400, 95, "Iniciar", 90, color_dorado, color_negro)
        self.boton_menu_opciones = dibujar_boton(self.ventana, 550, 600, 400, 95, "Ajustes", 90, color_dorado, color_negro)
        self.boton_salir_del_juego = dibujar_boton(self.ventana, 550, 750, 400, 95, "Salir del juego", 90, color_dorado, color_negro)
        self.boton_menu_ranking = dibujar_boton(self.ventana, 1090, 500, 400, 95, "Ranking", 90, color_dorado, color_negro)
    
    def menu_ranking(self):
        self.ventana.blit(self.fondo_menus, (0,0))
        mostrar_texto(self.ventana, "Top 5", 119, ((self.ancho // 2) - 6, 150), color_negro)
        mostrar_texto(self.ventana, "Top 5", 119, (self.ancho //2, 150), color_dorado)
        self.boton_volver_menu_r = dibujar_boton(self.ventana, 400, 500, 400, 95, "Volver al menu", 90, color_dorado, color_negro)
        
        datos_top5 = consultar_datos()
        for i, (nombre, score) in enumerate(datos_top5, start = 1):
            mostrar_texto(self.ventana, f"{i} {nombre} {score} puntos", 60, (ancho // 2 - 200, 200 + i * 70), color_negro)
            
    def sonidos_pausa(self):
        self.ventana.blit(self.superficie, (0,0))
        pygame.draw.rect(self.superficie, (192,192,192,255), [0,0,self.ancho, self.largo])
        self.boton_subir_volumen_pausa = dibujar_boton(self.ventana, 550, 300, 400, 95, "Subir volumen", 90, color_dorado, color_negro)
        self.boton_bajar_volumen_pausa = dibujar_boton(self.ventana, 550, 500, 400, 95, "Bajar volumen", 90, color_dorado, color_negro)
        self.boton_volver_pausa_musica = dibujar_boton(self.ventana, 450, 700, 600, 95, "Volver a las opciones", 90, color_dorado, color_negro)
    
    def menu_perdiste(self):
        self.ventana.blit(self.fondo_menu_perdiste, (0,0))
        mostrar_texto(self.ventana, "Perdiste, los mortifagos tomaron la escuela y gano Voldemort", 80, ((self.ancho // 2) - 6, 200), color_negro)
        mostrar_texto(self.ventana, "Perdiste, los mortifagos tomaron la escuela y gano Voldemort", 80, ((self.ancho // 2), 200), color_dorado)
        self.boton_intentar_otra_vez = dibujar_boton(self.ventana, 550, 500, 400, 95, "Reintentar", 90, color_dorado, color_negro)
        self.boton_volver_menu = dibujar_boton(self.ventana, 550, 700, 400, 95, "Volver al menu", 90, color_dorado, color_negro)
    
    def menu_ganaste(self):
        self.ventana.blit(self.fondo_ganaste, (0,0))
        mostrar_texto(self.ventana, "Enhorabuena, venciste a Lord Voldemort y ganaste la segunda guerra magica", 60, ((self.ancho // 2) - 6, 200), color_negro)
        mostrar_texto(self.ventana, "Enhorabuena, venciste a Lord Voldemort y ganaste la segunda guerra magica", 60, ((self.ancho // 2), 200), color_dorado)
        mostrar_texto(self.ventana, f"Tu puntaje final es de un total de {self.puntaje_final} puntos ", 60, ((self.ancho // 2),400), color_negro)
        self.boton_jugar_de_nuevo = dibujar_boton(self.ventana, 550, 500, 400, 95, "Jugar de nuevo", 90, color_dorado, color_negro)
        self.boton_volver_menu_ganaste = dibujar_boton(self.ventana, 550, 700, 400, 95, "Volver al menu", 90, color_dorado, color_negro)
        
    def pausa(self):
        self.ventana.blit(self.superficie, (0,0))
        pygame.draw.rect(self.superficie, (192,192,192,255), [0,0,self.ancho, self.largo])
        self.boton_controles = dibujar_boton(self.ventana, 900, 300, 400, 95, "Controles", 90, color_dorado, color_negro)
        self.boton_musica = dibujar_boton(self.ventana, 200, 300, 400, 95, "Musica", 90, color_dorado, color_negro)
        self.boton_reiniciar_nivel = dibujar_boton(self.ventana, 200, 600, 400, 95, "Reiniciar nivel ", 90, color_dorado, color_negro)
        self.boton_salir = dibujar_boton(self.ventana, 900, 600, 400, 95, "Salir del juego", 90, color_dorado, color_negro)

    def controles(self):
        self.ventana.blit(self.superficie, (0,0))
        pygame.draw.rect(self.superficie, (192,192,192,255), [0,0,self.ancho, self.largo])
        mostrar_texto(self.ventana, "Ataque", 90, (self.ancho // 2, 50), color_negro)
        mostrar_texto(self.ventana, "E para lanzar un hechizo expelliarmus", 80, (self.ancho // 2 - 6, 150), color_negro)
        mostrar_texto(self.ventana, "Cubrirse", 80, (self.ancho // 2, 250), color_negro)
        mostrar_texto(self.ventana, "W para protegerse con un encantamiento protego", 80, (self.ancho // 2 , 330), color_negro)
        mostrar_texto(self.ventana, "Movimiento ", 80, (self.ancho // 2 , 440), color_negro)
        mostrar_texto(self.ventana, "Flecha izquierda", 80, (self.ancho // 2, 550), color_negro)
        mostrar_texto(self.ventana, "Flecha derecha", 80, (self.ancho // 2,650), color_negro)
        self.boton_volver_opciones_c = dibujar_boton(self.ventana, 450, 720, 600, 95, "Volver a las opciones", 90, color_dorado, color_negro)
                
    def menu_opciones(self):
        self.ventana.blit(self.fondo_menus,(0,0))
        mostrar_texto(self.ventana, "Harry Potter y La Batalla de Hogwarts", 119, ((self.ancho // 2) - 6, 150), color_negro)
        mostrar_texto(self.ventana, "Harry Potter y La Batalla de Hogwarts", 119, (self.ancho //2, 150), color_dorado)
        self.boton_subir_volumen = dibujar_boton(self.ventana, 550, 300, 400, 95, "Subir volumen", 90, color_dorado, color_negro)
        self.boton_bajar_volumen = dibujar_boton(self.ventana, 550, 500, 400, 95, "Bajar volumen", 90, color_dorado, color_negro)
        self.boton_volver_al_menu = dibujar_boton(self.ventana, 550, 700, 400, 95, "Volver al menu", 90, color_dorado, color_negro)

    def seleccion_de_nivel(self):
        self.ventana.fill(color_negro)
        
        mostrar_texto(self.ventana, "En los pasillos de Hogwarts", 50, (300, 450), color_dorado)
        mostrar_texto(self.ventana, "En el bosque prohibido", 50, (self.ancho //2 + 20, 450), color_dorado)
        mostrar_texto(self.ventana, "La batalla final", 60, (1250, 450), color_dorado)
        self.boton_nivel_1 = dibujar_boton(self.ventana, 100, 500, 400, 95, "Nivel 1", 90, color_negro, color_gris)
        self.boton_nivel_2 = dibujar_boton(self.ventana, 580, 500, 400, 95, "Nivel 2", 90, color_negro, color_gris)
        self.boton_nivel_3 = dibujar_boton(self.ventana, 1050, 500, 400, 95, "Nivel 3", 90, color_negro, color_gris)
        
        
    def nivel_1(self):
        self.plataformas.empty()
        self.nombre_nivel_1 = self.nombre_jugador 
        self.ventana.blit(self.fondo_niveles,(0,0))
        self.hechizos_enemigos_2.empty()
        self.hechizos_jefe.empty()
       
        
        # se utiliza para obtener tanto el índice (y o x) como el contenido (fila) de cada fila.#
        for y, fila in enumerate(self.mapa_1):
            for x, celda in enumerate(fila):
                if celda == 63:
                        plataforma = Plataforma(x * self.ancho_celda, y * self.largo_celda, self.imagen_plataforma)
                        self.ventana.blit(self.imagen_plataforma, (x * self.ancho_celda, y * self.largo_celda))
                        self.plataformas.add(plataforma)
                elif celda == 67 and self.mostrar_pv:
                    self.pocion_vida = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_vida)
                    self.pociones_vida.add(self.pocion_vida)
                    if self.jugador.rect.colliderect(self.pocion_vida.rect):
                        self.pociones_vida.remove(self.pocion_vida)
                        self.mostrar_pv = False
                elif celda == 840 and self.mostrar_pm:
                    self.pocion_magia = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_magia)
                    self.pociones_magia.add(self.pocion_magia)
                    if self.jugador.rect.colliderect(self.pocion_magia.rect):
                        self.pociones_magia.remove(self.pocion_magia)
                        self.mostrar_pm = False
                elif celda == 317 and self.mostrar_ddm:
                    self.diadema = Diadema( x * self.ancho_celda, y * self.largo_celda, self.ravenclaw_horrocrux)
                    self.diadema_r.add(self.diadema)
                    if self.jugador.rect.colliderect(self.diadema.rect):
                        self.puntaje_nivel_1 = self.jugador.puntaje
                        self.seleccion_de_niveles = True
                        self.jugando = False
                        self.juega_nivel_2 = True
                        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
                elif celda == 60:
                    self.vacio = Vacio(x * self.ancho_celda, y * self.largo_celda, self.fondo_niveles_muerte)
                    self.ventana.blit(self.fondo_niveles_muerte,(x * self.ancho_celda, y * self.largo_celda))
                    if self.jugador.rect.colliderect(self.vacio):
                        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
                        self.jugador.vidas -= 1
               
        self.sprite_jugador.draw(self.ventana)
        self.enemigos.draw(self.ventana)
        self.hechizos.draw(self.ventana)
        self.hechizos_enemigos.draw(self.ventana)
        self.diadema_r.draw(self.ventana)
        self.pociones_magia.draw(self.ventana)
        self.pociones_vida.draw(self.ventana)
        
        if not self.pausa_juego:
           
            self.hechizos.update()    
            self.hechizos_enemigos.update()
            self.mortifago_1.update() 
            self.mortifago_2.update()
            self.mortifago_3.update()
            self.mortifago_4.update()
            self.mortifago_5.update()
        
        if not self.pausa_juego:
            self.jugador.magia += 1
        
        if self.jugador.magia >= 100:
            self.jugador.magia = 100
        
        if self.jugador.vidas <= 0:
            self.jugando = False
            self.perdiste = True
         
    def nivel_2(self):
        
        self.nombre_nivel_2 = self.nombre_nivel_1
        self.ventana.blit(self.fondo_niveles_2,(0,0))    
        self.enemigos.empty()
        self.diadema_r.empty()    
        self.hechizos_enemigos.empty()
        self.plataformas.empty()
        self.hechizos_jefe.empty()
        
        
        for y, fila in enumerate(self.mapa_2):
            for x, celda in enumerate(fila):
                if celda == 63:
                    plataforma = Plataforma(x * self.ancho_celda, y * self.largo_celda, self.imagen_plataforma_2)
                    self.ventana.blit(self.imagen_plataforma_2, (x * self.ancho_celda, y * self.largo_celda))
                    self.plataformas.add(plataforma)
                elif celda == 65 and self.mostrar_pv1:
                    self.pocion_vida = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_vida)
                    self.pociones_vida.add(self.pocion_vida)
                    if self.jugador.rect.colliderect(self.pocion_vida.rect):
                        self.pociones_vida.remove(self.pocion_vida)
                        self.mostrar_pv1 = False
                elif celda == 64 and self.mostrar_pm1:
                    self.pocion_magia = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_magia)
                    self.pociones_magia.add(self.pocion_magia)
                    if self.jugador.rect.colliderect(self.pocion_magia.rect):
                        self.pociones_magia.remove(self.pocion_magia)
                        self.puntaje_nivel_2 += self.puntaje_nivel_1
                        self.mostrar_pm1 = False
                elif celda == 67 and self.mostrar_pm2:
                    self.pocion_magia = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_magia)
                    self.pociones_magia.add(self.pocion_magia)
                    if self.jugador.rect.colliderect(self.pocion_magia.rect):
                        self.pociones_magia.remove(self.pocion_magia)
                        self.mostrar_pm2 = False
                elif celda == 66 and self.mostrar_pv2:
                    self.pocion_vida = PocionesMagicas(x * self.ancho_celda, y * self.largo_celda, self.imagen_pocion_vida)
                    self.pociones_vida.add(self.pocion_vida)
                    if self.jugador.rect.colliderect(self.pocion_vida.rect):
                        self.pociones_vida.remove(self.pocion_vida)
                        self.mostrar_pv2 = False
                elif celda == 2 and self.mostrar_hg:
                    self.horrocrux = Diadema(x * self.ancho_celda, y * self.largo_celda, self.gryffindor_horrocrux)
                    self.horrocrux_g.add(self.horrocrux)
                    if self.jugador.rect.colliderect(self.horrocrux.rect):
                        self.puntaje_nivel_2 += self.jugador.puntaje
                        self.seleccion_de_niveles = True
                        self.jugando = False
                        self.juega_nivel_3 = True
                        self.mostrar_hg = False 
                        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
                elif celda == 60:
                    self.vacio = Vacio(x * self.ancho_celda, y * self.largo_celda, self.fondo_niveles_muerte)
                    self.ventana.blit(self.fondo_niveles_muerte,(x * self.ancho_celda, y * self.largo_celda))
                    if self.jugador.rect.colliderect(self.vacio):
                        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
                        self.jugador.vidas -= 1
                elif celda == 0: 
                    self.trampas = Trampas(x * self.ancho_celda, y * self.largo_celda, self.imagen_trampas)
                    self.ventana.blit(self.imagen_trampas,(x * self.ancho_celda, y * self.largo_celda))
                    if self.jugador.rect.colliderect(self.trampas):
                        self.jugador.vidas -= 1
                        self.jugador.rect.x = -0
        
        self.pociones_magia.draw(self.ventana)
        self.pociones_vida.draw(self.ventana)
        self.sprite_jugador.draw(self.ventana)
        self.enemigos_2.draw(self.ventana)
        self.hechizos.draw(self.ventana)
        self.hechizos_enemigos_2.draw(self.ventana)
        self.horrocrux_g.draw(self.ventana)
        # self.jefe_final.update()
       
        if not self.pausa_juego:
            self.hechizos.update()    
            self.hechizos_enemigos_2.update()
            self.mortifago_6.update() 
            self.mortifago_7.update()
            self.mortifago_8.update()
            self.mortifago_9.update()
            self.mortifago_10.update()
        
        if not self.pausa_juego:
            self.jugador.magia += 1
        
        if self.jugador.magia >= 100:
            self.jugador.magia = 100
        
        if self.jugador.vidas <= 0:
            self.jugando = False
            self.perdiste = True

       
    def nivel_3(self):
        self.nombre_nivel_3 = self.nombre_nivel_2
        self.ventana.blit(self.fondo_niveles_3,(0,0))
        self.plataformas.empty()
        self.enemigos.empty()
        self.enemigos_2.empty()
        self.hechizos_enemigos.empty()
        self.hechizos_enemigos_2.empty()
        self.pociones_vida.empty()
        self.pociones_magia.empty()
        
        
        for y, fila in enumerate(self.mapa_3):
            for x, celda in enumerate(fila):
                if celda == 63:
                    plataforma = Plataforma(x * self.ancho_celda, y * self.largo_celda, self.imagen_plataforma_2)
                    self.ventana.blit(self.imagen_plataforma_2, (x * self.ancho_celda, y * self.largo_celda))
                    self.plataformas.add(plataforma)
        
        
        
        self.jefe_final.draw(self.ventana)
        self.sprite_jugador.draw(self.ventana)
        self.hechizos.draw(self.ventana)
        self.hechizos_jefe.draw(self.ventana)
        self.jefe_final.update() 
        
        if not self.pausa_juego: 
            self.hechizos.update()    
            self.hechizos_jefe.update()
            
        if not self.pausa_juego:
            self.jugador.magia += 1
        
        if self.jugador.magia >= 100:
            self.jugador.magia = 100
        
        if self.jugador.vidas <= 0:
            self.jugando = False
            self.perdiste = True
            
        if self.voldemort.vida <= 0:
            self.jugando = False
            self.ganaste = True
            self.jugador.puntaje += 5000
            self.puntaje_nivel_3 += self.jugador.puntaje
            self.puntaje_final = self.puntaje_nivel_1 + self.puntaje_nivel_2 + self.puntaje_nivel_3
            crear_y_cargar_datos(self.nombre_nivel_3,self.puntaje_final)
        texto_vida_jefe = self.fuente_puntaje_vidas_magia.render(f"Voldemort : {self.voldemort.vida}", True, color_blanco, color_negro)
        rect_texto_vida_jefe = texto_vida_jefe.get_rect() 
        
        rect_texto_vida_jefe.center = (800,30)
        
        self.ventana.blit(texto_vida_jefe, rect_texto_vida_jefe)
        
    def reiniciar_nivel_1(self):
        self.enemigos.empty()
        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
        self.mortifago_1 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 500, 290, 30, 60) 
        self.mortifago_2 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 900, 650, 30, 60)
        self.mortifago_3 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 1100,650, 30, 60)
        self.mortifago_4 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 700, 999, 30, 60)
        self.mortifago_5 = Enemigo([self.enemigos], self.hoja_sprite_enemigo, 900, 290, 30, 60)
        self.hechizo_avanzado = HechizosAvanzados([self.hechizos], color_dorado, self.jugador.rect.center, 35, 0, 0, 5)
        self.sprite_jugador.draw(self.ventana)
        self.hechizos.draw(self.ventana)
        self.hechizos_enemigos.draw(self.ventana)
        self.pociones_vida.draw(self.ventana)
        self.pociones_magia.draw(self.ventana)
        self.diadema_r.draw(self.ventana)
        self.pociones_magia.add(self.pocion_magia)
        self.pociones_vida.add(self.pocion_vida)
        self.diadema_r.add(self.diadema)
        self.mostrar_pm = True
        self.mostrar_pv = True
        self.mostrar_ddm = True
        self.jugador.vidas = 3
        self.jefe_final.empty()
        self.hechizos_jefe.empty()
        self.jugador.puntaje = 0
        
    def reiniciar_nivel_2(self):
        self.enemigos_2.empty()
        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
        self.mortifago_6 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 600, 500, 60, 120) 
        self.mortifago_7 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 1200, 700, 60, 120)
        self.mortifago_8 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 750, 900, 60, 120)
        self.mortifago_9 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo, 500, 650, 60, 120)
        self.mortifago_10 = Enemigo([self.enemigos_2], self.hoja_sprite_enemigo,1400, 900, 60, 120)
        self.hechizo_avanzado = HechizosAvanzados([self.hechizos], color_dorado, self.jugador.rect.center, 35, 0, 0, 5)
        self.sprite_jugador.draw(self.ventana)
        self.hechizos.draw(self.ventana)
        self.hechizos_enemigos_2.draw(self.ventana)
        self.pociones_vida.draw(self.ventana)
        self.pociones_magia.draw(self.ventana)
        self.diadema_r.draw(self.ventana)
        self.pociones_magia.add(self.pocion_magia)
        self.pociones_vida.add(self.pocion_vida)
        self.horrocrux_g.add(self.horrocrux)
        self.mostrar_pm1 = True
        self.mostrar_pv1 = True
        self.mostrar_pm2 = True
        self.mostrar_pv2 = True
        self.mostrar_hg = True 
        self.jugador.vidas = 3
        self.jefe_final.empty()
        self.hechizos_jefe.empty()
        self.jugador.puntaje = self.puntaje_nivel_1

    def reiniciar_nivel_3(self):
        self.jefe_final.empty()
        self.hechizos_jefe.empty()
        self.jugador.rect = self.jugador.image.get_rect(center = (20,600))
        self.jugador.puntaje = self.puntaje_nivel_2
        
    def textos(self):
        texto_score =self.fuente_puntaje_vidas_magia.render(f"Puntaje :{self.jugador.puntaje}", True, color_blanco,color_negro)
        rect_texto_score = texto_score.get_rect()

        rect_texto_score.center = (300 , 30)

        texto_vidas = self.fuente_puntaje_vidas_magia.render(f"Vidas : {self.jugador.vidas}", True, color_blanco,color_negro)
        rect_texto_vidas = texto_vidas.get_rect()

        rect_texto_vidas.center = (100, 30 )

        texto_magia = self.fuente_puntaje_vidas_magia.render(f"Magia :{self.jugador.magia}", True, color_blanco, color_negro)
        rect_texto_magia = texto_magia.get_rect()

        rect_texto_magia.center = (550, 30)
        
        self.ventana.blit(texto_magia, rect_texto_magia)
        self.ventana.blit(texto_score , rect_texto_score)
        self.ventana.blit(texto_vidas, rect_texto_vidas)
        
    def eventos_controles(self):
        for evento in pygame.event.get():
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_volver_opciones_c.collidepoint(pygame.mouse.get_pos()):
                    self.controles_menu = False
    
    def eventos_menu_principal(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.cerrar()
                if evento.key == pygame.K_RETURN:
                    pass
                elif evento.key == pygame.K_BACKSPACE:
                    self.nombre_jugador = self.nombre_jugador[:-1]
                else:
                    self.nombre_jugador += evento.unicode
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_iniciar_juego.collidepoint(pygame.mouse.get_pos()) and self.nombre_jugador != "":
                    self.seleccion_de_niveles = True
                    self.en_menu_principal = False
                elif self.boton_menu_opciones.collidepoint(pygame.mouse.get_pos()):
                    self.en_menu_opciones = True
                    self.en_menu_principal = False
                elif self.boton_salir_del_juego.collidepoint(pygame.mouse.get_pos()):
                    self.en_menu_principal = False
                elif self.boton_menu_ranking.collidepoint(pygame.mouse.get_pos()):
                    self.ranking = True
                    self.en_menu_principal = False

    def eventos_menu_perdiste(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.cerrar()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_intentar_otra_vez.collidepoint(pygame.mouse.get_pos()):
                    self.seleccion_de_niveles = True
                    self.perdiste = False
                elif self.boton_volver_menu.collidepoint(pygame.mouse.get_pos()):
                    self.en_menu_principal = True
                    self.perdiste = False  
                                 
    def eventos_menu_ganaste(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.cerrar()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_jugar_de_nuevo.collidepoint(pygame.mouse.get_pos()):
                    self.seleccion_de_niveles = True
                    self.ganaste = False
                elif self.boton_volver_menu_ganaste.collidepoint(pygame.mouse.get_pos()):
                    self.en_menu_principal = True
                    self.ganaste = False              
                     
    def eventos_seleccion_niveles(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.cerrar()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_nivel_1.collidepoint(pygame.mouse.get_pos()):
                    self.contador_nivel_1 += 1
                    self.jugando = True
                    self.seleccion_de_niveles = False
                    self.nivel_elegido = "1"
                    self.juego = Juego()
                    self.juego.nombre_nivel_1  = self.nombre_jugador
                    if self.contador_nivel_1 >= 2:
                        self.reiniciar_nivel_1()
                elif self.boton_nivel_2.collidepoint(pygame.mouse.get_pos()) and self.juega_nivel_2:
                    self.contador_nivel_2 += 1
                    self.jugando = True
                    self.seleccion_de_niveles = False
                    self.nivel_elegido = "2"
                    if self.contador_nivel_2 >= 2:
                        self.reiniciar_nivel_2()
                elif self.boton_nivel_3.collidepoint(pygame.mouse.get_pos()) and self.juega_nivel_3:
                    self.seleccion_de_niveles = False
                    self.jugando = True
                    self.seleccion_de_niveles = False
                    self.nivel_elegido = "3"
                    if self.contador_nivel_3 >= 2:
                        self.reiniciar_nivel_3()
    
    
    def eventos_juego(self):
        todos_enemigos = [self.mortifago_1, self.mortifago_2, self.mortifago_3, self.mortifago_4, self.mortifago_5,
                          self.mortifago_6, self.mortifago_7, self.mortifago_8, self.mortifago_9, self.mortifago_10]
        
        if not self.pausa_juego:
            self.disparo_enemigo += 1
            
            if self.disparo_enemigo == 30:
                for enemigo in todos_enemigos:
                    if enemigo in [self.mortifago_1, self.mortifago_2, self.mortifago_3, self.mortifago_4, self.mortifago_5]:
                        Hechizos([self.hechizos_enemigos], color_verde, 20, enemigo.rect.midleft, 20, 5,75, "izquierda")
                    else:
                        Hechizos([self.hechizos_enemigos_2], color_verde, 20, enemigo.rect.midleft, 20, 5, 75,"izquierda")
            elif self.disparo_enemigo == 85:
                
                for enemigo in todos_enemigos:
                    if enemigo in [self.mortifago_1, self.mortifago_2, self.mortifago_3, self.mortifago_4, self.mortifago_5]:
                        Hechizos([self.hechizos_enemigos], color_verde, 20, enemigo.rect.midleft, 20, 5, 75,"derecha")
                    else:
                        Hechizos([self.hechizos_enemigos_2], color_verde, 20, enemigo.rect.midleft, 20, 5, 75, "derecha")
                self.hechizos_enemigos.remove(self.ventana)    
            elif self.disparo_enemigo == 100 and self.voldemort.rect.x != 1350 and self.voldemort.rect.y != 20 : 
                Hechizos([self.hechizos_jefe], color_verde, 10, self.voldemort.rect.midleft, 40, 40, 150, "izquierda")
                self.disparo_enemigo = 0
                self.hechizos_jefe.remove(self.ventana)
            elif self.disparo_enemigo == 500 or (self.voldemort.rect.x == 1350 and self.voldemort.rect.y == 20):
                for _ in range(8):
                    HechizosAvanzados.generar_hechizo_aleatorio(self.hechizos_jefe, 5, 100)
                self.hechizos_jefe.remove(self.ventana)
            elif self.disparo_enemigo == 1000:
                self.voldemort.rect.x = 1300
                self.voldemort.rect.y =  550
                self.disparo_enemigo = 0
                
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_c:
                    print(self.nombre_jugador)
                    self.cerrar()
                if evento.key == pygame.K_ESCAPE:
                    if self.pausa_juego:
                        self.pausa_juego = False
                    else:
                        self.pausa_juego = True
                if evento.key == pygame.K_LEFT and not self.pausa_juego:
                    self.tecla_izq_presionada= True
                    self.tecla_der_presionada = False
                if evento.key == pygame.K_RIGHT and not self.pausa_juego:
                    self.tecla_der_presionada = True
                    self.tecla_izq_presionada = False
                if evento.key == pygame.K_e and self.jugador.magia >= 25 and not self.pausa_juego:
                    if self.tecla_izq_presionada:
                        Hechizos([self.hechizos], color_rojo, 20, self.jugador.rect.midright, 20, 5,75 , "izquierda")
                        self.jugador.magia -= 25
                    if self.tecla_der_presionada:
                        Hechizos([self.hechizos], color_rojo, 20, self.jugador.rect.midleft, 20, 5, 75, "derecha")
                        self.jugador.magia -= 25
                if evento.key == pygame.K_w and self.jugador.magia == 100 and not self.pausa_juego:
                    self.hechizo_avanzado = HechizosAvanzados([self.hechizos], color_dorado, self.jugador.rect.center, 35, 85, 0, 5)
                    self.jugador.magia -= 100
    
    def eventos_menu_pausa(self):
        for evento in pygame.event.get():
                
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_controles.collidepoint(pygame.mouse.get_pos()):
                    self.controles_menu = True
                elif self.boton_salir.collidepoint(pygame.mouse.get_pos()):
                   self.jugando = False
                   self.pausa_juego = False
                   self.seleccion_de_niveles = True
                elif self.boton_reiniciar_nivel.collidepoint(pygame.mouse.get_pos()):
                    if self.nivel_elegido == "1":
                        self.reiniciar_nivel_1()
                        self.pausa_juego = False
                    elif self.nivel_elegido == "2":
                        self.reiniciar_nivel_2()
                        self.pausa_juego = False
                    elif self.nivel_elegido == "3":
                        self.reiniciar_nivel_3()
                        self.pausa_juego= False
                elif self.boton_musica.collidepoint(pygame.mouse.get_pos()):
                    self.musica_pausa = True
    
    def eventos_ranking(self):
         for evento in pygame.event.get():
             if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_volver_menu_r.collidepoint(pygame.mouse.get_pos()):
                   self.ranking = False
                   self.en_menu_principal = True
                   
    def eventos_menu_musica(self):
        for evento in pygame.event.get():
             if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_subir_volumen_pausa.collidepoint(pygame.mouse.get_pos()):
                    self.volumen += 0.1
                    if self.volumen <= 1.0:
                        pygame.mixer.music.set_volume(self.volumen)
                    elif self.volumen > 1.0:
                        self.volumen = 1.0
                elif self.boton_bajar_volumen_pausa.collidepoint(pygame.mouse.get_pos()):
                    self.volumen -= 0.1
                    if self.volumen >= 0:
                        pygame.mixer.music.set_volume(self.volumen)
                    elif self.volumen < 0:
                        self.volumen = 0
                elif self.boton_volver_pausa_musica.collidepoint(pygame.mouse.get_pos()):
                    self.musica_pausa = False
                         
    def colisiones(self):
        self.jugador.verificar_colision(self.plataformas)
        self.jugador.verificar_colision_pocion_vida(self.pociones_vida)
        self.jugador.verificar_colision_pocion_magia(self.pociones_magia)
        self.jugador.verificar_colision_hechizos_enemigos(self.hechizos_enemigos)
        self.jugador.verificar_colision_hechizos_enemigos(self.hechizos_enemigos_2)
        self.jugador.verificar_colision_hechizos_enemigos(self.hechizos_jefe)
        self.hechizo_avanzado.verificar_colision_entre_hechizos_avanzados(self.hechizos_enemigos)
        self.hechizo_avanzado.verificar_colision_entre_hechizos_avanzados(self.hechizos_enemigos_2) 

        mortifagos = [self.mortifago_1, self.mortifago_2, self.mortifago_3, self.mortifago_4, self.mortifago_5,
                      self.mortifago_6, self.mortifago_7, self.mortifago_8, self.mortifago_9, self.mortifago_10]
        
        for mortifago in mortifagos:
            mortifago.verificar_colision(self.plataformas)
            mortifago.verificar_colision_hechizos(self.hechizos, self.jugador)
        
        self.voldemort.verificar_colision(self.plataformas)
        self.voldemort.verificar_colision_hechizos(self.hechizos, self.jugador)
    
    def eventos_menu_opciones(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.cerrar()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.boton_volver_al_menu.collidepoint(pygame.mouse.get_pos()):
                    self.en_menu_opciones = False
                    self.en_menu_principal = True
                elif self.boton_subir_volumen.collidepoint(pygame.mouse.get_pos()):
                    self.volumen += 0.1
                    if self.volumen <= 1.0:
                        pygame.mixer.music.set_volume(self.volumen)
                    elif self.volumen > 1.0:
                        self.volumen = 1.0
                elif self.boton_bajar_volumen.collidepoint(pygame.mouse.get_pos()):
                    self.volumen -= 0.1
                    if self.volumen >= 0:
                        pygame.mixer.music.set_volume(self.volumen)
                    elif self.volumen < 0:
                        self.volumen = 0

    def cerrar(self):
        pygame.quit()
        sys.exit()

    def actualizar(self):
        pygame.display.flip()

    def actualizar_sprites_jugador(self):
        if not self.pausa_juego:
            self.sprite_jugador.update()
        
    def ejecutar(self):
            pygame.mixer.music.set_volume(0)

            pygame.mixer.music.play(-1)
            
            while self.en_menu_principal:
                
                self.menu_principal()
            
                self.eventos_menu_principal()

                self.actualizar()

                while self.en_menu_opciones:

                    self.menu_opciones()

                    self.eventos_menu_opciones()

                    self.actualizar()            
                
                while self.ranking:
                    self.menu_ranking()
                    
                    self.eventos_ranking()
                    
                    self.actualizar()
                while self.seleccion_de_niveles:

                    self.seleccion_de_nivel()

                    self.eventos_seleccion_niveles()

                    self.actualizar()

                    while self.jugando:
                        
                        self.reloj.tick(FPS)

                        if self.nivel_elegido == "1":
                            self.nivel_1()
                        if self.nivel_elegido == "2":
                            self.nivel_2()
                        if self.nivel_elegido == "3":
                            self.nivel_3()
                        self.textos()
                        if self.pausa_juego:
                            self.eventos_menu_pausa()
                            self.pausa()
                        if self.controles_menu:
                            self.eventos_controles()
                            self.controles()
                        if self.musica_pausa:
                            self.eventos_menu_musica()
                            self.sonidos_pausa()
                        self.colisiones()
                        
                        self.actualizar_sprites_jugador()
                        
                        
                        self.eventos_juego()
                        
                    
                        
                        
                        self.actualizar()
                        
                        
                        
                    while self.perdiste:
                        
                        self.menu_perdiste()
                        
                        self.eventos_menu_perdiste()
                        
                        self.actualizar()

                    while self.ganaste:
                        self.menu_ganaste()
                        
                        self.eventos_menu_ganaste()
                        
                        self.actualizar()
            self.cerrar()

# Instancia el juego y ejecútalo
segundo_juego = Juego()
segundo_juego.ejecutar()