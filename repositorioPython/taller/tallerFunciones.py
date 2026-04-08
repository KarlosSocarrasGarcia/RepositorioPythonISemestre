#Autor: Karlos Socarrás
#Fecha: 06/04/2026

## 1
def analizar_notas(notas):
    promedio = sum(notas) / len(notas)
    mayor = max(notas)
    menor = min(notas)
    return promedio, mayor, menor

## 2
notas = [3.5, 4.0, 2.8, 5.0]
print(analizar_notas(notas))
## 2
def aprobados(estudiantes):
    return [nombre for nombre, nota in estudiantes if nota >= 3.0]
datos = [("Ana", 3.5), ("Luis", 2.9), ("Pedro", 4.2)]
print(aprobados(datos))

##3
agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono

def buscar_contacto(nombre):
    return agenda.get(nombre, "No encontrado")

def eliminar_contacto(nombre):
    agenda.pop(nombre, None)
agregar_contacto("Ana", "123")
print(buscar_contacto("Ana"))
eliminar_contacto("Ana")

##4
def valor_inventario(inventario):
    total = 0
    for producto, datos in inventario.items():
        total += datos["precio"] * datos["cantidad"]
    return total
inventario = {
    "manzana": {"precio": 2, "cantidad": 10},
    "pera": {"precio": 3, "cantidad": 5}
}
print(valor_inventario(inventario))

##5
def contar_palabras(lista):
    frecuencia = {}
    for palabra in lista:
        frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
    return frecuencia

##6
def temperaturas_ciudades(datos):
    max_temp = ("", float("-inf"))
    min_temp = ("", float("inf"))
    for ciudad, temps in datos.items():
        for t in temps:
            if t > max_temp[1]:
                max_temp = (ciudad, t)
            if t < min_temp[1]:
                min_temp = (ciudad, t)
    
    return max_temp, min_temp

##7
def convertir_nota(nota):
    rangos = (
        (4.5, 5.0, "A"),
        (4.0, 4.49, "B"),
        (3.0, 3.99, "C"),
        (2.0, 2.99, "D"),
        (0.0, 1.99, "F"),
    )
    
    for bajo, alto, letra in rangos:
        if bajo <= nota <= alto:
            return letra

def reporte(estudiantes):
    return {nombre: convertir_nota(nota) for nombre, nota in estudiantes}

##8
carrito = []

def agregar_producto(nombre, precio):
    carrito.append({"nombre": nombre, "precio": precio})

def aplicar_descuento(porcentaje):
    for producto in carrito:
        producto["precio"] *= (1 - porcentaje / 100)

def total():
    return sum(p["precio"] for p in carrito)

##9
def agrupar(productos):
    resultado = {}
    for producto, categoria in productos:
        resultado.setdefault(categoria, []).append(producto)
    return resultado

##10
def contar_votos(votos, candidatos):
    conteo = {c: 0 for c in candidatos}
    invalidos = 0
    
    for voto in votos:
        if voto in candidatos:
            conteo[voto] += 1
        else:
            invalidos += 1
    
    total_validos = sum(conteo.values())
    ganador = max(conteo, key=conteo.get)
    porcentaje = (conteo[ganador] / total_validos) * 100 if total_validos > 0 else 0
    
    return conteo, invalidos, ganador, porcentaje