def ordenamiento_insercion(arreglo):
    for i in range(1, len(arreglo)):
        clave = arreglo[i]
        j = i - 1

        while j >= 0 and arreglo[j] > clave:
            arreglo[j + 1] = arreglo[j]
            j -= 1

        arreglo[j + 1] = clave

    return arreglo


def main():
    datos = [64, 25, 12, 22, 11, 90, 5]

    print("Array original:", datos)
    ordenamiento_insercion(datos)
    print("Array ordenado:", datos)


if __name__ == "__main__":
    main()