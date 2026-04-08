#Autor: Karlos Socarrás
#Fecha: 07/04/2026

def sumaConsecutiva(n):
    suma = 0
    for i in range(1, n + 1):
        suma += i
    return suma
def calcularSumaConsecutiva():
    numero = input("Ingresa un número entero positivo: ")
    if numero.isdigit():
        numero = int(numero)

        if numero < 1:
            print("El número debe ser mayor que 0.")
        else:
            resultadoFinal = sumaConsecutiva(numero)
            print(f"La suma consecutiva hasta {numero} es: {resultadoFinal}")
    else:
        print("Debes ingresar solo números.")
calcularSumaConsecutiva()