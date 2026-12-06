class Pila:
    def __init__(self):
        self.items = []

    def apilar(self, valor):
        self.items.append(valor)

    def desapilar(self):
        if self.esta_vacia():
            raise IndexError("La pila está vacía")
        return self.items.pop()

    def esta_vacia(self):
        return len(self.items) == 0

    def __str__(self):
        return str(self.items)


def main():
    pila = Pila()
    total = 5

    while len(pila.items) < total:
        entrada = input(f"Ingrese el valor entero #{len(pila.items) + 1}: ")
        try:
            numero = int(entrada)
        except ValueError:
            print("Error: debe ingresar un número entero, no texto. Intente de nuevo.")
            continue
        pila.apilar(numero)

    print("\nPila original:", pila)

    for _ in range(2):
        quitado = pila.desapilar()
        print("Elemento desapilado:", quitado)

    print("\nPila resultante:", pila)


if __name__ == "__main__":
    main()