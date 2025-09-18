from passlib.hash import nthash

# Cargar los hashes del archivo hashes.txt
hashes = {}
with open("hashes.txt", "r") as f:
    for line in f:
        parts = line.strip().split(":")
        if len(parts) >= 4:
            usuario = parts[0]
            nthash_val = parts[3].lower()
            if nthash_val != "31d6cfe0d16ae931b73c59d7e0c089c0":  # omitir hashes vacíos
                hashes[usuario] = nthash_val

# Cargar las posibles contraseñas del diccionario
with open("diccionario.txt", "r", encoding="utf-8") as f:
    palabras = [line.strip() for line in f if line.strip()]

# Comparar cada palabra con cada hash
print("Iniciando comparación...\n")
for palabra in palabras:
    hash_palabra = nthash.hash(palabra)  # genera el NT hash
    for usuario, hash_guardado in hashes.items():
        if hash_palabra == hash_guardado:
            print(f"[+] Contraseña encontrada: Usuario '{usuario}' -> '{palabra}'")

print("\nFinalizado.")
