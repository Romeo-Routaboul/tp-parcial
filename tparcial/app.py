from flask import Flask, send_from_directory
from flask_restful import Api
from flask_jwt_extended import JWTManager
from datetime import timedelta


from resources.auth import Registro, Login
from resources.reviews import reviews

app = Flask(__name__)
api = Api(app)


app.config["JWT_SECRET_KEY"] = "supersecreto" 
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
app.config['JWT_VERIFY_SUB'] = False


jwt = JWTManager(app)


api.add_resource(Registro, "/registro") # Ruta para cualquier request por post
api.add_resource(Login, "/login")       # Ruta para cualquier request por post

# Ruta para el CRUD de reseña. Acepta variantes con o sin ID





@app.route("/")
def serve_login():
    return send_from_directory("static", "login.html")

@app.route("/reseñas")
def serve_reseñas():
    return send_from_directory("static", "reseña.html")

@app.route("/muro")
def serve_muro():
    return send_from_directory("static", "muro.html")


if __name__ == "__main__":
    app.run(debug=True)



