from passlib.hash import nthash

# Generar hash NTLM de la contraseña
password = "OlgayGerman"
hash_ntlm = nthash.hash(password)

print(hash_ntlm)