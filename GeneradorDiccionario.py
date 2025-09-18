import os
from itertools import permutations, product

# Listas de palabras y números
palabras = ["pbarr", "sebas", "admin", "lorena", "Adrian","Diaz", "barragan","melita","sakura"]
numeros = ["123", "2025", "01","03","10","1030"]

archivo_diccionario = "diccionario.txt"

with open(archivo_diccionario, "w") as f:
    # 1️⃣ palabra + número
    for palabra, numero in product(palabras, numeros):
        f.write(palabra + numero + "\n")
    
    # 2️⃣ palabra + palabra (todas las permutaciones sin repetición)
    for p1, p2 in permutations(palabras, 2):
        f.write(p1 + p2 + "\n")
    
    # 3️⃣ palabra + palabra + número
    for p1, p2, numero in product(palabras, palabras, numeros):
        if p1 != p2:  # evitar repeticiones de la misma palabra
            f.write(p1 + p2 + numero + "\n")


