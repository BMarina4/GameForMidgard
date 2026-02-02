import pygame
import sys
import json
import random

#INCIAL
pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ForMidgard")
reloj = pygame.time.Clock()

# VARIABLES
width=800
height=600
velocidad=5
TAMANYO_PLAYER = (280, 300)
x, y = 280, 300
x = max(100, min(x, width - 100))
Color_normal=(20, 20, 40)
Color_hobber=(136, 36, 43)
estado=0 # 0-menu  1-nueva_partida 2- siguir_partida  3- configuracion  
pygame.font.init()
fuente = pygame.font.SysFont("Arial", 25, bold=True)
fuentesmall = pygame.font.SysFont("Arial", 15, bold=True)
text_index = 0
last_update = pygame.time.get_ticks()
speed_text = 50  
mensaje_error = "" 
mensaje_good = "" 
tiempo_mensaje = 0 
config_abierta = False 
cuadro_config = pygame.Rect(200, 150, 400, 300) 
boton_cerrar = pygame.Rect(560, 160, 30, 30)   
nombre_usuario = ""
imagen_seleccionada = 0 
opciones_imagenes = [
    pygame.transform.scale(pygame.image.load("img/purplemage.png"), (150, 150)),
    pygame.transform.scale(pygame.image.load("img/warrior3.png"), (150, 150)),
    pygame.transform.scale(pygame.image.load("img/assassin.png"), (150, 150))  
]
rects_personajes = [
    pygame.Rect(125, 250, 150, 150),
    pygame.Rect(325, 250, 150, 150),
    pygame.Rect(525, 250, 150, 150)
]
status_abierto = False

# RECURSOS
fondo= pygame.image.load("img/fondo4.3.png")
personaje1 = pygame.image.load("img/purplemage.png")
personaje2 = pygame.image.load("img/warrior3.png")
personaje3 = pygame.image.load("img/assassin.png")
config1 = pygame.image.load("img/config.png")
afondo=pygame.image.load("img/formidgard.png")
fondo1=pygame.transform.scale(fondo, (width, height))
fondo2=pygame.transform.scale(fondo, (width, 450))
boton_config=pygame.transform.scale(config1, (50, 50))
fondo3=pygame.transform.scale(afondo, (width, height))

#BOTONES
texto_boton_NUEVA = fuentesmall.render("Nueva Partida", True, (255, 255, 255))
texto_boton_CONTINUAR = fuentesmall.render("Seguir Partida", True, (255, 255, 255))
texto_boton_ATACAR = fuentesmall.render("ATACAR", True, (255, 255, 255))
texto_boton_DEFENDER = fuentesmall.render("DEFENDER", True, (255, 255, 255))
texto_boton_STATUS = fuentesmall.render("STATUS", True, (255, 255, 255))
texto_boton_GUARDAR = fuentesmall.render("GUARDAR PARTIDA", True, (255, 255, 255))
texto_boton_EXIT = fuentesmall.render("ABANDONAR JUEGO", True, (255, 255, 255))
texto_boton_VOLVER = fuentesmall.render("VOLVER AL MENÚ", True, (255, 255, 255))
rect_boton_config = boton_config.get_rect(topleft=(730, 20))
boton_NUEVA = pygame.Rect(150, 350, 200, 60)
boton_CONTINUAR = pygame.Rect(450, 350, 200, 60)
boton_ATACAR = pygame.Rect(50, 500, 200, 60)
boton_DEFENDER = pygame.Rect(300, 500, 200, 60)
boton_STATUS = pygame.Rect(550, 500, 200, 60)
boton_GUARDAR = pygame.Rect(300, 220, 200, 50)
boton_EXIT = pygame.Rect(300, 290, 200, 50)
boton_comenzar = pygame.Rect(300, 480, 200, 50)
boton_VOLVER_MENU = pygame.Rect(300, 360, 200, 50)




#FUNCIONES
def draw_boton_ATACAR():
    pygame.draw.rect(pantalla, (20, 20, 40), boton_ATACAR)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_ATACAR, 3)
    text_rect = texto_boton_ATACAR.get_rect(center=boton_ATACAR.center)
    pantalla.blit(texto_boton_ATACAR, text_rect)
    
def draw_boton_DEFENDER():
    pygame.draw.rect(pantalla, (20, 20, 40), boton_DEFENDER)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_DEFENDER, 3)
    text_rect = texto_boton_DEFENDER.get_rect(center=boton_DEFENDER.center)
    pantalla.blit(texto_boton_DEFENDER, text_rect)

def draw_boton_STATUS():
    pygame.draw.rect(pantalla, (20, 20, 40), boton_STATUS)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_STATUS, 3)
    text_rect = texto_boton_STATUS.get_rect(center=boton_STATUS.center)
    pantalla.blit(texto_boton_STATUS, text_rect)
    
def random_dado():
    return random.randint(1,6)

def draw_villano():
    global villano,enemigo
    if villano["nombre"]=="Ultron":
        enemigo=pygame.transform.scale(pygame.image.load("img/ultron.png"), (200,300))
    elif villano["nombre"]=="Loki":
        enemigo=pygame.transform.scale(pygame.image.load("img/loki.png"), TAMANYO_PLAYER)
    elif villano["nombre"]=="Thanos":
        enemigo=pygame.transform.scale(pygame.image.load("img/thanos.png"), (230,290))
    elif villano["nombre"]=="Ronan":
        enemigo=pygame.transform.scale(pygame.image.load("img/ronan.png"), (200,305))
    elif villano["nombre"]=="Hela":
        enemigo=pygame.transform.scale(pygame.image.load("img/hela.png"), (240, 300))
    elif villano["nombre"]=="Ego":
        enemigo=pygame.transform.scale(pygame.image.load("img/ego.png"), (180,300))
    
def villano_elejido():
    global enemigo
    dado= random_dado()
    if dado==1: 
        enemigo=pygame.transform.scale(pygame.image.load("img/ultron.png"), (200,300))
        return {"nombre":"Ultron",  "nivel":10, "clase":"Robot AI", "vida":100, "fuerza":10,"vida_original":100}
    elif dado==2: 
        enemigo=pygame.transform.scale(pygame.image.load("img/loki.png"), TAMANYO_PLAYER)
        return {"nombre":"Loki",  "nivel":20, "clase":"Jötun Mago", "vida":130, "fuerza":5,"vida_original":130}
    elif dado==3: 
        enemigo=pygame.transform.scale(pygame.image.load("img/thanos.png"), (230,290))
        return {"nombre":"Thanos",  "nivel":100, "clase":"Titan", "vida":110, "fuerza":50,"vida_original":110}
    elif dado==4: 
        enemigo=pygame.transform.scale(pygame.image.load("img/ronan.png"), (240,305))
        return {"nombre":"Ronan",  "nivel":8, "clase":"Kree", "vida":100, "fuerza":8,"vida_original":100}
    elif dado==5: 
        enemigo=pygame.transform.scale(pygame.image.load("img/hela.png"), (240, 300))
        return {"nombre":"Hela",  "nivel":50, "clase":"Godness of Death", "vida":130, "fuerza":5,"vida_original":130}
    elif dado==6: 
        enemigo=pygame.transform.scale(pygame.image.load("img/ego.png"), (180,300))
        return {"nombre":"Ego",  "nivel":800, "clase":"Celestial", "vida":150, "fuerza":20,"vida_original":150}
                
def boton_nueva_partida():
    mouse_pos = pygame.mouse.get_pos()
    if boton_NUEVA.collidepoint(mouse_pos):
        color = Color_hobber
    else:
        color = Color_normal
    pygame.draw.rect(pantalla, color, boton_NUEVA)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_NUEVA, 3)
    text_rect = texto_boton_NUEVA.get_rect(center=boton_NUEVA.center)
    pantalla.blit(texto_boton_NUEVA, text_rect)
    
def boton_continuar_partida():
    mouse_pos = pygame.mouse.get_pos()
    if boton_CONTINUAR.collidepoint(mouse_pos):
        color = Color_hobber
    else:
        color = Color_normal
    pygame.draw.rect(pantalla, color, boton_CONTINUAR)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_CONTINUAR, 3)
    text_rect = texto_boton_CONTINUAR.get_rect(center=boton_CONTINUAR.center)
    pantalla.blit(texto_boton_CONTINUAR, text_rect)

def draw_boton_config():
    pantalla.blit(boton_config, rect_boton_config)
    
def cargar_heroe():
    with open("heroe.json", "r") as archivo:
        heroe = json.load(archivo)
    return heroe

def cargar_villano():
    with open("villano.json", "r") as archivo:
        villano = json.load(archivo)
    return villano

def guardar_partida():
    with open("heroe.json", "w") as archivo:
        json.dump(heroe,archivo)
    with open("villano.json", "w") as archivo:
        json.dump(villano,archivo)
        
def turno_villano():
    return random.randint(1,2)
    
def draw_config_screen():
    overlay = pygame.Surface((width, height))
    overlay.set_alpha(128)
    overlay.fill((0, 0, 0))
    pantalla.blit(overlay, (0, 0))
    
    pygame.draw.rect(pantalla, (20, 20, 40), boton_GUARDAR)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_GUARDAR, 3)

    pygame.draw.rect(pantalla, (20, 20, 40), cuadro_config) 
    pygame.draw.rect(pantalla, (255, 215, 0), cuadro_config, 3) 
    
    pygame.draw.rect(pantalla, (200, 50, 50), boton_cerrar)
    txt_x = fuente.render("X", True, (255, 255, 255))
    pantalla.blit(txt_x, (boton_cerrar.x + 5, boton_cerrar.y + 2))

    titulo = fuente.render("Configuración", True, (255, 255, 255))
    pantalla.blit(titulo, (cuadro_config.x + 110, cuadro_config.y + 20))
    
    pygame.draw.rect(pantalla, (20, 20, 40), boton_GUARDAR)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_GUARDAR, 3)
    text_rect = texto_boton_GUARDAR.get_rect(center=boton_GUARDAR.center)
    pantalla.blit(texto_boton_GUARDAR, text_rect)
    
    pygame.draw.rect(pantalla, (20, 20, 40), boton_EXIT)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_EXIT, 3)
    text_rect = texto_boton_EXIT.get_rect(center=boton_EXIT.center)
    pantalla.blit(texto_boton_EXIT, text_rect)
    
    pygame.draw.rect(pantalla, (20, 20, 40), boton_VOLVER_MENU)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_VOLVER_MENU, 3)
    text_rect = texto_boton_VOLVER.get_rect(center=boton_VOLVER_MENU.center)
    pantalla.blit(texto_boton_VOLVER, text_rect)
    
def esta_vivo(personaje):
    if personaje["vida"]>0:
        return True
    else:
        return False

def dibujar_notificaciones_good():
    global mensaje_good
    if mensaje_good:
        ahora = pygame.time.get_ticks()
        if ahora - tiempo_mensaje < 3000:
            color =  (255, 215, 0)
            txt_surface = fuente.render(mensaje_good, True, color)
            rect_txt = txt_surface.get_rect(center=(width // 2,( height // 2)-50))
            bg_rect = rect_txt.inflate(20, 10)
            pygame.draw.rect(pantalla, (20, 20, 40), bg_rect)
            pygame.draw.rect(pantalla, color, bg_rect, 2)
            pantalla.blit(txt_surface, rect_txt)
        else:
            mensaje_good = "" 


def dibujar_notificaciones_error():
    global mensaje_error
    if mensaje_error:
        ahora = pygame.time.get_ticks()
        if ahora - tiempo_mensaje < 3000:
            color =  (255, 50, 50)
            txt_surface = fuente.render(mensaje_error, True, color)
            rect_txt = txt_surface.get_rect(center=(width // 2, height // 2))
            bg_rect = rect_txt.inflate(20, 10)
            pygame.draw.rect(pantalla, (20, 20, 40), bg_rect)
            pygame.draw.rect(pantalla, color, bg_rect, 2)
            pantalla.blit(txt_surface, rect_txt)
        else:
            mensaje_error = "" 

def atacar(personaje, enemigo):
    danyo = personaje["fuerza"] + random.randint(0, 10)
    enemigo["vida"] -= danyo
    return danyo
    

def defender(personaje): 
    personaje["vida"] += 5
    if personaje["vida"] > personaje["vida_original"]:
        personaje["vida"] = personaje["vida_original"]
    
def draw_menu():
    pantalla.blit(fondo3, (0, 0))
    boton_nueva_partida()
    boton_continuar_partida()
    draw_boton_config()

                
def draw_crear_personaje():
    pantalla.fill((20, 20, 40))
    
    txt_titulo = fuente.render("Crea tu Héroe", True, (255, 255, 255))
    pantalla.blit(txt_titulo, (width // 2 - 100, 30))
    
    txt_nom_label = fuentesmall.render("Escribe tu nombre:", True, (200, 200, 200))
    pantalla.blit(txt_nom_label, (width // 2 - 70, 110))
    
    pygame.draw.rect(pantalla, (255, 215, 0), (200, 140, 400, 40), 3)
    txt_nombre = fuente.render(nombre_usuario + "|", True, (255, 215, 0))
    pantalla.blit(txt_nombre, (210, 145))
    

    for i in range(3):
        color_borde = (255, 215, 0) if imagen_seleccionada == i else (70, 70, 70)
        grosor = 4 if imagen_seleccionada == i else 1
        
        pygame.draw.rect(pantalla, color_borde, rects_personajes[i].inflate(10, 10), grosor)
        pantalla.blit(opciones_imagenes[i], rects_personajes[i])
    
    color_boton = Color_hobber if boton_comenzar.collidepoint(pygame.mouse.get_pos()) else Color_normal
    pygame.draw.rect(pantalla, color_boton, boton_comenzar)
    pygame.draw.rect(pantalla, (255, 215, 0), boton_comenzar, 3)
    txt_ready = fuentesmall.render("COMENZAR AVENTURA", True, (255, 255, 255))
    txt_rect = txt_ready.get_rect(center=boton_comenzar.center)
    pantalla.blit(txt_ready, txt_rect)

def draw_batalla():
    pantalla.fill((20, 20, 40))
    pantalla.blit(fondo2,(0,0))
    pantalla.blit(player, (50, 105))
    pantalla.blit(enemigo, (515, 95))
    draw_boton_config()
    draw_boton_ATACAR()
    draw_boton_DEFENDER()
    draw_boton_STATUS()
    
def draw_screen(n):
    if n==0:
        draw_menu()
    elif n==1:
        draw_crear_personaje()
    elif n==2:
        draw_batalla()
        
def draw_status_screen():
    
    overlay = pygame.Surface((width, height))
    overlay.set_alpha(200)
    overlay.fill((10, 10, 20))
    pantalla.blit(overlay, (0, 0))
    
    cuadro_status = pygame.Rect(100, 80, 600, 440)
    pygame.draw.rect(pantalla, (20, 20, 40), cuadro_status)
    pygame.draw.rect(pantalla, (255, 215, 0), cuadro_status, 3)

    txt_titulo = fuente.render("--- ESTADO ACTUAL ---", True, (255, 215, 0))
    pantalla.blit(txt_titulo, (width // 2 - txt_titulo.get_width() // 2, 100))

    color_h = (100, 200, 255)
    txt_nom_h = fuente.render(heroe['nombre'].upper(), True, color_h)
    pantalla.blit(txt_nom_h, (150, 160))
    
    info_h = [
        f"Nivel: {heroe['nivel']}",
        f"Clase: {heroe['clase'].capitalize()}",
        f"Ataque: {heroe['fuerza']}",
        f"Vida: {heroe['vida']}/{heroe['vida_original']}"
    ]
    
    for i, line in enumerate(info_h):
        img = fuentesmall.render(line, True, (255, 255, 255))
        pantalla.blit(img, (150, 210 + (i * 35)))

    pygame.draw.rect(pantalla, (100, 0, 0), (150, 360, 200, 15)) # Fondo barra
    ancho_vida_h = int(200 * (heroe['vida'] / heroe['vida_original']))
    pygame.draw.rect(pantalla, (0, 255, 0), (150, 360, ancho_vida_h, 15)) # Vida actual

    color_v = (255, 80, 80)
    txt_nom_v = fuente.render(villano['nombre'].upper(), True, color_v)
    pantalla.blit(txt_nom_v, (450, 160))
    
    info_v = [
        f"Nivel: {villano['nivel']}",
        f"Clase: {villano['clase']}",
        f"Ataque: {villano['fuerza']}",
        f"Vida: {villano['vida']}/{villano['vida_original']}"
    ]
    
    for i, line in enumerate(info_v):
        img = fuentesmall.render(line, True, (255, 255, 255))
        pantalla.blit(img, (450, 210 + (i * 35)))

    pygame.draw.rect(pantalla, (100, 0, 0), (450, 360, 200, 15)) 
    ancho_vida_v = int(200 * (villano['vida'] / villano['vida_original']))
    pygame.draw.rect(pantalla, (255, 0, 0), (450, 360, ancho_vida_v, 15)) 

    txt_pie = fuentesmall.render("HAZ CLIC PARA VOLVER AL COMBATE", True, (150, 150, 150))
    pantalla.blit(txt_pie, (width // 2 - txt_pie.get_width() // 2, 480))
    
    
     
def manejar_eventos():
    global status_abierto,estado,mensaje_good, mensaje_error, tiempo_mensaje, config_abierta, heroe, villano, nombre_usuario, imagen_seleccionada, player
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
       
        if estado == 1 and not config_abierta:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_BACKSPACE:
                    nombre_usuario = nombre_usuario[:-1]
                elif len(nombre_usuario) < 12:
                    if evento.unicode.isalnum() or evento.key == pygame.K_SPACE:
                        nombre_usuario += evento.unicode

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if status_abierto:
                status_abierto = False
                return
            if config_abierta:
                if boton_cerrar.collidepoint(evento.pos): 
                    config_abierta = False
                elif boton_EXIT.collidepoint(evento.pos): 
                    pygame.quit()
                    sys.exit()
                elif boton_GUARDAR.collidepoint(evento.pos): 
                    guardar_partida()
                    mensaje_good = "Partida Guardada"
                    tiempo_mensaje = pygame.time.get_ticks()      
                    config_abierta = False
                elif boton_VOLVER_MENU.collidepoint(evento.pos):
                    estado = 0            
                    config_abierta = False 
                return

            if rect_boton_config.collidepoint(evento.pos):
                config_abierta = True
                return

            if estado == 0:
                if boton_NUEVA.collidepoint(evento.pos):
                    estado = 1
                    nombre_usuario = "" 
                elif boton_CONTINUAR.collidepoint(evento.pos):
                    if not esta_vivo(heroe):
                        mensaje_error = "Héroe muerto. Crea uno nuevo."
                        tiempo_mensaje = pygame.time.get_ticks()
                    else:
                        estado = 2

            elif estado == 1: 
                for i in range(3):
                    if rects_personajes[i].collidepoint(evento.pos):
                        imagen_seleccionada = i
                if boton_comenzar.collidepoint(evento.pos):
                    if len(nombre_usuario.strip()) > 2:
                        heroe={
                        "nombre":"",
                        "nivel":1,
                        "clase":"",
                        "vida":100,
                        "fuerza":15,
                        "vida_original":100
                        }
                        heroe["nombre"] = nombre_usuario
                        clases = ["mago", "guerrero", "espia"]
                        heroe["clase"] = clases[imagen_seleccionada]
                        if heroe["clase"]=="mago":
                            heroe["vida"]=120
                            heroe["vida_original"]=120
                        elif heroe["clase"]=="guerrero":
                            heroe["fuerza"]=20
                        elif heroe["clase"]=="espia":
                            heroe["vida"]=110
                            heroe["vida_original"]=110
                        if imagen_seleccionada==0:
                            player=pygame.transform.scale(personaje1, TAMANYO_PLAYER)
                        elif imagen_seleccionada==1:
                            player=pygame.transform.scale(personaje2, TAMANYO_PLAYER)
                        elif imagen_seleccionada==2:
                            player=pygame.transform.scale(personaje3, TAMANYO_PLAYER)
                        estado = 2 
                        mensaje_error = ""
                    else:
                        mensaje_good = "Nombre demasiado corto"
                        tiempo_mensaje = pygame.time.get_ticks()
            elif estado==2:
                turno=turno_villano()
                if turno==1 and boton_ATACAR.collidepoint(evento.pos):
                        danyo= atacar(heroe,villano)
                        mensaje_good = f"{heroe['nombre']} atacó y causó {danyo} de daño a {villano['nombre']}"
                        tiempo_mensaje = pygame.time.get_ticks() 
                        danyo=atacar(villano,heroe)
                        mensaje_error = f"{villano['nombre']} atacó y causó {danyo} de daño a {heroe['nombre']}"
                        tiempo_mensaje = pygame.time.get_ticks() 
                        
                        if not esta_vivo(heroe):
                            mensaje_error=f"{villano['nombre']}, derrota a todos los Vengadores y destruye la humanidad "
                            tiempo_mensaje = pygame.time.get_ticks()
                            guardar_partida()
                            estado=0
                        
                        if not esta_vivo(villano):
                            mensaje_good = f"¡Derrotaste a {villano['nombre']}! Nivel subido."
                            tiempo_mensaje = pygame.time.get_ticks()
                            heroe["nivel"]=heroe["nivel"]+1
                            heroe["vida_original"]=heroe["vida_original"]+10
                            heroe["vida"]=heroe["vida_original"]
                            heroe["fuerza"]=heroe["fuerza"]+5
                            villano = villano_elejido() 
                            guardar_partida()
                            estado=0
                    
                    
                elif turno==2 and boton_ATACAR.collidepoint(evento.pos):
                    if random_dado()>2:
                        danyo= atacar(heroe,villano)
                        mensaje_error = f"{villano['nombre']} se intento defender pero falló"
                        tiempo_mensaje = pygame.time.get_ticks()
                        mensaje_good = f"{heroe['nombre']} atacó y causó {danyo} de daño a {villano['nombre']}"
                        tiempo_mensaje = pygame.time.get_ticks() # Ahora sí funcionará el contador

                        if not esta_vivo(villano):
                            mensaje_good = f"¡Derrotaste a {villano['nombre']}! Nivel subido."
                            tiempo_mensaje = pygame.time.get_ticks()
                            heroe["nivel"]=heroe["nivel"]+1
                            heroe["vida_original"]=heroe["vida_original"]+10
                            heroe["vida"]=heroe["vida_original"]
                            heroe["fuerza"]=heroe["fuerza"]+5
                            villano = villano_elejido() 
                            guardar_partida()
                            estado=0
                    else:
                        defender(villano)
                        mensaje_good = f"{heroe['nombre']} atacó "
                        tiempo_mensaje = pygame.time.get_ticks()
                        mensaje_error = f"{villano['nombre']} se defendió y ganó +5 de vida"
                        tiempo_mensaje = pygame.time.get_ticks()
                    
                elif turno==1 and boton_DEFENDER.collidepoint(evento.pos):
                    if random_dado()>2:
                        danyo=atacar(villano,heroe)
                        mensaje_good = f"{heroe['nombre']} se intento defender pero falló"
                        tiempo_mensaje = pygame.time.get_ticks()
                        mensaje_error = f"{villano['nombre']} atacó y causó {danyo} de daño a {heroe['nombre']}"
                        tiempo_mensaje = pygame.time.get_ticks() 
                        
                        if not esta_vivo(heroe):
                            mensaje_error=f"{villano['nombre']}, derrota a todos los Vengadores y destruye la humanidad "
                            tiempo_mensaje = pygame.time.get_ticks()
                            estado=0
                    else:
                        defender(heroe)
                        mensaje_error = f"{villano['nombre']} atacó "
                        tiempo_mensaje = pygame.time.get_ticks()
                        mensaje_good = f"{heroe['nombre']} se defendió y ganó +5 de vida"
                        tiempo_mensaje = pygame.time.get_ticks()
                        
                elif turno==2 and boton_DEFENDER.collidepoint(evento.pos):
                        mensaje_good = f"{heroe['nombre']} se defendió "
                        tiempo_mensaje = pygame.time.get_ticks()
                        mensaje_error = f"{villano['nombre']} se defendió "
                        tiempo_mensaje = pygame.time.get_ticks()
                elif boton_STATUS.collidepoint(evento.pos):
                    status_abierto=True

#BUCLE
heroe=cargar_heroe()
villano=cargar_villano()
draw_villano()
if not esta_vivo(heroe):
        villano=villano_elejido()
if heroe["clase"]=="mago":
    player=pygame.transform.scale(personaje1, TAMANYO_PLAYER)
elif heroe["clase"]=="guerrero":
    player=pygame.transform.scale(personaje2, TAMANYO_PLAYER)
else:
    player=pygame.transform.scale(personaje3, TAMANYO_PLAYER) 

while True:
    manejar_eventos()
    draw_screen(estado) 
    if config_abierta:
        draw_config_screen() 
    if status_abierto:
        draw_status_screen()
    dibujar_notificaciones_error()
    dibujar_notificaciones_good()
    pygame.display.flip()
    reloj.tick(60)