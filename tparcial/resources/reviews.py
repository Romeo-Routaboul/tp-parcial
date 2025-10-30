import json
from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

archivo_de_usuarios = "data/users.json"
archivo_de_reseñas = "data/reseñas.json"

# --- Funciones auxiliares reutilizadas ---
def cargar_archivo(archivo):
    '''Interpreta el contenido de un archivo json y lo retorna'''
    with open(archivo, "r", encoding='utf-8') as f:
        return json.load(f) 

def guardar_reseña (reseñas):
    '''Escribe el contenido de las reseñas en el archivo'''
    with open(archivo_de_reseñas, "w", encoding='utf-8') as f:
        json.dump(reseñas, f, indent=4, ensure_ascii = False)

def guardar_usuarios(usuarios):
    '''Escribe el contenido de las usuarios en el archivo'''
    with open(archivo_de_usuarios, "w", encoding='utf-8') as f:
        json.dump(usuarios, f, indent=4, ensure_ascii = False)

def obtener_siguiente_id(reseñas):
    '''Indica cuál es el id de la próxima reseña a guardar'''
    ids = [l.get("id") for l in reseñas]
    return max(ids) + 1 if ids else 1


# Recursos:
class reviews(Resource):
    @jwt_required(optional=True)
    def get(self, id_reseña=None):
        '''Retorna todas las reseñas o uno específico. Verifica favoritos si hay usuario logueado.'''
        try:
            reseñas = cargar_archivo(archivo_de_reseñas)
        except:
            return {"message": "Error al acceder al archivo de reseñas"}, 500

        usuario_logueado = get_jwt_identity() 
        nombre_usuario = usuario_logueado.get("username") if usuario_logueado else None

        # Lógica de búsqueda y marcado de favoritos
        if nombre_usuario:
            rol = usuario_logueado.get("role")
            try:
                usuarios = cargar_archivo(archivo_de_usuarios)
                favoritos = usuarios.get(nombre_usuario, {}).get("favoritos", [])
                for reseña in reseñas:
                    reseña["es_favorito"] = reseña["id"] in favoritos
            except:
                for reseña in reseñas:
                    reseña["es_favorito"] = False
        else:
             rol = "Anonimo"
             for reseña in reseñas:
                reseña["es_favorito"] = False

        if id_reseña:
            reseña = next((l for l in reseñas if l.get("id") == id_reseña), None)
            return {"reseña": reseña}, 200 if reseña else 404
        
        return {"reseñas": reseñas, "role": rol}, 200

    @jwt_required()
    def post(self):
        usuario_logueado = get_jwt_identity() 
        nombre_usuario = usuario_logueado.get("username") if usuario_logueado else None
        
        '''Crea una nueva reseña. Solo requiere autenticación (JWT)'''
        data = request.get_json()
        juego = data.get("juego")
        reseña = data.get("reseña")
        puntaje = data.get("puntaje")
        reviewer = data.get("reviewer")
        
        
        if not juego or not reseña or not puntaje:
            return {"message": "Faltan campos obligatorios: juego, reseña, puntaje"}, 400

        try:
            reseñas = cargar_archivo(archivo_de_reseñas)
        except:
            return {"message": "Error al acceder al archivo de reseñas"}, 500
        

        nueva_reseña = {
            "id": obtener_siguiente_id(reseñas),
            "juego": juego,
            "reseña": reseña,
            "puntaje": int(puntaje),
            "reviewer": reviewer
        }
        
        reseñas.append(nueva_reseña)
        
        try:
            guardar_reseña (reseñas)
            return {"message": f"reseña de '{juego}' registrada con éxito", "reseña": nueva_reseña}, 201
        except:
            return {"message": "Error al guardar el archivo de reseñas"}, 500



    @jwt_required()
    def delete(self, id_reseña):
        '''Elimina un reseña existente. Solo requiere autenticación (JWT)'''
        try:
            reseñas = cargar_archivo(archivo_de_reseñas)
        except:
            return {"message": "Error al acceder al archivo de reseñas"}, 500
        
        
        reseña_a_eliminar = next((l for l in reseñas if l.get("id") == id_reseña), None)
        if not reseña_a_eliminar:
            return {"message": "reseña no encontrada"}, 404

        reseñas_actualizadas = [l for l in reseñas if l.get("id") != id_reseña]

        try:
            guardar_reseña (reseñas_actualizadas)
            return "", 204 # 204 No Content para DELETE exitoso
        except:
            return {"message": "Error al guardar el archivo de reseñas"}, 500

   
# probando guardado