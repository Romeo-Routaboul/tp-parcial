import bcrypt
import json

# Los usuarios iniciales se definen aquí
usuarios = {
    # Roles'admin'
    "Richard": {"password": "1234", "role": "admin"}, # Favoritos iniciales
    # Roles de usuario estándar
    "Romeo": {"password": "1234", "role": "user"},
}

for usuario in usuarios:
    clave_sin_encriptar = usuarios[usuario]["password"]
    # Encripta la contraseña usando bcrypt
    clave_encriptada = bcrypt.hashpw(clave_sin_encriptar.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    usuarios[usuario]["password"] = clave_encriptada

# Guarda los usuarios en un archivo JSON
with open("users.json", "w", encoding='utf-8') as archivo:
    json.dump(usuarios, archivo, indent=4, ensure_ascii = False)