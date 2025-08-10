import random


class Enemigo:
    def __init__(self, nombre, salud, dano):
        self.nombre = nombre
        self.salud = salud
        self.dano  = dano

#definimos el metodo atacar, utilizando random entre 10 y 20
    def atacar(self):
        return random.randint(5,15)
    
    def recibir_daño(self, dano):
        self.salud -= dano
        if (self.salud) <= 0:
            print(f"has derrotado {self.nombre}")
            return True
        return False