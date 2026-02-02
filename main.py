import json
import random
import pygame

pygame.init()


def crear_personaje():
    heroe={
    "nombre":"",
    "nivel":1,
    "clase":"",
    "vida":100,
    "fuerza":15,
    "vida_original":100
    }
    heroe["nombre"]=input("Como se llama tu personaje? ")
    heroe["clase"]=(input("Cual es su clase? (guerrero/mago) ")).lower()
    if heroe["clase"]=="guerrero":
        heroe["fuerza"]=15
        print("Como tu personaje ",heroe["nombre"]," es un guerrero, tiene +5 de fuerza")
    elif heroe["clase"]=="mago":
        heroe["vida"]=120
        heroe["vida_original"]=120
        print("Como tu personaje ",heroe["nombre"]," es un mago, tiene +20 de vida")
    else:
        print("Tu personaje no es ni guerrero ni mago, no tiene augmentos.")
    return heroe
        
def contar_historia(name):
        print()
        print("En un multiverso no muy lejano...")
        print(name["nombre"],"el ",name["clase"],"a posado su mirada y ambicion en el planeta C-53 tambien conocido como Tierra o Midgard.")
        print("Nick Fury a llamado a los heroes de la Tierra para detenrlo.")
        print()
    
def mostrar_estado(personaje):
    print("Nombre: ",personaje["nombre"])
    print("Nivel: ",personaje["nivel"])
    print("Clase: ",personaje["clase"])
    print("Vida: ",personaje["vida"])
    print("Fuerza Base: ",personaje["fuerza"])

def atacar(personaje,enemigo):
    danyo=personaje["fuerza"]+random.randint(0,10)
    print(personaje["nombre"], "atacó y causo ",danyo,"de daño a ",enemigo["nombre"])
    enemigo["vida"]=enemigo["vida"]-danyo

def esta_vivo(personaje):
    if personaje["vida"]>0:
        return True
    else:
        return False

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
    print("Partida guardada.")

def turno_villano():
    return random.randint(1,2)

def random_dado():
    return random.randint(1,6)

def villano_elejido():
    dado= random_dado()
    if dado==1: return {"nombre":"Ultron",  "nivel":10, "clase":"Robot AI", "vida":100, "fuerza":10,"vida_original":100}
    elif dado==2: return {"nombre":"Loki",  "nivel":20, "clase":"Jötun Mago", "vida":130, "fuerza":5,"vida_original":100}
    elif dado==3: return {"nombre":"Thanos",  "nivel":100, "clase":"Titan", "vida":110, "fuerza":50,"vida_original":110}
    elif dado==4: return {"nombre":"Ronan",  "nivel":8, "clase":"Kree", "vida":100, "fuerza":8,"vida_original":100}
    elif dado==5: return {"nombre":"Gran Maestro",  "nivel":50, "clase":"Maestro de Sakaar", "vida":130, "fuerza":5,"vida_original":130}
    elif dado==6: return {"nombre":"Ego",  "nivel":800, "clase":"Celestial", "vida":150, "fuerza":20,"vida_original":150}

while True:
    estado_partida=input("Quieres seguir con tu partida anterior o crear una nueva? (seguir/nueva): ").lower()
    if estado_partida=="seguir":
        heroe=cargar_heroe()
        if not esta_vivo(heroe):
            print("Tu heroe esta muerto. Empieza una partida nueva.")
            continue
        villano=cargar_villano()
        if not esta_vivo(villano):
            villano=villano_elejido()
        break
    elif estado_partida=="nueva":
        print("Primero crea tu heroe.")
        heroe= crear_personaje()
        print(heroe["nombre"]," y los Vengadores se preparan para entrar en batalla.")
        villano=villano_elejido()
        break
    else:
        print("- Comando incorrecto, elije otra vez.")
contar_historia(villano)
print()

while True:
    if villano["vida"]>villano["vida_original"]:
        villano["vida"]=villano["vida_original"]
    if heroe["vida"]>heroe["vida_original"]:
        heroe["vida"]=heroe["vida_original"]
    print("-----------------------------------")
    comando=input("Comando: (atacar/defender/status/guardar) ").lower()
    print()
    turno=turno_villano()
    if turno==1 and comando=="atacar":
        if random_dado()>2:
            atacar(heroe,villano) 
            if esta_vivo(villano)==False:
                print(villano["nombre"]," es derrotado!!")
                print("Los Vengadores salvan el mundo otra vez!!! ")
                print("Gracias ",heroe["nombre"], " +1 nivel")
                heroe["nivel"]=heroe["nivel"]+1
                heroe["vida_original"]=heroe["vida_original"]+10
                heroe["vida"]=heroe["vida_original"]
                heroe["fuerza"]=heroe["fuerza"]+5
                guardar_partida()
                break
        else:
            print(heroe["nombre"]," fallo su ataque.")
        if random_dado()>2: 
            atacar(villano,heroe)
            if esta_vivo(heroe)==False:
                print(villano["nombre"]," derrota a todos los Vengadores y destruye la humanidad ")
                print(heroe["nombre"]," has muerto")
                break
        else:
            print(villano["nombre"]," fallo su ataque.")
    elif turno==1 and comando=="defender":
        if random_dado()>3:
            print(villano["nombre"]," ataca con ferozidad pero ",heroe["nombre"]," consigue defenderse Y recupera +5 de vida.")
            heroe["vida"]=heroe["vida"]+5
        else:
            print("No pudiste defenderte del ataque de ",villano["nombre"])
            atacar(villano,heroe)
            if esta_vivo(heroe)==False:
                print(villano["nombre"]," derrota a todos los Vengadores y destruye la humanidad ")
                print(heroe["nombre"]," has muerto")
                break
    elif turno==2 and comando=="atacar":
        if random_dado()>3:
            print(villano["nombre"]+" se defiende de tu ataque. Y recupera +5 de vida.")
            villano["vida"]=villano["vida"]+5
        else:
            print(villano["nombre"]+" no pudo defenderse.")
            atacar(heroe,villano)
            if esta_vivo(villano)==False:
                print(villano["nombre"]," es derrotado!!")
                print("Los Vengadores salvan el mundo otra vez!!! ")
                print("Gracias ",heroe["nombre"], " +1 nivel--> +5 fuerza +10 vida")
                heroe["nivel"]=heroe["nivel"]+1
                heroe["vida_original"]=heroe["vida_original"]+10
                heroe["vida"]=heroe["vida_original"]
                heroe["fuerza"]=heroe["fuerza"]+5
                guardar_partida()
                break
    elif turno==2 and comando=="defender":
            print(villano["nombre"]," y ",heroe["nombre"]," se defienden.")
    elif comando=="status" :
        status_q=input("De quien quieres ver el estatus? (heroe/villano) ").lower()
        if status_q=="heroe":
            mostrar_estado(heroe)
        elif status_q=="villano":
            mostrar_estado(villano)
    elif comando=="guardar":
        guardar_partida()
        break
    else:
        print("- No has escrito ningun comando prueba otra vez.")
    print()
    
   