# EJERCICIO UAN
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

matriz[1][0] = 6
print(matriz)


cantantes [0]["nombre"] = "Enrique Martin Morales"
print(cantantes)


ciudades ["México"][2] = "monterrey"
print (ciudades)

coordenadas [0]["latitud"] = 9.9355431
print (coordenadas)

#EJERCICIO DOOOS

def iterarDiccionario(lista):
    for i in lista:
        for llave, valor in i.items():
            print(f"{llave} - {valor}")

iterarDiccionario(cantantes)

#EJERCICIO TRES

def iterarDiccionario2(llave, lista):
    for diccionario in lista:
        print(diccionario[llave])

iterarDiccionario2("nombre", cantantes)
iterarDiccionario2("pais", cantantes)

# EJERCICIO CUATRO
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]          
}

def imprimirInformacion(diccionario):
    for llave, valor in diccionario.items():
        print(len(valor), llave.upper())
        for elemento in valor:
            print(elemento)
        print()  

imprimirInformacion(costa_rica)
