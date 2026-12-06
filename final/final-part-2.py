# Herencia en python 
class Animal:
    def hablar(self): pass

class Perro(Animal):
    def hablar(self): return "Guau"

class Gato(Animal):
    def hablar(self): return "Miau"


for a in [Perro(), Gato()]:
    print(a.hablar())


# Manejo de excepciones
try:
    resultado = 10 / divisor
except ZeroDivisionError:
    print("No se puede dividir entre cero")
finally:
    print("Fin de la operación")

