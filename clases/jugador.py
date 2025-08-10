#va a recibir un nombre, y va a empezar con un nivel de salud de 100, en nivel 1, y experiencia 0
import random


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 100
        self.nivel = 1
        self.experiencia  = 0
    
    #definimos el metodo atacar, utilizando random entre 10 y 20
    def atacar(self):
        return random.randint(10,20) * self.nivel
    
    #Le resto al nivel de salud el daño que nos hagan, donde si salud es menor al daño GAME OVER
    def recibir_daño(self, dano):
        self.salud -= dano
        if (self.salud) < dano:
            print(f"{self.nombre} has muerto, GAME OVER!")
    
    #Para ganar experiencia le sumamos al nivel inicial la experiencia que nos de
    def ganar_experiencia(self, experiencia):
        self.experiencia =+ experiencia
        if experiencia >= 100:
            self.nivel += 1
            self.experiencia = 0 
            print(f"{self.nombre} has subido de nivel a {self.nivel}")
