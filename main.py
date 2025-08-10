
from ast import main
import random
from clases.enemigo import Enemigo
from clases.jugador import Jugador

#Pedimos que se ingrese un nombre
nombre = input("Ingrese su nombre: ")

#Realizamos la instancia jugador llamando a su clase 
jugador=Jugador(nombre)

#idem con los enemigos pero los definimos nosotros
enemigos = [
    Enemigo("Alien", 50, 10),
    Enemigo("Robot", 60, 15), 
    Enemigo("Monstruo",50,5)
]

print("Comienza eljuego")

while True: 
    enemigoActual  = random.choice(enemigos) #elije aleatoriamente entre los 3 enemigos para que sea el enemigo actual. 
    print(f"Te has encontrado con un {enemigoActual.nombre}")

    while enemigoActual.salud > 0:
        accion = input("Que deseas hacer? atacar o huir?: ").lower()

        if accion == "atacar":
            dano_jugador = jugador.atacar()
            print(f"Has atacado a {enemigoActual.nombre} y le has hecho {dano_jugador} de daño")
            enemigoActual.recibir_daño(dano_jugador)

            if enemigoActual.salud > 0:
                dano_enemigo = enemigoActual.atacar()
                print(f"{enemigoActual.nombre} te atacó y recibiste {dano_enemigo} ")
                jugador.recibir_daño(dano_enemigo)
                print(f"Te queda {jugador.salud} de vida")
        elif accion == "huir":
            print("has decidido huir del combate")
            break
    if jugador.salud <= 0:
        print("Has perdido la partida")
        break
    jugador.ganar_experiencia(20)

    continuar = input("Quieres seguir explorando? si/no").lower()
    if continuar != "si":
        print("Has abandonado, gracias por jugar")
        break

if __name__ == "__main__": #esto nos asegura que solo se ejecute desde el programa/archivo principal
    main()




